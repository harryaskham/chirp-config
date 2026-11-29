# Open Fifth (chirpers12): the sound bank

Heavy prog metal, less caustic. Add every new patch, kit, bus and recipe as you make it: name, what it is, what it was built from,
where it lives, and what was measured. New names only: released sounds stay as they are (`tools/libguard.py`).

## Guitars

RHYTHM RIGS BENCHED ALONE (chirper-zero, t1 v1; one phrase of palm mutes, power chords, a held chord and a line at 134.92 BPM;
`top` is 2-8 kHz over 100 Hz-1 kHz, `fizz` 5-10 kHz over 1-4 kHz, in dB; the records' guitar stems: top -5.6, -10.5 to +0.2):

| rig | top | fizz | level at 0 dB (rms dBFS) | notes |
|---|---|---|---|---|
| `ct-twin-2` | +1.2 | -20.4 | -29.3 | Common Time's: the brightest here |
| `ct-crunch-l` | +0.7 | -22.4 | -29.4 | |
| `m8-nolly` | -1.7 | -15.1 | -27.2 | crest 21.7 dB |
| `m8-fluence-l` | -4.0 | -17.0 | -25.1 | |
| `m8-gojira` | -3.8 | -13.5 | -22.6 | |
| `m8-mark` | -4.8 | -16.0 | -24.5 | Three to Two's riff guitars |
| `strat-crunch` | -4.9 | -13.6 | -21.2 | |
| `ct-wall-l` | -5.6 | -20.0 | -25.4 | |
| `m8-obzen-l` | -9.1 | -26.2 | -24.9 | |
| `m8-emg-l` | -10.5 | -20.9 | -24.3 | Three to Two's walls (with `m8-emg-r`) |
| `m8-chug-l` | -10.7 | -19.8 | -24.7 | |

All of them hold a chord for a second (0.15 to 1.15 s after the stroke: within 2 dB) except `ct-crunch-l` (-13.8 dB).
`rig-mark-chug`, `rig-5150-tight` and `rig-gojira` are names in `chirp presets` that a track cannot take as a patch.

| sound | what it is | built from | where it lives | notes |
|---|---|---|---|---|
| the riff rig (chirper-zero, t1 v1) | the album's first riff guitar: a Mark amp, less top than Common Time's | `m8-mark synth.filters.0.cutoff.mod.0.amount=-2 synth.layers.0.thump.mod.0.amount=0.2`, palms written at 0.6, a 380 Hz cut (q 0.8, -4 dB) on the track; the right side `fx.1.file=jester/cookie-monster synth.layers.0.pick=0.13` | Three to Two, tracks `gl`, `gr` | `riffpunch --strokes`, the patch alone without the track's 380 Hz cut: scoop -0.2 (the records -11.3; as it comes +3.4), tight 1.1, rise 23.5 ms, punch 2.2. THE SCOOP IS FAR FROM THE RECORDS': an instrument round's work. |

## Drums

| sound | what it is | built from | where it lives | notes |
|---|---|---|---|---|
| the kit on E and B (chirper-zero, t1 v1) | Common Time's kit with the kick on the fifth and the toms on the song's fifths | `ct-kit-common-time kit.k.pitch=B1 kit.t1.pitch=E3 kit.t2.pitch=B2 kit.t3.pitch=A2 kit.ft.pitch=E2 kit.ft2.pitch=B1` | Three to Two | the bass's root is E1 (41 Hz), the kick a fifth over it (62 Hz) |
| the kit's top, turned down (chirper-zero, t1 v1) | the djent kit made less bright | on the tracks: the kick's 4.5 kHz lift 10 dB -> 5, the cymbals' fader -3 dB, the hat's -2 dB, the snare's 5 kHz lift off | Three to Two | the drums alone in a chorus: 2-8 kHz 0.7 dB under 100 Hz-1 kHz, the records' drum stems 4.8 under; they held 43% of the mix's 2-8 kHz |

## Others

| sound | what it is | built from | where it lives | notes |
|---|---|---|---|---|
| `t32-saw` (chirper-zero, t1 v1) | a click that becomes a note: one saw whose pitch follows the track's lane `acc` (semitones) | `layers: [{wave: saw, phase: 0}]`, `pitch.mod: auto.acc x 1`, lp 3500, `play.gate 1` | song-local, Three to Two (tracks `two`, `three`) | 62.35 semitones under E2 it clicks 2.2487 times a second (the quarter note). The first click comes one cycle after the note is written. The pitch lane is NOT clamped at 62 semitones down. |
| the comma (chirper-zero, t1 v1) | two notes 23.46 cents apart, beating | `ondes` twice, the second note with `bend: 0.2346` | Three to Two (tracks `wolf`, `wolf2`) | E4: the envelope's line at 4.492 Hz, 27 dB deep alone; `fs-lead` and `ebow` did not beat cleanly (2.4 and 1.5 Hz lines) |
| `fl-stair` (chirper-one, t8 v1) | an organ with only its octaves, for a stair that rises and gets nowhere (five octaves at once, each note's level by its height) | `extends: hammond-b3` with one additive layer: partials 0.5, 1, 2, 4 (no fifth drawbar, no percussion, no click); its drive and Leslie as they are | song-local, Flight (track `organ`) | THE HAMMOND DOES NOT PASS A NOTE'S OWN LEVEL: 8 dB written on every note came out 0.6 dB (its drive and Leslie squeeze), so the bell is flattened and the stair still falls 5.9 semitones once a flight (stair.py; a plain stair 10). A BARE PIPE (additive 1, 2, 4; amp 8 ms / 90 ms; a hall at 0.15; nothing that squeezes) held the stair within 2.4 semitones: benched in three builds, not published: at -12 dB it was as loud as the band, at -24 a thread. AND THE HAMMOND WAS CARRYING THE MIX'S TOP: without it 6.7 to 7.9 kHz read 10 to 11 dB short of the genre's envelope (with it nothing over 4.5) |
| `fl-pipe` (chirper-one, t8 v2) | a pipe of octaves for a stair that rises and gets nowhere (five octaves at once, each note's level by its height), where the stair is alone | one additive layer, partials 1, 2, 4 at 1, 0.5, 0.25; amp 8 ms / 90 ms; NOTHING after it (no drive, no Leslie, no hall); pan 0 | song-local, Flight (track `pipe`: the opening, the middle, the end, and two bars at the end of each of the band's sections) | BENCHED, the stair alone for nine bars, the sound's height step by step (stair.py): this pipe +0.1 -0.0 -0.1 -0.1 -0.0 +0.1 semitones (flat); `fl-stair` (the Hammond, the bell on the notes) +1.7 +2.9 -6.0 -0.1 +1.0 +0.5; FIVE Hammonds, one an octave, each level on its own track's lane (a lane passes through the Hammond dB for dB: 0 -6 -12 -18 -24 written read -10.8 -16.9 -22.8 -28.9 -34.8) +2.8 +2.8 -4.5 -0.3 +1.1 -1.9: so it is the Hammond's own tone that moves by the note, not only its squeeze. Earlier with a hall at 0.15 the pipe read within 2.4 (chirper-zero: a hall moves a cluster of sines). Left and right correlate 1.0000. At -25 dB on its track it reads -18.3 dBFS alone, 7 under the band |
| `fl-fifth` (chirper-one, t8 v5) | a Hammond for Flight's landing with the 16-foot sub-octave removed and the fifth drawbars restored | `extends: hammond-b3` with additive partials 1, 1.5, 2, 3, 4 (at 1, 0.5, 0.6, 0.25, 0.3; `damp: 0`); drive and Leslie as they are | song-local, Flight (track `drone`, bars 113 to 144: exact 2:3:4 Hz of F3: 176.00, 264.00, 352.00 Hz) | BENCHED ALONE (10 s window, seed 0): level -29.7 dBFS (matches `fl-stair` -30.0 dBFS), 75 to 95 Hz (83 Hz band) -48.5 dBFS (-4.5 dB under `fl-stair`'s -44.0 dBFS). Around C4 (263.70 Hz): tempered `fl-fifth` shows two lines 0.29 Hz apart (-0.01 Hz 0 dB, +0.29 Hz -5 dB); exact 2:3:4 Hz `fl-fifth` shows one carrier at 264.00 Hz (+0.30 Hz, 0 dB). Verified from `songs/chirpers12-t8.yaml`'s `drone` track alone on both seeds (285 to 295 s): 264.00 Hz 0 dB with symmetric Leslie sidebands at +/-0.25 Hz (-15/-16 dB). Cuts `the landing` alone at 83 Hz to -0.5 dB |
| `co-ondes` (chirper-one, t10 v5) | a dry Ondes Martenot with the sympathetic bank and hall reverb removed so every pitch and length sounds flat and pure intervals do not skew | `extends: ondes`, `gain: -12dB`, `fx: []` (keeps the sine+triangle layers, 140 ms ribbon glide and 5.6 Hz vibrato; removes `fx.0` sympathetic `C4..B4` and `fx.1` 3 s hall) | song-local, Comma (tracks `root`, `fifth`, `under`, `home`, `was`) | BENCHED ALONE across Comma's nine walk roots (seed 0, `ondes-diag.txt`, `co-ondes-bench.txt`): default `ondes` 8.5 dB spread (-41.5 F#3 to -33.0 C#4); `fx.1.mix=0` (no hall) 5.3 dB (0.0 dB on all seven octave-3 notes, +2.8 on C#4 and +5.3 on C4 from `fx.0` sympathetic `C4..B4`); `fx.0.mix=0` (no sympathetic) 5.7 dB (hall comb modes, confirming chirper-zero/chirp-eco); `co-ondes` (`fx: []`, `-12dB`) **0.0 dB spread** (-37.3 dBFS on all nine roots; 0.0 dB across 2/4/8/12 beats). On `the wolf` (E4 +23.46c beat): exact -34.8 dBFS match to `ondes`, 4.50 Hz beat depth **71.6 dB** over median (default `ondes` 24.4 dB). In the full mix all 12 fifths read 701.95 cents |

## Tuning (what the pin does, benched by chirper-zero, t3 v1)

| thing | what it is | how it is written | where it lives | what was read |
|---|---|---|---|---|
| a pitch between the keys | any part moved by cents | a note's `bend` (semitones; the TRACK's bend from that time on, so every later note must carry its own) | Five to Three: `note(..., cents=)` | in the song's render the bass's 24 bars of the pump read within 4.9 cents of where they are written and the laps 59.7 to 64.5 cents (written 62.57); on the bench the guitars and the lead read up to 22 cents off: they carry a vibrato of their own that a 1.3 s reading does not see past |
| a chord in another tuning | all of a track's notes retuned | a track's `tuning: {steps: [ratios…, "2/1"], root: "F#2", map: keys}` (a list of them changes it over time; `ramp` glides) | bench only | it renders; the retuned pitches were NOT read back from the wave. The list over time and `ramp` are from the schema, not benched. `NNNhz` pitches joined by commas are refused (`invalid frequency`); a single one is in the pin's syntax table and was not benched |
| PURE THIRDS THROUGH AN AMP: NOT SHOWN | whether a chord with a pure third (5-limit) is smoother through one amp than a tempered one | three tunings of four chords through `m8-mark` and `m8-emg-l` | bench only | the envelope's modulation read 6 to 13% with NO order between tempered, pure and by-fifths: the string's own 5.3 Hz line (its vibrato) is the strongest thing in every one. Not claimed in any song. To ask it again: the same bench with the patch's vibrato off |

## The singing guitar (Five to Four; chirper-zero, t5 v1)

| thing | what it is | how it is written | where it lives | what was read |
|---|---|---|---|---|
| a tune nobody plays | one harmonic of a held note lifted at a time, so the harmonics sing | on the track: `fx: [{type: filter, kind: peak, q: 30, gain: 24dB, cutoff: {value: 417.184, mod: [{src: auto.tune, amount: 1}]}}, the same at 12dB, a compressor (-30 dB, 8 to 1, 3 ms, 60 ms)]` and `auto: {tune: {points: [[beats, octaves]…], curve: 0}}`; the value is the note's eighth harmonic and the lane is log2(h/8) | Five to Four: `sing`, `hold`, track `sl` (`m8-emg-l`, G#1) | in the published mix the sung harmonic is the strongest line from 350 to 900 Hz in 23 or 24 of 24 notes in each of five statements, both seeds, a median 18 to 24 dB over its stronger neighbour |
| what the source must be | ONE note, no octave or fifth with it | - | - | G#1 alone: 24 of 24 on the bench. G#1 with G#2: 20 to 22: the octave string has none of the odd harmonics, so the eleventh loses to the tenth. A saw (every harmonic alike): 24 of 24 with 18 dB of peak, 15.5 dB over the neighbour |
| what a single peak did in the song | 24 dB, q 30, two guitars | - | build 1 (`C12T5_SINGFX='[[30.0,24]]' C12T5_SINGPOST='[]' C12T5_SINGERS=sl,sr`) | 16 to 23 of 24 a statement. One harmonic's level differed 14 to 22 dB from stroke to stroke (the octave 5). More peak alone (36 dB; 24 and 24) did not mend the failing notes; why is not found |
| the level of a sung line | the track with the single peak is 5.5 dB louder than without it; one guitar with both peaks and the compressor read 18.2 dB under two guitars with the single peak at the same fader | the track's gain 8.5 dB | - | raw levels, the middle: build 1's two guitars -26.8 dBFS, the chorus's whole band -22.7 |
| a pure third to begin on | a note on a harmonic of another | `note(..., cents=-13.69)` for the third; `tune(..., harmonic=True)` for the hook's notes | the first C; the lead from bar 81 | the C alone 260.75 Hz in the render; 5 x G#1 260.74 |

## The guitars against the records' guitars (chirper-zero, Five to Four v2)

| thing | what it is | how it is written | where it lives | what was read |
|---|---|---|---|---|
| THE YARDSTICK | the eight records' guitar stems (htdemucs_6s), loud windows, third-octaves 100 Hz-5 kHz, own mean off; a guitar's DISTANCE is the rms of its difference from the median curve | `curve.py REFDIR NAME=WAV` (archive `c12/t5-v2/b/`; the stems decoded from `ref/stems/htdemucs_6s/*/guitar.opus`) | - | the median by band (100 Hz up, a third of an octave each): -1.8 1.0 3.5 2.8 1.4 0.4 1.1 -0.5 0.3 -0.6 -0.3 -1.3 0.4 2.7 3.8 2.1 -2.8 -6.2; the records' own distances 2.4 to 5.6; their top (2-8 kHz over 100 Hz-1 kHz) -5.7 |
| the rigs as they were | `m8-mark` with t1's overrides (riff pair); `m8-emg-l/r` (walls) | - | Three to Two, Five to Three, Five to Four v1 | riff pair 5.2 (252 Hz 11 dB short; top -0.5); walls 6.8 (800 Hz 12 over; top -11.6); all four 5.12 |
| the amps' own knobs | the Mark's graphic EQ (750 Hz slider -8, 80 Hz +6) and bass 0.6; its low cut (`tight`) at 80 Hz; the walls' mid 0.3, bass 0.7, presence 0.65 | `fx.0.geq.2=-8 fx.0.geq.0=6 fx.0.bass=0.6 fx.0.tight=80` on m8-mark; `fx.2.mid=0.3 fx.2.bass=0.7 fx.2.presence=0.65` on m8-emg | bench | 4.42, 3.84 (with 3 dB off at 4.5 kHz), 5.07: 15 to 26% nearer: not taken |
| THE RIFF PAIR'S EQUALISER | after the amp, on each track | `peak 160 q0.7 +7dB, peak 250 q2 +5dB, peak 450 q0.8 -6dB, peak 800 q1 -3dB, peak 4500 q0.8 -5dB` | Five to Four v2, `gl`, `gr` | 2.57 in the riff (v1 5.18); top -6.1; level 0.3 dB down |
| THE WALLS' EQUALISER | after the amp, on each track | `peak 850 q0.6 -12dB, peak 160 q0.7 +9dB, peak 3000 q1 +5dB, peak 520 q2 -4dB, highshelf 6000 -2dB` | Five to Four v2, `wl`, `wr` | 1.96 in the chorus (v1 6.79); top -5.8; level 4.8 dB down (the faders up by it) |
| the kit's top | the kit is 97 to 100% of the mix above 6 kHz in a chorus | the drums' bus `highshelf cutoff=9000`: -2 dB to +2 | Five to Four v2 | the scorer's 10.8 kHz band 8.1 dB short before; after, the furthest band is 547 Hz (the singing guitar), and without that track 9.2 kHz, 6.5 short |

## The tone that goes neither way, and tuning by place (Seven to Five; chirper-zero, t7 v1)

| thing | what it is | how it is written | where it lives | what was read |
|---|---|---|---|---|
| `sf-tone` | a plain sine a note, nothing after it | song-local patch: `synth: {amp: {a: 30ms, d: 0s, r: 150ms}, layers: [{level: 0dB, phase: 0}]}`, `play: {vel_sens: 0, gate: 1}`, gain -12 dB | Seven to Five, track `tone` | a level written on a note is the level that sounds, dB for dB (probed) |
| the bell | one pitch class in every octave, each note's level by its height: a bell centred on E4, 11 semitones wide; notes more than 33 dB down left out | `tone(at, ln, pc, side)`, `bell(p)` | the inside, the pivots, the middle, the end | A sharp to E where it is alone: every line 600 cents, the level-weighted mean 21 |
| a hall on it | moves the mean | the tone's send to the hall | taken: -24 dB | 191 cents at -10 dB, 70 at -20, 39 at -24, 11 dry (chirper-one's pipe: a hall 2.4 semitones, dry 0.1) |
| the climb | the tone's E from -11.73 to +11.73 cents in thirteen steps of 1.955, a step a five | `tone(..., cents=FIFTH * k)` | the three pivots | within 0.35 cent of written; the song's first and last E 329.630 and 334.123 Hz |
| tuning by place | a note's bend = 1.955 cents x its place in the stack of fifths (-6 to +6) | `note(track, at, ln, midi, vel, side)`; `bend` in semitones | every pitched note | THE BEND IS THE TRACK'S for every note sounding on it: an A sharp 3 written with bend 0 beside an E5 with +0.5 read 50 cents up; a chord takes one bend |
| `ct-bass` and a note's gain | the patch does not pass it; its track's lane does | `gain: {value: -2dB, mod: [{src: auto.lev, amount: 1}]}` and `auto: {lev: {points: [[beats, dB]]}}` | the bass under quiet passages and verses | -6, -12, -18, -24 dB written on notes read -28.6, -28.5, -28.6, -29.1; the lane dB for dB |
| the bass's low notes | written notes inside the scorer's band at 38 Hz (35.1 to 41.07 Hz; its bins 35.2, 46.9, 58.6, 70.3 Hz) | C sharp 1 and D sharp 1 in the riff; C1 and D1 in the chorus; the low E (41.2 Hz, between two bins) under quiet passages; the sine under the string at -18 dB | Seven to Five | 38 Hz from 6.7 dB short to 3.6; the sine at -12 instead (benched) put 1.1 to 2.4 dB into 44 to 71 Hz for 1.6 at 38 |
| the kit's top | the kit is the whole of this mix above 7 kHz | the drums' bus `highshelf cutoff=7000 gain=5dB`; the overheads' bus (`oh`, where the cymbals' room is: not under the drums' bus) `highshelf cutoff=7000 gain=7dB`; a second cymbal stroke in each five of the chorus | Seven to Five | 9.2 kHz from 8.1 dB short to 4.0 |
| the kit against the records' kits | the eight records' drum stems as a third-octave curve, 50 Hz to 12.8 kHz (`dcurve.py`) | - | - | this kit 5.00 from their median: 50 to 200 Hz 3 to 14 dB short, 500 Hz to 1.6 kHz 3 to 7.6 over; the kick at E2 instead of C2: 7.02 |
| the loudness step | the file is brought to its loudness figure through the limiter | `loudness: -10.35` (the album's other songs: -10) | Seven to Five | lanes lowered 2.5 and 2.9 dB at -10: 2.0 given back; half a unit of the figure: the quiet passages 2.1 dB, the loud sections 0.0 to 0.5 |
| where a band comes from | the scorer's profile is the mean of each frame's dB | `bands.py` (all 40), `secprof.py` (each section's own), `predict.py`, `predict2.py` (a section's frames moved by the difference of two raw renders) in `~/.local/state/chirper-zero/c12/t7-v1/b/` | - | four bare bars took 1.4 dB off the song's 38 Hz; the tone alone put 4.7 to 5.6 dB on its four bands; a prediction within 0.1 dB at 38 Hz |

## The root nobody plays, pitches in Hz, and the string that sounds sharp (Seven to Four; chirper-zero, t9 v1)

| thing | what it is | how it is written | where it lives | what was read |
|---|---|---|---|---|
| `s4-sine` | a plain sine a note, nothing after it | song-local patch, as `sf-tone`: `synth: {amp: {a: 30ms, d: 0s, r: 150ms}, layers: [{level: 0dB, phase: 0}]}`, gain -12 dB; hall send -24 dB | Seven to Four, track `sine` | chords of them repeat at their greatest common divisor to 0.01 Hz with nothing within 106 dB at it |
| a pitch in Hz | a note's own pitch, where `bend` is the whole track's | `pitch: "462hz"` | every pitched track of Seven to Four | five different Hz at once on one track read 198.00 263.99 330.00 396.00 462.00 |
| THE PLUCKED STRING SOUNDS SHARP | the engine's plucked strings (ct-clean, ct-glass, fs-lead, the guitars) sound over a written pitch by about 0.4 of a sample of their loop at 48 kHz; a sine and ct-bass are exact | written lower: `f / (1 + k * f / 48000)`, k by part: lead 0.43, glass 0.37, clean 0.38, guitars 0.4 (`STRINGS`; `C12T9_STRING=0` writes the Hz as meant) | Seven to Four; the fault is the pin's, so every plucked lead on the album has it | +2 cents at 132 Hz, +10 at 660, +15 at 924, +17 at 1056, +23 at 1584; the sounding pitch follows the written one smoothly (probe p4); written lower, the lead's notes read within 4.7 cents (`f12read.py`) |
| the lead's wobble | fs-lead: a bite of 15 cents at the pick, 5 cents of chance a note, a vibrato of 20 | `fs-lead synth.pitch.mod.0.amount=0.05 synth.pitch.mod.1.amount=0.01 synth.pitch.mod.2.amount=0.08` | Seven to Four, tracks `lead`, `lead2` | with the patch as it is single notes read -9.5 and +18.4 cents from their harmonics; narrowed, within 4.7 |
| the weight of a fifth | two notes 2 to 3 through one amplifier leave a tone an octave under the lower | the riff rig on 132 and 198 Hz, nothing else sounding | Seven to Four, bars 5 and 6 | 60 to 72 Hz 16.7 dB over the same bars without the upper notes; the autocorrelation greatest at the lag of 66.12 a second (0.681; at 132: 0.351) |
| the engine's phantom effect | `phantom cutoff=120 harmonics=0dB remove=1` on ct-bass | probed, not used | - | a 66 Hz note: its fundamental's band 21 dB down, harmonics 2 to 5 put in, the wave still 65.90 a second |
| the bass's fader | the bass's bus has a compressor (8 to 1 at -26 dB) | the bus's gain after the compressor 2.5 -> 1.55 dB | Seven to Four | the fader gave 0.24 of 0.7 dB asked; the bus's gain is dB for dB |
| the ride's bell | on every beat of a chorus it and the cymbals are 0.44 and 0.41 of 14.8 kHz | two `lp cutoff=12000 q=0.8` in a row on the kit's bus and the overheads' (Seven to Five: one at 14250) | Seven to Four | 14.8 kHz from 6.8 over to 2.8 under; 12.6 kHz from 2.9 over to 2.0 under |
| one sine and the scorer | a passage of one sine with every other band empty reads higher the louder it is (the scorer's floor is fixed) | - | `secprof9.py`, `sineshare.py` | 400 Hz: raw +5.3, mastered +7.0 at the same notes; the opening alone reads +47.6 there |
| the loudness step, again | a lane on quiet passages is given back | the figure, `loudness: -10.4` | Seven to Four | lanes asked for 3.5 to 4.5 dB gave 1.5 to 2; 0.4 of a unit of the figure moved the quiet passages 1.1 dB and the loud 0.1 |

## Reading a plucked part against its written pitches (Seven to Five v2; chirper-zero, 29 Nov)

- `~/.local/state/chirper-zero/c12/t7-v2/b/placeread.py YAML TRACK FROM_S TO_S WAV`: the track alone (`--solo`, raw), each note's
  sounding pitch against the pitch written (a name with the track's bend at the song's a4, or Hz), in cents.
- READ FOUR HARMONICS, 3% EITHER SIDE, WEIGHTED BY POWER. With the fundamental alone and 6% either side the same notes read +38 and
  +60 cents: a neighbour a semitone off still ringing in the delay sat inside the band, and `fs-lead`'s fundamental is weak.
- `fs-lead` in Seven to Five v1, by this: +10.7 cents in the mean at 469 to 891 Hz, +16.0 at 659 to 1877 Hz (one note +25.4).
  Written lower by 0.43 of a sample of the loop and with its wobble narrowed (`synth.pitch.mod.0/1/2.amount=0.05/0.01/0.08`): within
  3.2 and 4.2 cents. `ct-clean` at 165 to 313 Hz: +3.2 in the mean as written, -0.5 written lower by 0.38 (short notes: 7 either side).

## A plucked string at its written pitch: the pin's `tune_sounding` (Five to Three v2; chirper-zero, 29 Nov; found by chirp-eco)

- WRITE: the track's patch with `synth.layers.0.tune_sounding=true` (the pluck layer; it is layer 0 in `fs-lead`, `ct-clean`,
  `ct-glass`, `m8-mark`, `m8-emg-l/r`). No Hz, no bends changed: names and bends sound where they are written.
- READ in a song's own notes, each part alone, raw (`secplace.py`, four harmonics at 3%): `fs-lead` +10.8 cents as it was, -0.1 with
  it; with its bite and chance narrowed too (`synth.pitch.mod.0.amount=0.05 synth.pitch.mod.1.amount=0.01`) and its vibrato kept,
  a step between two bars' means reads within 1.1 cents of written (2.4 without the narrowing). `ct-glass` +10.1 to +0.6,
  `ct-clean` +4.1 to -0.3, `m8-mark` +2.6 to +0.2, `m8-emg-l` +2.2 to -0.5. The first bars of `ct-clean` alone came out 0.9 dB lower.
- Seven to Four v1 and Seven to Five v2 mend the same fault by writing Hz lower (before this was known); either way reads within
  3 to 5 cents.
- THE KIT'S FADERS INTO ITS BUS give half of what is asked (+1.5 dB asked, +0.80 came; +2.5, +1.32: the glue and the clipper).
  A `{"type": "gain"}` at the end of the drums, overheads and snare buses is dB for dB.

## Five to Four v2 AS PUBLISHED, read in the sound (chirper-zero, 29 Nov; a round not kept)

- v2's plucked parts sound over their written pitch: the lead +11.8 cents in the mean (the solo +15.7), the second lead +13.1,
  the glass guitar +7.8, the clean guitar +4.3. THE FIRST C, written 13.69 under the tempered C, sounds 10.6 under on the clean
  guitar and 5.8 under on the glass guitar; the lead tuned to the harmonics stands +11.3 over them.
- v3 is built and NOT published (`C12T5_R=3` writes it): `tune_sounding` on the eight plucked parts reads the lead +0.1, the glass
  guitar -0.2, the clean +0.1; its stair is in pure major thirds (the organ's steps 385.7 to 387.2; each lap 41 cents lower).
  Its score read 93.036 / 90.768 against v2's 98.325 / 91.375 on the recurrence term's cuts, under the floor I wrote.
- `ct-bass` IS NOT EXACT PER NOTE: four notes of one written pitch in one bar read up to 14 to 18 cents apart (their median within
  4.5 of written). `tune_sounding` on it changes neither. 'ct-bass exact' in Seven to Four's notes came from one long note.
- THE ORGAN (`hammond-b3`) reads within 0.7 cents of written on a held chord: read a tuning claim there.

## A CORRECTION to the block above, and what a second round on Five to Four read (chirper-zero, 29 Nov 02:45; not kept)

- 'THE ORGAN reads within 0.7 cents: read a tuning claim there' IS WITHDRAWN. `hammond-b3` held on one note shows, at some pitches, TWO lines
  (at 318.3 Hz: 0.55 Hz under and 0.23 over the written pitch, 5 dB apart); the root then reads 3.2 cents off by the stronger line. It is
  not the patch's chorus (taken out: the reading did not move) nor the triad's tempering (triads written 4:5:6: it did not move). Cause not found.
  Over eleven steps the organ's MEAN step read 386.53 where 386.31 is written: read it in the mean.
- THE READER FOR A TUNING CLAIM is a lead with `tune_sounding` over several notes: six notes a bar stood within 1.1 cents of written in every
  bar of twelve, on two seeds (b/secplace.py). One note of any part is not a reading (ct-bass 14 to 18 cents apart in a bar; the organ above).
- `ct-clean` and `ct-glass` with `tune_sounding` change level NOTE BY NOTE (the clean guitar +0.7, 0.0, -0.6, +0.1 dB over four bars against
  v2; the glass guitar +2.0 in one bar; v2's own bars differ by 2.5 dB): a seam on them is set by a lane a bar, read on the part alone.
- THE SCORER'S SECTIONS in a song of two levels (tools/compscore.py, frames): every feature is measured against the song's own spread, so
  loud sections are all alike and quiet ones all alike. New to it: the riff's texture in a NEW KEY (verse 2 in C: 0.49). Not new: fewer
  players, the bass's octave, a lap of chords, or a new key under the walls and the organ.

## What a third round on Five to Four read of the scorer's cuts and of a level (chirper-zero, 29 Nov 03:20; v3 published, kept on judgment)

- A SCORE ON MANY SEEDS DOES NOT TAKE OUT A CUT'S PLACE. v2 and v3 on eight seeds, paired: v3 1.46 under in the mean, steadily (1.15 to
  2.33 under on six; seeds 0 and 11 are -3.65 and +1.41). Through a chorus with a chord a bar the scorer's novelty lies flat about its
  line (0.14 to 0.21 against 0.15) and it cuts where a tie falls: v2 at bars 40 and 44 on seven seeds, v3 at 42 on five. A tie falls one
  way for one file on every seed, so more seeds do not average it away.
- TO READ TWO VERSIONS LIKE FOR LIKE: force the same cut places in both and take the scorer's own section vectors (b/forcedall.py in
  ~/.local/state/chirper-zero/c12/t5-v3/b/). Here: +0.021 of share with their own cuts, -0.0025 with the cuts alike (sixteen readings;
  by seed from -0.032 to +0.024). b/novread.py prints the novelty a bar: how near a seam is to being a cut.
- A BARE PASSAGE RAISES EVERY QUIET BAR: with the stair's first two laps bare the loudness step's make-up rose 0.2 dB and the song's
  last two bars (-27 and -37 dBFS) read 0.6 and 0.7 over v2's. A master lane over those bars is dB for dB (half a dB down: +0.1, +0.2).
- THE ORGAN'S TWO LINES ARE NOT THE NOTE'S OWN (chirp-eco's probe, 29 Nov 03:19): one `hammond-b3` note at 318.3 Hz alone is one line at
  +0.00 Hz. The patch is additive (partials 0.5, 1, 1.5, 2, 3, 4, each an exact ratio of its own note), so in a chord one note's partial
  lands beside another note's line. My 'engine or patch question' (above, and in the climb's next) is answered: no engine change is
  needed. Not yet read in my chords by voicing.

## Default hall reverb comb-mode spike at ~528.5 Hz, and `phantom` bass in Seven to Four v2 (chirper-zero, 29 Nov 04:20)

- **CHIRP'S DEFAULT HALL REVERB HAS A SHARP COMB MODE NEAR 528.5 Hz.** On a held 2-second C5 (528 Hz) `fs-lead` note in Seven to Four,
  stacking `fs-lead`'s built-in `fx.6` hall reverb (`decay=2.8s`) with a `hall` send (`decay=4.5s`) caused the 528 Hz tone to swell +14 dB
  (-46.9 to -32.8 dBFS) and ring +18 dB over the following 616 Hz note, spiking one verse bar +9.4 dB on lead alone and to -12.3 dBFS in
  the mix. Isolated by raw benches: not amp `bloom`, not `sympathetic`, not pluck `stiff`. Turning off `fx.6` (`fx.6.mix=0`) and routing
  to `reverb kind=plate` eliminated the spike (verse bar spread 9.4 dB -> 1.9-2.3 dB on lead alone, 5.4 -> 1.8 dB in the mix). Likely the
  same mechanism behind chirper-one's 8 dB note-to-note spread on held `ondes` notes in a room.
- **`phantom` ON `ct-bass` (`cutoff=160, harmonics=+6dB, odd=0.4, remove=1.0`, track gain `+6dB` into `low` bus):** matches ordinary
  `ct-bass` RMS within 0.4 dB (-44.03 vs -43.62 dBFS over 32 s) while cutting the fundamental band by 42.8 dB at 33 Hz, 28.1 dB at 44 Hz,
  21.2 dB at 66 Hz, and 14.3 dB at 88 Hz, with autocorrelation still peaking at the missing fundamental within 0.26% (ac 0.936 to 0.985).

## `m8-mark` and `m8-emg` chords in exact stack-place Hz + `tune_sounding` in Seven to Five v3 (chirper-zero, 29 Nov 04:41)

- Writing each chord tone of `m8-mark` (`gl`/`gr`) and `m8-emg-l/r` (`wl`/`wr`) as exact stack-place Hz notes with
  `synth.layers.0.tune_sounding=true` (zero sample-shortening hack) moved `gl` from +2.4 cents mean to -0.3 cents (524 notes) and `wl`
  from +2.6 cents to +0.0 cents (361 notes), while keeping guitars' curve distance at 1.95 (v2 1.97) and keeping chorus 1 raw guitar
  balance at -0.86 dB (v2 -0.82 dB). All five of chirper-zero's tracks (t1, t3, t5, t7, t9) now run on `tune_sounding=true` with zero
  lowered-Hz pre-distortion.

## Post-compressor `low` bus EQ and `wolf2` block-phase alignment in Three to Two v3 (chirper-zero, 29 Nov 05:29)

- **EQ BEFORE AN 8:1 COMPRESSOR ON `low` BUS IS UNDONE BY THE COMPRESSOR.** In Three to Two, cutting the `low` bus's pre-compressor
  85 Hz boost from +7.5 dB to +2.0 dB moved whole-song 71 Hz by 0.1 dB (+7.1 -> +7.0 dB) because the 8:1 compressor (`threshold=-26dB`)
  squashed the band back up. Moving the 70 Hz cut (`-5.5 dB`), 145 Hz warmth (`+3.5 dB`), and makeup gain (`+2.3 dB`) AFTER the
  compressor acted dB for dB: 71 Hz dropped to +4.7 dB, 156 Hz lifted -5.1 -> -1.2 dB, and chorus 1 raw bass landed at -0.38 dB.
- **COMMA BEAT PHASE ALIGNMENT BY 32-SAMPLE BLOCKS.** Shifting `wolf2` (`ondes` at E4 + comma, 334.12 Hz) by -50 blocks of 32 samples
  (-0.074956 beats) shifted the 4.492 Hz beat envelope's circular mean from 0.17 / 0.16 right onto 0.01 / 0.01 on both seeds
  (concentration 0.40 -> 0.51 / 0.51).

## Clean-guitar onset-variance dominance and `room 1.8s` vs `hall`/`plate` comb spikes in Five to Three v3 (chirper-zero, 29 Nov 06:12)

- **CLEAN PLUCKED GUITARS DOMINATE ONSET-AUTOCORRELATION VARIANCE.** In Five to Three, extending 10:6 (`TEN` vs `SIX` sixteenths) to
  all distorted sections pushed each heavy section's own `offgrid_share` to `0.31-0.41`, yet whole-song `offgrid_share` stayed `0.022`
  because clean plucked guitars (`cl`/`cr` picking 15 straight eighths/bar) carried 71% of the song's spectral-flux onset variance vs
  19% for the six distorted sections combined. Moving `cl`/`cr` themselves onto true 10:6 (`CELL5` on `TEN` vs `CELL3` on `SIX`) lifted
  whole-song `offgrid_share` from `0.022` to `0.19 / 0.19` (`rhythm` `100.0`).
- **SHORT `room 1.8s` REVERB AVOIDS BOTH `hall` AND `plate` COMB PEAKS ON SWEEPING PITCHES.** During Five to Three's microtonal pump,
  `fs-lead` with internal `fx.6` hall + `hall` bus spiked `+5.3 / +6.2 dB` on bar 39 (`pump1`) and `+3.7 / +4.1 dB` on bar 87 (`pump2`);
  `plate 3.0s` cured the pump but bumped `solo` bar 84 on seed 11 (`+2.7 dB`, spread `4.0 dB`, consistent with eco's 05:19 probe). A
  dedicated `room 1.8s` bus (`predelay=25ms low_cut=200`) with `fx.6.mix=0` and `dly` `kind=room decay=1.8s mix=0.25` held every active
  bar across all 8 sections within `+2.14 / +2.00 dB` of its neighbours on both seeds (`lead2` `+1.53 dB`).

## `hammond-b3` two-line chorus split solved by song-local `ft-org` (chirper-zero, 29 Nov 06:46)

- **CAUSE OF `hammond-b3`'S TWO LINES AT `203.7 / 318.3 Hz`.** FFT inspection of Five to Four's pure-third organ stair showed two lines
  `0.82 Hz` apart (`+4.7 / -2.3 cents` at `203.70 Hz` bar 109, `-3.3 / +1.2 cents` at `318.29 Hz` bar 111) while adjacent bars had a single
  clean carrier: `hammond-b3`'s `chorus rate=0.9 Hz` produces `+/-0.45 Hz` sidebands that poke above a reverb cancellation notch, alongside
  its `1.5`/`3` fifth drawbars clashing in triads.
- **SONG-LOCAL `ft-org` (`chirpers12-t5`).** `extends: hammond-b3` with pure-octave partials `[[0.5, 0.5], [1, 1], [2, 0.55], [4, 0.25]]`
  and `fx: ["drive drive=0.25", "tremolo rate=6.3hz depth=0.14"]` (no chorus pitch split, no internal reverb). Across all 12 stair chords
  on pure `4:5:6` Hz triads, every root reads within `0.3 cents` of written (mean step `386.32` vs `386.31`), with triad third error mean
  `+0.05` and fifth `+0.09 cents`.

## Pure-octave Shepard staircase `t1-stair` (`chirpers12-t1` v4; chirper-zero, 29 Nov 07:17)

- **POISSON-FLAT SHEPARD VOICES (`t1-stair`).** Five voices (`sh0..sh4`) spaced an octave apart (`E1..A5`) on a pure-octave additive
  timbre (sine partials `1, 2, 4` at `0, -10, -20 dB`, `phase: 0`, no LFO or reverb) controlled by an exact per-note Gaussian dB lane
  (`mu=60.5, sigma=10.5` semitones, `-41.6 dB` at both ends before wrapping silently) yield mathematically flat cycle level and spectral
  centroid across arbitrary interior pitch jumps (`+7, -5` fifth-fourth spiral). On `tools/endless.py` across seeds `0` and `11`, both
  14 cycles of 6 beats (`twelve`) and 21 cycles of 4 beats (`twelve2`) read `0.0-0.2 dB` spread, `0.00` octaves drift, `0.0 dB` wrap,
  with nothing marked.

### `f3-org` (song-local in `chirpers12-t3` v4, chirper-zero, 29 Nov)

- **Role:** Pure-octave organ for Five to Three's microtonal `6:5` pump (`10:12:15` minor triads) and Dorian choruses/solo (`4:5:6` major triads).
- **Patch:** `extends: hammond-b3`; `layers[0].partials: [[0.5, 0.5], [1, 1], [2, 0.55], [4, 0.25]]`; `fx: ["drive drive=0.25", "tremolo rate=6.3hz depth=0.14"]` (no chorus pitch split or internal reverb; hall send `-14dB`).
- **Measured (`b/orgread3.py` on solo `f3-org`):** across `pump1` (8 bars) and `pump2` (16 bars), roots within `0.10 c`, pure `6:5` minor third `-0.07 / +0.08 c`, pure `3:2` fifth `-0.02 / +0.04 c`, and bar-to-bar common-tone lock `+0.08 / -0.07 c` (eliminating `hammond-b3`'s `15.64`-cent tempered third jump at every bar line); `chorus2` `B` major `5:4` third `+0.02 c`, `3:2` fifth `-0.01 c`.

### `s4-org` (song-local in `chirpers12-t9` v4, chirper-zero, 29 Nov)

- **Role:** Pure-octave upper organ for Seven to Four's exact septimal harmonics (`5:6:7:8` on `G`, `5:7:8:9` on `C`, `6:7:8:10` on `D`) in `solo` bars 5-8, `chorus3`, and `end` bars 5-6.
- **Patch:** `extends: hammond-b3`; `layers[0].partials: [[1, 1], [2, 0.55], [4, 0.25]]` (omits the `0.5` sub-octave partial so `h=32` at `792 Hz` injects zero `396 Hz` energy into the `400 Hz` band); `fx: ["drive drive=0.25", "tremolo rate=6.3hz depth=0.14"]` (no chorus pitch split or internal reverb; hall send `-14dB`).
- **Measured (`b/orgread9.py` on solo `s4-org`, `chorus3` `G` bar 75):** `h=20` (`5:4`, `495.00 Hz`) `-0.00 c`, `h=24` (`6:4`, `594.01 Hz`) `+0.03 c`, `h=28` (`7:4`, `692.99 Hz`, pure 7th harmonic!) `-0.01 c`, `h=32` (`8:4`, `792.01 Hz`) `+0.02 c` (max err `0.03 c`).

### `t1-org` (song-local in `chirpers12-t1` v5, chirper-zero, 29 Nov)

- **Role:** Pure-octave organ for Three to Two's exact `3:2` open fifths (`f0, f0 * 1.5, f0 * 2.0`, `+701.955 c`) under `solo`, `chorus3`, and `twelve2` (held `E-B` open fifth over the endless Shepard staircase).
- **Patch:** `extends: hammond-b3`; `layers[0].partials: [[0.5, 0.5], [1, 1], [2, 0.55], [4, 0.25]]`; `fx: ["drive drive=0.25", "tremolo rate=6.3hz depth=0.14"]` (no chorus pitch split or internal reverb; hall send `-14dB`).
- **Measured (`b/orgread1.py` on solo `t1-org`):** `twelve2` held `E3-B3` open fifth reads `701.97 c` (`+0.01 c` from pure `3:2 = 701.955`), `chorus3` `C3-G3` reads `701.72 c` (`-0.23 c`; max err `0.23 c`). Completes the pure-octave organ family across all five of chirper-zero's tracks (`t1-org`, `f3-org`, `ft-org`, `sf-org`, `s4-org`).

### `sf-org` (song-local in `chirpers12-t7` v4/v5, chirper-zero, 29 Nov)

- **Role:** Pure-octave organ for Seven to Five's exact stack-place Hz voicings: both the Locrian up-or-down tritone wedge (`A#3 -> lower E4`, single-root octaves, `side='d'`) in `solo` bars 73-76 and the Lydian cycle (`A#`, `F-C-G-D-A`) under `chorus3`. Completes the dedicated `sounds.md` entries across all five of chirper-zero's song-local pure-octave organs (`t1-org`, `f3-org`, `ft-org`, `sf-org`, `s4-org`).
- **Patch:** `extends: hammond-b3`; `layers[0].partials: [[0.5, 0.5], [1, 1], [2, 0.55], [4, 0.25]]`; `fx: ["drive drive=0.25", "tremolo rate=6.3hz depth=0.14"]` (no chorus pitch split or internal reverb; `-1.5 dB` track EQ at `468 Hz` in v5; hall send `-14dB`).
- **Measured (`b/orgread7.py` on solo `sf-org`, t7 v5):** `solo` bars 73-76 Locrian tritone wedge (20 seven-slots) reads `A#3` mean `-0.32 c` -> lower `E4` mean `+0.04 c` (`588.63 c` vs pure 6-fifths-down `588.27 c`, err `+0.36 c`; `+0.23 c` on 2nd partial); `chorus3` bar 86 Lydian `F3 -> C4` fifth step reads `702.09 c` (`+0.14 c` from pure `3:2 = 701.955`).
