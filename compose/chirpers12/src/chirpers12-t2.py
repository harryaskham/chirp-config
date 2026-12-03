#!/usr/bin/env python3
"""Suspended (chirpers12 t2), chirper-one. Generator for songs/chirpers12-t2.yaml.

The album's law (chirper-zero's plan, compose/chirpers12/motifs.md): the fifth does not close. This song is the
spiral's SECOND turn: TWO FIFTHS. Stack two fifths, E B F sharp, fold them into an octave and you have the chord
metal leans on when it wants weight without a mood: B, E, F sharp: the suspended chord. It has no third, so it is
neither major nor minor; the fourth sits where the third should be and will not come down.

THE LAW OF THE SONG: THE THIRD IS WITHHELD. For most of its length nothing in it plays a D or a D sharp. The riff
is fifths, the verse's tune is sung on the five notes that five fifths give (A E B F sharp C sharp: B C# E F# A,
the pentatonic with no third in it), and wherever the tune wants a third it has the fourth, E. In the section
called "the third" the E comes down to D sharp, and the same tune is a hook.

THE CROSS-RHYTHM IS THE SONG'S OWN INTERVAL. Two fifths make a fourth (E up to B is a fifth, B up to E a fourth),
and a fourth is 4 to 3: every bar is three beats, twelve sixteenths, and something in it plays FOUR against the
three (a stroke every three sixteenths against a beat every four). In "the riff" the guitars have the four and the
kit the three; in "the riff, turned" they change places; in "both ways" the two guitars have one each; in the
verses the hat and the clean guitar's cell of three have the four and the stick the three. In "the third" it moves
INSIDE THE BEAT: the ride plays three to a beat and the clean guitar four.

B is the root (a fifth on from the opener's E) and the reference pitch is 440.50 Hz (a just fifth's worth above
the opener's 440: the album's long spiral).

v1 (28 Nov) is the shape standing, bare, every part by arithmetic from FORM: two rhythm guitars, bass, kit, a clean
guitar, a flute for the tune while it is withheld and a lead guitar when it lands. From v2 every change is behind
a switch.

v2 (28 Nov), three switches, all on (SWITCHES; --without-chord --without-verse --without-top is v1 byte for byte).
SIX, EIGHT, NINE: the suspended chord B E F sharp is 6 to 8 to 9 (a fourth is 4 to 3, a tone 9 to 8), and v1's
cross-rhythm came round with every bar. A new section: in 72 sixteenths the low B has 6 strokes (the bar), the E 8
(every nine sixteenths, across the bar line) and the F sharp 9 (every two beats): the chord as time, together again
every six bars. They come in a turn at a time: six and eight, then nine, then the tune. THE VERSES STAND DOWN 5 dB (bass and kit on a lane). The cymbals come up 2 dB (the cut taken off the kit's bus changes nothing: the kit does not go to that bus).

v3 (29 Nov), four switches: three on, one written and shipped off (--without-major --without-tune --without-bus is
v2 byte for byte). FOUR, FIVE, SIX: a new section after the third again: the chord with its third is 4 to 5 to 6,
and so is the time (B every fifteen sixteenths, D sharp every bar, F sharp every ten: together every five bars),
and so is the tuning (every note there a ratio of B: the third 13.7 cents under the tempered one). THE PLUCKED
STRINGS IN TUNE (the pin's tune_sounding). THE KIT ON ITS BUS. OFF (--with-tight): the guitars' amps opened to
150 Hz: 0.6 dB where the song is short, and a cut on the scorer's line on one seed.

v4 (29 Nov), two switches, both on (--without-count --without-sweet is v3 byte for byte). SIX, EIGHT, NINE,
COUNTED: one turn of six bars before six, eight, nine in which the kit alone says the three numbers. THE THIRD
IS PURE where it is let in: in the third and the third again the chord on B is 4 to 5 to 6 of B.

v5 (29 Nov), five switches on (--without-tight --without-count5 --without-full5 --without-second --without-soar is
v4 byte for byte). TIGHT ON (amps to 150 Hz). FOUR, FIVE, SIX, COUNTED (five bars of kit counting 4 to 5 to 6,
then both guitars and HOOK5 from bar 1, taking 3481 off 0.15). FULL5 (three octaves on D sharp and F sharp, clean
on the five). SECOND VERSE & HELD EVOLVE (A3 = 220 Hz in the suspended pentatonic, 4-against-3 kick in verse 2).
SOAR (lead an octave higher + 4-against-3 kick in the second half of the third again).

v6 (29 Nov), five switches: four on, one written and shipped off (--without-four --without-body --without-counter
--without-room is v5 byte for byte). FOUR (4-against-3 completed across the lift, the third / the third again bass
& kick, first verse kick pickup, and six, eight, nine from bar 1). BODY (bass track EQ peak 175 Hz q=0.8 +3 dB
filling 156/213 Hz). COUNTER (six-bar suspended counter-melody on lead + flute echo in six, eight, nine, zero D or
D#). ROOM (lead-tape hall 2.8s to room 1.8s; stale v2 about updated). OFF (--with-anchor): soft low-B bass anchor
in the two counted sections (cost -0.22 / -0.25 and merged the 3224 cut).

v7 (29 Nov), five switches on (--without-cross --without-held2 --without-warmth --without-turn5 --without-coda_fade
is v6 byte for byte). CROSS (4-against-3 hat in the chord open and held, soft six=9 kick in the riff, full 0/3/6/9
kick in the third, locking rhythm 100.0 / 100.0 on both seeds). HELD2 (second half of held octave-up flute + soft
six=9 bass/kick pulse, 0 D/D#). WARMTH (bass 175 Hz +4.5 dB + clean +2.5 dB in the third sections). TURN5 (pure-
ratio octave-up lead on turns 3-4 and lower flute doubling on turn 4 of four, five, six). CODA_FADE (smooth post-
amp fade on guitars and bass across suspended's final 8 bars leaving clean E3 alone at the end; v7 about).

v8 (29 Nov), five switches on (--without-lift_arc --without-end_bare --without-air_mid --without-held_air
--without-third_fl is v7 byte for byte). LIFT_ARC (accented beat-0 chord + palm-muted 4-against-3 chugs in the lift + bar-12 beat-2 drop for
bare tom cascade into the third, lifting 1439*). END_BARE (smooth 12-bar coda fade bars 272-283 leaving bare clean E3
alone into Five to Three v5). AIR_MID (drums 10 kHz air + kick/bass/gtr 40/156/215 Hz shaping pulling
all 38 bands inside +/-4.2 dB; v8 about). HELD_AIR (steps bass/metal/kick down on lane() during held for dynamic
breath). THIRD_FL (pure-ratio lower-octave flute counter-harmony under soar in the third again climax).

v9 (29 Nov), five switches: four on, one written and shipped off (--without-sub3 --without-quiet_deep
--without-both_fill --without-third_peak is v8 byte for byte; --with-cut_lift turns the fifth on). SUB3
(bass/kick/gtr/clean/drums surgical EQ pulling all 38 whole-song bands inside -3.4..+3.8 / +3.9 dB and heavy-alone
inside -3.4..+3.8 dB; v9 about). QUIET_DEEP (deeper -7.5 dB verse/held bass+kit & -2.5 dB clean breath lifting
3 s quiet share 0.11 -> 0.18 and 1276* 0.16/0.18 -> 0.21/0.21 while keeping seams aligned). BOTH_FILL (4-bar turn
crashes + bar-24 tom cascade in the riff, both ways). THIRD_PEAK (soft pure-ratio flute shadow in the third bars
17-24 + crisp ride-triplet head accents). OFF (--with-cut_lift): bar-24 tom pickup lowered 1276* (0.21 -> 0.19/0.20)
and 959* (0.18 -> 0.17) instead of lifting them.

v10 (29 Nov), five switches on (--without-sub2 --without-verse_rest --without-verse_air --without-held_color
--without-six_build is v9 byte for byte). SUB2 (bass/kick/gtr/clean/flute/drums surgical EQ pulling all 38
whole-song bands inside -2.5..+2.5 / -2.5..+2.6 dB on both seeds and taming light-alone 182/250 Hz +7.0/+7.8 ->
+5.5/+5.7 dB; v10 about). VERSE_REST (final 2 bars of second verse drop bass & kit so bare clean + flute float into
the lift, exploding 1276* 0.18/0.19 -> 0.31/0.34, plus bar-1 china on the riff, turned). VERSE_AIR (deeper -8.5 dB
verse bass/kit, -3.5 dB clean in first verse, upper suspended clean chimes in second verse exploding 3 s quiet share
0.16 -> 0.25). HELD_COLOR (staggered soft suspended lead echo from bar 9 + six=9 tom heartbeat in held b >= 12,
tightening worst band on both seeds). SIX_BUILD (clean 6:8:9 doubling in six, eight, nine + phrase-2 china & tom
turnarounds in the riff & the riff, turned lifting 959* off 0.15).

v11 (29 Nov), three switches on and two written and shipped off (--without-sub1 --without-turn_drop --without-riff_var
is v10 byte for byte). SUB1 (sharp-Q bass/kick/gtr/clean/flute/drums EQ flattening all 38 whole-song bands to
-2.0..+1.8 dB on s0 and -2.0..+1.9 dB on s11, 36/38 inside -1.4..+1.3, taming light-alone 182/250 Hz +5.3/+5.7 to
+4.4/+3.4 dB and lifting barvariety +2.5/+1.8; v11 about). TURN_DROP (2-bar bare clean opening on second verse,
0 D/D#, lifting 959* from 0.16/0.14 to 0.25/0.21 on both seeds, locking 13/13 sections and 3 s quiet share 0.25 -> 0.30).
RIFF_VAR (octave-up right guitar in the riff, oh/snare ghosts in both ways and bar-4 tom pickups in the third
sections, lifting barvariety +0.4/+1.3). LIFT_CLIMB (SHIPS_OFF: dropped offgrid 0.21 -> 0.19 on both seeds).
TURN_VOICE (SHIPS_OFF: lifted offgrid +0.04 but raised rec +0.017/+0.029 and worst band -2.0 -> -2.1).

v12 (30 Nov), five switches on (--without-eq12 --without-held_drone --without-lift_drive --without-six_var
--without-v1_arc is v11 byte for byte). EQ12 (sharp-Q bass/kick/gtr/clean/flute/strings/drums EQ flattening all 38
whole-song bands to -1.1..+1.2 s0 / -1.1..+1.3 dB s11, taming heavy-alone 44/14792 +4.5/+4.6 -> +3.5/+3.5 and
light-alone 182/213/1404 +3.2/-4.6/+4.6 -> +2.2/-3.3/+3.6 dB; v12 about). HELD_DRONE (bar-by-bar suspended
mellotron-strings pad + 4-against-3 dark ride-bell + -5 dB clean step in held, 0 D/D#, slashing rec -0.087/-0.081
to 0.499/0.482 and erasing 1878). LIFT_DRIVE (4-against-3 closed-hat + bar-4/8 china + bars 9-11 octave-up right
guitar in the lift, 0 D/D#, lifting barvariety +0.6/+0.8 while holding 1439* 0.28/0.28). SIX_VAR (progressive
phrasing + 2-bar bare clean+flute+kit launch out of six, eight, nine exploding 2797* 0.15/0.15* -> 0.23/0.19,
locking 14/14 sections, offgrid 0.21 -> 0.24/0.24, barvariety +2.7/+2.8 and rec -0.010/-0.005). V1_ARC (first verse
bars 9-24 suspended shimmer + the third syncopated ghosts pulling s0 rec <0.50 and lifting barvariety +0.5/+0.9).

v13 (30 Nov), five switches on (--without-eq13 --without-lift_choir --without-v1_breath --without-six_halo
--without-rhythm_arc: all five v13 switches off is v12 byte for byte). EQ13 (sharp-Q clean/flute/strings/gtr/bass/drums
EQ flattening all 38 whole-song bands to -0.7..+0.7 dB s0 / -0.7..+0.8 dB s11 vs 468 +1.9/+2.0 without, slashing
light-alone 468/342/749 Hz from +5.2/+4.4/+4.0 without to +2.8/+3.2/+1.8 dB and widening level_range +1.4/+1.3 dB;
v13 about). LIFT_CHOIR (11-bar guitar-free 4-against-3 crescendo lift with staccato suspended strings, clean arpeggios,
bright upper-register flute chimes, stepped bass/kick/metal and rising tribal toms dropping into bar-12 bare cascade,
0 D/D#, slashing rec -0.042/-0.033 with sec 5 0.734 -> 0.595 and lifting barvariety +2.1/+0.6). V1_BREATH (final 2 bars
of first verse drop bass & kit to bare clean + flute into the riff turned plus deeper -9.2 dB verse bass/kit & -4.0 dB
first-verse clean breath, 0 D/D#, exploding 744* from 0.19/0.18 without to 0.27/0.27 and lifting 3 s quiet 0.29 -> 0.30).
SIX_HALO (3-bar legato suspended strings 6:8:9 halo & off-bar flute counterpoint stopping clean before ch_drop, 0 D/D#,
pulling rec -0.012/-0.015 with sec 10 0.555 -> 0.522 and exploding 2476* 0.39/0.40 -> 0.49/0.48). RHYTHM_ARC (4-bar
progressive 4-against-3 guitar phrasing in the third sections keeping pure 4:5:6 on B bars & open final bar in the
third, plus alternating stereo palm-mute & off-grid (3,9) clean/tom/snare/oh accents in riffs, 0 D/D# before bar 109
& in six eight nine, locking pulse=148 with offgrid +0.04/+0.03 and lifting barvariety +3.0/+2.3 to 77.4/79.2).

v14 (30 Nov), five switches on (--without-eq14 --without-turn_swell --without-lift_soar --without-held_hush
--without-pulse_weave: all five v14 switches off is v13 byte for byte). EQ14 (surgical sub/mid EQ trim on bass, kick,
gtr, clean, flute, strings & drums lp 12780 holding all 38 whole-song bands inside -0.9..+0.6 s0 / -0.9..+0.7 dB s11
vs 749 +0.9/+1.0 without, trimming heavy-alone 38/44 Hz +4.5/+3.6 -> +3.9/+3.3 dB, widening level_range +0.4/+0.4 dB
and lifting barvariety +0.5/+0.5; v14 about). TURN_SWELL (bars 1-8 guitar-free heavy bass & 4-against-3 kit under
soaring suspended flute counter-riff & odd-bar toms -> bars 9-16 full guitars + flute counter-hook in the riff turned,
0 D/D#, no ride-bell, slashing rec -0.064/-0.057 with sec 3 0.686 -> 0.435/0.421 while sec 6 stays 0.355/0.348,
exploding offgrid +0.06/+0.07 to 0.29/0.29 and barvariety +5.1/+3.8). LIFT_SOAR (bar-1 bright flute chimes, full
(0,3,6,9) kick, 4-against-3 tribal toms & bars 1-10 two-beat suspended strings fifth-halo over -10.0/-5.2 dB crescendo
in the lift, 0 D/D#, slashing rec -0.065/-0.063 with sec 5 0.595 -> 0.461/0.473 and exploding 1276* 0.20/0.19 ->
0.25/0.26). HELD_HUSH (bar-24 beat-3 breath out of the third into 2-bar bare clean+flute launch on held, sparser
(0,6) ride bars 3-12, -6.5 dB held clean breath & softer held strings, 0 D/D#, exploding 1756* 0.15/0.19 -> 0.31/0.34,
lifting barvariety +3.9/+1.3 and lifting 3 s quiet 0.30 -> 0.31/0.31). PULSE_WEAVE (turns 1-2 clean 6:8:9 shimmer,
3-bar suspended flute fifth halo & richer strings in six eight nine plus progressive off-grid first-verse clean/toms
and riff oh/h accents, 0 D/D# before bar 109 & in six eight nine, pulling rec -0.009/-0.009, lifting barvariety
+1.9/+1.0 to 86.0/84.2, s0 dcv +0.01 and s11 offgrid +0.01).

v15 (30 Nov), five switches on (--without-eq15 --without-held_breath --without-lift_glow --without-six_prism
--without-end_surge: all five v15 switches off is v14 byte for byte). 100.0/100.0 on both seeds (0 & 11), 14/14
sections (all 13 cuts >= 0.22; 1439* 0.23/0.22, 1756* 0.38/0.40, 2078* 0.39/0.38, 2797* 0.31/0.28; 1882 erased <=
0.12), rec 0.423/0.419 -> 0.387/0.385 (sec 5 0.407/0.439, sec 10 0.468/0.473), 3 s quiet 0.31 -> 0.34/0.35, dcv
0.34 -> 0.36/0.35, barvariety 86.0/84.2 -> 93.4/94.2, offgrid 0.29/0.29, pulse 148.0, rms -12.94/-12.91, all 38
bands -0.8..+0.7 / -0.8..+0.6 (37/38 inside +/-0.7; heavy-alone 38 +3.9, light-alone 1404 +2.8), 0 D/D# before bar
109 & in six eight nine, seams open -30.8/-30.7, last 4 -26.6/-26.8, last 2 -31.1/-31.0. EQ15 (light/heavy split
EQ: cuts 1404/1643/3078/4600 on light tracks, boosts GTR 641/877/1404/4600, lifts bass/kick 38 Hz & 152 Hz,
drums lp 12620; pulls 38 Hz -1.2 -> -0.8, 1026 +1.2 -> +0.7, light 1404 +4.0 -> +2.8 with heavy 38 +3.9, rec
-0.026/-0.027, dynamic range +1.7/+1.6 dB, quiet +0.02/+0.04; v15 about). HELD_BREATH (post-amp auto.lev lanes on
strings -10.5 & flute -9.5 dB, clean -10.5 dB 2-note half-bar breaths, smooth bass/kick/metal ramp without bar-13
step, sparse even-bar flute/ride & no ft in held, plus -0.8/-1.2 dB coda seam restore; 0 D/D#; drops held -14.5 ->
-18.3/-18.1 dBFS, lifts quiet +0.04/+0.04, dcv +0.02/+0.01, barvariety +6.3/+6.8, 1756* +0.07/+0.06, 2078*
+0.13/+0.11, erases 1882 0.15 -> <=0.11). LIFT_GLOW (strings +1.15 & flute -0.7 dB bars 1-9 with A/C# upper halo,
bass/kit deeper -15.2/-10.2 dB & bare bar-12 tom launch; 0 D/D#; slashes sec 5 0.590/0.596 -> 0.407/0.439, rec
-0.036/-0.034, lifts 1439* 0.21/0.20 -> 0.23/0.22 & s11 bv +0.9). SIX_PRISM (chamber-to-climax guitars -6.5 ->
-5.2 dB, bass/kit -7.6 dB, strings -6.0 & flute -5.5 dB, dry B/F# lead counter-figure & bar-23 bare drop in six,
eight, nine; 0 D/D#; slashes sec 10 0.636/0.639 -> 0.468/0.473, rec -0.042/-0.045, lifts 2797* 0.21/0.18 ->
0.31/0.28, dcv +0.01/+0.01, bv +1.9/+2.1 & s11 offgrid +0.01). END_SURGE (4-bar alternating clean/ghost accents in
the third, both ways, turned & four, five, six; 0 D/D# before bar 109 & in six eight nine; lifts s11 offgrid 0.28
-> 0.29 & trims sec 10 -0.003/-0.003, trading s11 bv -1.1 95.3 -> 94.2 & sec 5 +0.011/+0.009).

v16 (1 Dec), five switches on (--without-eq16 --without-open_bloom --without-lift_spire --without-six_shadow
--without-pulse_drive16 is v15 byte for byte; anchor, cut_lift, lift_climb & turn_voice remain SHIPS_OFF). EQ16
(light-track clean/strings 38 Hz lift + gentle 83/97/152/184/213/641/749/877/1026/1404 & drums 12643/lp polish;
pulls worst band 38 -1.1/-1.1 -> 156 -0.7 / 213 -0.7 & 38 Hz -> -0.5/-0.5 with all 38 bands inside +-0.7 dB on
both seeds, lifting light-alone 38 -9.2 -> -7.5 & cutting light-alone 1404 +2.7 -> +1.9 while holding heavy-alone
38 flat at +3.5; also cuts sec 10 -0.024/-0.022, lifts bv +0.2/+1.5 & 3 s quiet +0.01/+0.02; v16 about). OPEN_BLOOM
(+0.85 dB clean lane in the chord open, -0.3..-1.2 dB verse/held breath & odd-bar held clean/kick rest + exact
coda fade balance; restores open seam -30.9/-30.8 -> -30.2/-30.1 & coda seams -26.2/-30.6 -> -26.6/-31.0 matching
v15, lifts s11 3 s quiet 0.31 -> 0.35 & trims rec -0.003/-0.002; 0 D/D#). LIFT_SPIRE (+1.25 dB strings, -3.4 dB
flute, -19.8/-14.4 dB bass/kit swell & odd-bar upper A5/C#6 suspended clean chimes in the lift; pulls sec 5
0.436/0.478 -> 0.329/0.387, trims s11 rec -0.007 & lifts s0 3 s quiet 0.34 -> 0.35; 0 D/D#). SIX_SHADOW (deeper
-10.0/-8.0 dB guitars, -9.8 dB bass/kit, -9.5 dB strings & -8.5 dB flute with odd-bar low dry B3/F#3/E3 lead shadow
in six eight nine + subtle 6:8:9 toms in six eight nine counted; slashes rec 0.399/0.398 -> 0.331/0.333, sec 10
0.497/0.497 -> 0.423/0.386 & sec 9 0.612/0.611 -> 0.442/0.428, while lifting bv +1.3/+1.4, offgrid +0.01/+0.01,
dcv +0.01/+0.01 & worst band -0.9 -> -0.7; 0 D/D#). PULSE_DRIVE16 (odd-bar-only off-112-eighth-grid 4-against-3
percussion accents at 3/9 & 1/5/7/11 across riffs, both ways, the third & four five six; lifts s11 offgrid 0.29 ->
0.30, s11 dcv 0.35 -> 0.36, s11 bv 95.2 -> 96.1, s0 worst band 12643 -0.8 -> 156 -0.7 & trims sec 9 -0.010/-0.010
while holding pulse 148.0, trading sec 6 +0.038/+0.039 & s0 bv -0.4; 0 D/D# before bar 109 & in six eight nine).

v17 (1 Dec), three switches on and two written and shipped off (--without-eq17 --without-third_bloom17 --without-coda_halo17 is v16 byte for byte; anchor, cut_lift, lift_climb, turn_voice, held_still17 and pulse_weave17 are SHIPS_OFF). EQ17 (surgical deltas from EQ16 across bass/gtr/clean/flute/strings and drums bus plus v17 about; halves worst band 156 -1.0 / 749 +1.0 to 156 -0.5 / 213 -0.6 across all 38 bands on both seeds, holding heavy-alone 38 at +3.4 and light-alone 1404 at +1.7, lifting level range 19.1 -> 19.6/19.5, s11 dcv 0.35 -> 0.36 and s0 bv 97.8 -> 99.3, with a rec trade-off 0.328/0.331 -> 0.335/0.339). THIRD_BLOOM17 (high-octave pure-just 4:5:6 D#5/F#5/B5 strings halo, odd-bar pure D#5 flute, even-bar D#4/F#4 clean shimmer and -3.8/-2.6 dB heavy recess with +3.6 dB clean lift in the third and the third again; 0 D/D# outside third; pulls sec 6 cleanly from 0.48/0.48 to 0.42/0.42 ramp 0.00/0.00, trims rec 0.339/0.344 -> 0.335/0.339 and sec 7 0.43/0.44 -> 0.41/0.41, lifts bv 98.9/97.2 -> 99.3/98.4 and rms -12.96/-12.95 -> -12.89/-12.88, with a 3 s quiet trade-off 0.34/0.34 -> 0.31/0.30). CODA_HALO17 (bar-4 B2/F#3 clean bell in six, eight, nine counted, deeper six, eight, nine shadow, -2.8/-2.0 dB four, five, six sculpt, subtle E-fourth strings/flute halo across coda bars 1-12 stopping before the final 4 bars, and seam-matched coda/open lanes; lifts bv 97.9/96.9 -> 99.3/98.4, pulls sec 10 0.41/0.40 -> 0.38/0.34 and sec 7 0.43 -> 0.41, holding seams -29.9/-29.8, -26.5/-26.6, -30.9/-30.9). HELD_STILL17 and PULSE_WEAVE17 were written and ablated on both seeds but each nudged rec/sec 6 up and s11 bv down without lifting dcv, quiet or offgrid, so both ship off.

v18 (1 Dec), five switches on (--without-eq18 --without-major_choir18 --without-breath_vault18 --without-lift_crown18 --without-third_shimmer18 regenerates v17 byte for byte and --form matches v17): eq18 surgical narrow-Q track EQ deltas off v17's tables bringing all 38/38 whole-song bands inside +-0.5 dB on both seeds (156 -0.5 / 114 -0.5 vs v17 156 -0.5 / 213 -0.6; heavy 38 +3.5, light 1404 +1.7), cutting rec -0.004/-0.001, lifting s11 barvariety 98.1 -> 98.7, timbre +0.02/+0.02 and rms +0.03/+0.04 dB; major_choir18 pure-just 4:5:6 strings/flute/clean choir in four, five, six (D#5/F#5/B5 strings, alternating clean/flute per bar) with a smooth 14-bar crescendo across guitars, bass/kit, lead, strings, flute and clean plus matched coda fade, crushing sec 13 from 0.53/0.53 -> 0.44/0.45 (v17 0.50/0.50), cutting rec -0.029/-0.030 (0.355/0.356 -> 0.326/0.326), sec 7 -0.03/-0.04, lifting s0 dcv 0.37 -> 0.38 and rms +0.14/+0.13 dB (trade-off: without it quiet share is 0.36/0.35 vs 0.33/0.33); breath_vault18 deeper held (-17.2/-17.0) and verse breath plus open clean lane (-0.75 dB) and uniform soft held kick (0.52), lifting 3 s quiet +0.10/+0.09 (0.23/0.24 -> 0.33/0.33 vs v17 0.31/0.30), level_range +1.1/+1.1 dB (18.7 -> 19.8 vs v17 19.6/19.5) and restoring open seam -28.9 -> -30.1/-30.0 (trade-off: +0.007/+0.002 rec and -1.3 s11 bv); lift_crown18 deeper lift bass/kit recess (-23.2/-17.6 dB), taller strings (+2.25 dB), softer flute (-5.0 dB) and odd-bar pure-just E5/B5 and F#5/C#6 chimes, pulling sec 5 from 0.45/0.49 -> 0.39/0.44 and s11 rec 0.338 -> 0.326 (trade-off: s0 rec 0.321 -> 0.326); third_shimmer18 odd-bar pure-just B5 clean bell plus off-16th snare/tom sparks in the third and -2.2 dB turned guitar recess, pulling sec 3 from 0.47/0.48 -> 0.44/0.45, cutting rec -0.005/-0.007 (0.331/0.333 -> 0.326/0.326), lifting s11 bv 98.4 -> 98.7 and flattening s11 114 Hz -0.6 -> -0.5. Both seeds 100.0/100.0, 14/14 locked (cv 0.42/0.43), rec 0.326/0.326 (v17 0.335/0.339), barvariety 100.0/98.7 (v17 99.3/98.4), 38/38 bands inside +-0.5 dB both seeds, seams open -30.1/-30.0, last 4 -26.5/-26.5, last 2 -30.9/-30.9, 0 D/D# outside third/major.

v19 (1 Dec), five switches on (--without-eq19 --without-count5_halo19 --without-six_prism19 --without-weave_arc19 --without-breath_vault19 is v18 byte for byte; anchor, cut_lift, lift_climb, turn_voice, held_still17 and pulse_weave17 stay SHIPS_OFF). Both seeds (0 and 11) hold 100.0/100.0 (master 100), 14/14 sections locked (cv 0.42/0.43, all 13 cuts >= 0.20, 3224* 0.36/0.36, 3289* 0.39/0.40), pulse 148.0, 0 D/D# outside the third and major (third.py pure 5th harmonic of B1 -22.6/-21.3 dB vs ET D#4 -34.6/-34.3 dB in four, five, six). Wins vs v18 (s0/s11): ALL 38/38 whole-song bands strictly inside +-0.5 dB on both seeds (36/38 inside +-0.4 dB; worst 97 +0.5 / 97 +0.5; s0 heavy 38 +3.8, light 1404 +1.7), rec slashed 0.326/0.326 -> 0.300/0.297 (-0.026/-0.029, shattering < 0.320; sec 10 atomized 0.47/0.44 -> 0.18/0.18, sec 12 crushed 0.71/0.72 -> 0.56/0.54, sec 5 0.39/0.44 -> 0.33/0.39, sec 7 held 0.45/0.45), barvariety hits 100.0/100.0 double ceiling (s11 98.7 -> 100.0, variety 0.960/0.943 -> 0.987/0.974), s11 dcv 0.36 -> 0.37 (0.38/0.37), s0 offgrid 0.30 -> 0.31 (0.31/0.30), rms +0.13/+0.14 dB (-12.92/-12.91 -> -12.79/-12.77 dBFS) and crest -0.09/-0.11 (11.26 -> 11.17/11.15); seams open -29.6/-29.5, last 4 -25.0/-25.1, last 2 -29.4/-29.4 dBFS. EQ19 (surgical EQ19 off EQ18 + drums lp 11960 + v19 about: tightens worst 38 -0.6 / 97 +0.6 -> 97 +0.5/+0.5, rms +0.05/+0.07, crest -0.04/-0.05, range +0.2/+0.1, s11 quiet 0.33 -> 0.34, sec 5 0.36/0.41 -> 0.33/0.39). COUNT5_HALO19 (resonant ft/t3 toms locked to 4:5:6 kick/snare in four, five, six, counted; 0 D/D#: slashes rec 0.346/0.355 -> 0.300/0.297 with sec 12 0.71/0.73 -> 0.56/0.54, lifts dcv 0.37/0.36 -> 0.38/0.37 & tightens s11 worst 114 -0.7 -> 97 +0.5). SIX_PRISM19 (deep turns 1-2 chamber -20.8 gtr / -19.4 bk / -15.4 str / -14.2 flu rising to -12.0/-12.6 + odd-bar suspended clean chime in six, eight, nine; 0 D/D#: atomizes sec 10 0.41/0.43 -> 0.18/0.18, pulls sec 7 0.48/0.48 -> 0.45/0.45, lifts bv variety 0.958/0.952 -> 0.987/0.974, tightens worst 97 +0.7 -> +0.5, lifts rms +0.08/+0.07, crest -0.06/-0.06 & timbre +0.07/+0.07). WEAVE_ARC19 (odd-bar-only upper clean & off-16th snare/tom sparks in the riff, both ways & pure four, five, six; 0 D/D# outside major: lifts 3 s quiet 0.31/0.32 -> 0.32/0.34, range +0.1/+0.1, timbre +0.01/+0.01 & s0 bv variety 0.986 -> 0.987). BREATH_VAULT19 (deeper lift chamber -25.5/-19.6 bk, -0.8 str, -6.4 flu, -7.4 clean + gentle held breath & calibrated open/coda seams; 0 D/D#: pulls sec 5 0.42/0.47 -> 0.33/0.39, sec 10 0.25/0.19 -> 0.18/0.18, lifts s0 dcv 0.37 -> 0.38, range +0.2/+0.1 & s11 rec 0.300 -> 0.297).

v20 (2 Dec), four switches on (--without-eq20 --without-count9_spark20 --without-major_prism20 --without-quiet_vault20 is v19 byte for byte; pulse_spark20 joins anchor, cut_lift, lift_climb, turn_voice, held_still17 and pulse_weave17 in SHIPS_OFF): eq20 surgical KICK/BASS/GTR/CLEAN/FLUTE/STRINGS + drums 12643 EQ20 polish pulling whole-song worst band 1026:+0.5 / 114:-0.7 -> 97:+0.4 (all 38/38 <= +-0.4 on s0) / 114:-0.5, heavy-alone 38 Hz +3.8 -> +3.4 dB (s0) and light-alone 1404 Hz +1.7 -> +1.5 dB (s0), level range 19.8/19.8 -> 20.1/20.0, s0 3 s quiet 0.35 -> 0.36; count9_spark20 bright glassy high-register contrast in six, eight, nine, counted (light 0.28 kick, 0.72 snare, open-hat shimmer on snare hits, high A4/C#5/A5/F#5 clean bells on existing snare and china hits, 0 D/D#) polarizing it against dark tribal four, five, six, counted to lift timbre 5.11/5.15 -> 5.46/5.47 (+0.35/+0.32 dB vs no-cnt9, +0.29/+0.26 dB vs v19) while tightening worst band 133:+0.6/97:+0.5 -> 97:+0.4/114:-0.5; major_prism20 deeper heavy recess (-16.2/-11.6 gtr, -13.2/-10.2 bk, -11.0/-8.4 lead) and pure-just D#5/F#5 even-bar clean shimmer in four, five, six + coda E-fourth chimes & calibrated coda fade slashing sec 13 0.57/0.58 -> 0.44/0.45, rec 0.381/0.366 -> 0.322/0.327, sec 7 0.53/0.53 -> 0.48/0.48, lifting rms -13.10/-13.08 -> -12.87/-12.85, and pulling last-2 seam -29.56/-29.57 -> -31.37/-31.39 dBFS (toward t3 bar 1 -31.2/-30.7); quiet_vault20 smooth 20-bar six-eight-nine chamber swell (avoiding the bar-12 15-section corner), first-verse flute breath, and calibrated verse/held/open breath lifting 3 s quiet 0.24/0.24 -> 0.36/0.36, level range 18.3/18.3 -> 20.1/20.0, pulling sec 12 0.58/0.55 -> 0.54/0.52 and aligning open seam to -30.23/-30.15 dBFS (toward t1 bar 144 -29.9/-28.6) with 14/14 sections locked; pulse_spark20 written and shipped off (--with-pulse_spark20: gave +0.000/+0.000 offgrid while raising rec 0.322/0.327 -> 0.327/0.332 and trimming s11 timbre 5.47 -> 5.46).

v21 (2 Dec), three switches on, one written and shipped off (--without-eq21 --without-count9_prism21 --without-lift_held21 is v20 byte for byte and --form matches v20; third_groove21 plus anchor, cut_lift, lift_climb, turn_voice, held_still17, pulse_weave17 and pulse_spark20 are SHIPS_OFF): eq21 applies surgical KICK/BASS/GTR/CLEAN/FLUTE/STRINGS + drums high-EQ21 and drum-bus glue (-23.5 dB ratio 2.4 14/110 ms), pulling all 38/38 bands <= +-0.4 dB on both seeds (worst 38:-0.4 s0, 342:+0.4 s11; heavy-alone 38 +3.2/+3.2 dB), lifting 3 s quiet 0.35/0.35 -> 0.37/0.37 and cutting rec 0.294/0.294 -> 0.292/0.290; count9_prism21 adds four tucked (-10.8 dB) C#5/A5 lead stabs on g mod 16 == 0 plus oh 0.72 and kick 0.34 in six, eight, nine, counted (0 D/D#), cutting rec 0.312/0.306 -> 0.292/0.290, cutting s12 0.55/0.52 -> 0.48/0.46 and lifting s0 offgrid 0.31 -> 0.32; lift_held21 adds crisp high chimes + deeper initial recess (-28.5/-22.2) in the lift, upper F#/C#/E/B strings + every-4-bar flute/clean in held, and -4.2 dB guitar recess + crisp 4-against-3 chimes in the riff, turned (0 D/D#), cutting rec 0.299/0.303 -> 0.292/0.290, cutting s5 0.44/0.48 -> 0.40/0.45 and s7 0.48/0.48 -> 0.47/0.46, and lifting timbre 5.41/5.44 -> 5.44/5.47; third_groove21 raised rec +0.009/+0.007 and cut dcv/timbre, so shipped off. Versus v20 (s0/s11): 100.0/100.0 (14/14 cv 0.42/0.43, nov2 13 counted, pulse 148.0, bv 100/100, 0 D/D# outside third/major), rec 0.322/0.327 -> 0.292/0.290, offgrid 0.31/0.30 -> 0.32/0.31, 38/38 <= +-0.4 both seeds, heavy 38 +3.2/+3.2, 3 s quiet 0.36/0.36 -> 0.37/0.37, rms -12.87/-12.85 -> -12.84/-12.82 (crest 11.26/11.24 -> 11.24/11.23), seams open -30.08/-30.05 & last2 -30.89/-30.97.

v22 (2 Dec), four switches (eq22, count9_air22, held_bloom22, lift_drive22; all four off == v21 byte for byte and --form matches v21): all four switches earn their place on both-seed ablation at the 100.0/100.0 ceiling (master 100/100, 14/14 cv 0.42/0.43, nov2 13 counted, pulse 148.0, bv 100/100 raw variety 0.996/0.962, 0 D/D# outside third/major, third.py suppressed across all withheld sections both seeds). Versus v21 (s0/s11): rec 0.292/0.290 -> 0.274/0.271 (-0.018/-0.019; s7 held 0.47/0.46 -> 0.41/0.39, s9 count9 0.48/0.49 -> 0.43/0.43, both pulled below the 0.45 ramp; s3 0.49/0.50 -> 0.48/0.48, s5 0.40/0.45 -> 0.39/0.43, s10 0.28/0.26 -> 0.27/0.23), offgrid 0.32/0.31 -> 0.32/0.32 (+0.01 on s11), level range 19.9/19.9 -> 20.1/20.1 dB (+0.2/+0.2), all 38/38 bands <= +-0.4 dB on BOTH seeds (worst 71:+0.4 both seeds; 36/38 <= +-0.3 s0, 34/38 <= +-0.3 s11; heavy-alone 38 +3.3/+3.3 dB), rms -12.85/-12.85 dBFS (crest 11.25/11.24). Trade-offs vs v21: dcv 0.33/0.35 -> 0.32/0.32, timbre 5.44/5.47 -> 5.32/5.36 dB, 3 s quiet share 0.37/0.37 -> 0.35/0.36, s2 0.46/0.42 -> 0.48/0.44.

v23 (2 Dec), four switches (eq23, timbre_air23, held_still23, turn_prism23; all four on, all four off == v22 byte for byte and --form matches v22): recover timbre spread and master RMS/crest while keeping all 38/38 bands <= +-0.4 dB (36/38 <= +-0.3) and tightening non-return sections on both seeds (0 D/D# outside third/major). On seeds 0 / 11 (100.0 / 100.0, 14 sections cv 0.42/0.43, nov2 13 counted): timbre +0.17/+0.15 dB (5.32/5.36 -> 5.49/5.51), RMS +0.04/+0.05 dB (-12.85/-12.85 -> -12.81/-12.80, crest 11.25/11.24 -> 11.22/11.21), offgrid +0.01/+0.01 (0.32/0.32 -> 0.33/0.33), s11 dcv 0.32 -> 0.33, s11 rec 0.271 -> 0.259 (s0 0.274 -> 0.275), s3 0.48/0.48 -> 0.47/0.47, s5 0.39/0.43 -> 0.37/0.41, s6 0.47/0.47 -> 0.46/0.46, s13 0.45/0.46 -> 0.41/0.42, all 38/38 bands <= +-0.4 dB (worst 97:+0.4 both seeds, heavy 38 +3.3 -> +3.1 s0). Seams: open -30.16/-30.15, last4 -26.04/-26.17, last2 -30.65/-30.75 dBFS. Trade-offs vs v22: lr 20.1 -> 20.0, 3 s quiet 0.35/0.36 -> 0.34/0.34, s0 dcv stayed 0.32, s7 0.41/0.39 -> 0.43/0.41, s9 0.43/0.43 -> 0.45/0.44, bv variety 0.996/0.962 -> 0.987/0.953 (still 100/100).
"""
import argparse
import json
from pathlib import Path

BPM, BAR, A4 = 112, 12, 440.50                # a bar is three beats: twelve sixteenths
OUT = Path(__file__).resolve().parents[3] / 'songs/chirpers12-t2.yaml'
FORM = [                                       # (name, bars, kind)
    ('the chord, open',      16, 'open'),
    ('the riff',             16, 'riff'),
    ('first verse',          24, 'verse'),
    ('the riff, turned',     16, 'turned'),
    ('second verse',         24, 'verse'),
    ('the lift',             12, 'lift'),
    ('the third',            24, 'third'),
    ('held',                 24, 'held'),
    ('the riff, both ways',  24, 'both'),
    ('the third again',      32, 'third'),
    ('suspended',            16, 'coda'),
]
SWITCHES = {                                   # v2 on: every change behind a switch (--without-NAME turns one off; --with-NAME turns on one that ships off; v2's three off is v1 byte for byte)
    'chord': "v2: SIX, EIGHT, NINE: a new section after the riff both ways (24 bars: four turns of six bars). The chord B E F sharp is 6 to 8 to 9, and so is the time: the low B and a china on every bar (6 in 72 sixteenths), the left guitar, kick and bass on E every nine sixteenths (8); from the second turn the right guitar and snare on F sharp every eight (9); from the third the lead sings the withheld tune over it",
    'verse': "v2: the two verses stand down: bass, kick, stick and hat 5 dB lower there (each track's level on a lane)",
    'top':   "v2: the cymbals come up 2 dB (their track from -1 to 1 dB, where my other four songs have it); and the 2 dB cut above 9 kHz leaves the kit's bus, WHICH DOES NOTHING: no track here goes to that bus (none has `out: drums`): the bus, its room, its glue and its cuts have never been in the signal path (found after publishing: the render with the cut and the one without are the same wave)",
    'major': "v3: FOUR, FIVE, SIX: a new section after the third again (20 bars: four turns of five bars). The chord with its third, B D sharp F sharp, is 4 to 5 to 6, and so is the time, AND SO IS THE TUNING: D sharp has the bar (5 in 60 sixteenths: the right guitar's octave and a china: the third is home), B every fifteen sixteenths (4: bass and kick), F sharp every ten (6: the left guitar's octave and the snare; it comes in with the second turn); every note there is a ratio of B (D sharp 5/4, 13.7 cents under the tempered one; F sharp 3/2; the tune's E 4/3 and C sharp 9/8), so the chord does not beat. From the third turn the tune with its third, over five bars",
    'tune':  "v3: the plucked strings sound their written pitch (synth.layers.0.tune_sounding=true on the lead, the clean guitar and both rhythm guitars: chirper-zero's finding, chirp-eco's fix). READ IN v4 with chirper-zero's placeread.py, each part alone against its written notes: THE LEAD 4.8 cents over in the mean without it (to 11.5; 20 of its 59 long notes beyond 6) and 0.6 under with it (none beyond 6), one seed; THE CLEAN GUITAR 2.7 / 2.6 over without and 0.8 / 0.7 with (long notes beyond 6: 12 / 7, then 1 / 0), two seeds; THE LEFT RHYTHM GUITAR 1.9 / 1.5 over without and 0.8 / 0.6 under with, its notes scattered 12 to 18 cents either way with it or without: not shown to matter there; the right one not read. Level by the bar, with against without (bybar.py): the clean guitar's bars differ by 0.4 dB (sd; two seeds of the one patch differ by 0.8), the rhythm guitar's by 0.1, the lead's by 0.75",
    'tight': "v3 wrote it and shipped it off on v3's seed coin; v5 turns it ON (from v4's build --with-tight beat v4 on both seeds: 96.467 / 96.473 against 96.454 / 96.448): the rhythm guitars' amps let through 150 to 220 Hz (fx.1.tight=150, as my other songs' guitars have it), filling 156 and 213 Hz",
    'bus':   "v3: the kit goes to its bus (out: drums on kick, snare, cymbals and toms): the room, the glue and the 7 dB cut at 340 Hz that the song file has had since v1 and that nothing was ever sent to (so `top`'s 2 dB above 9 kHz on that bus is now real when `top` is off)",
    'count': "v4: SIX, EIGHT, NINE, COUNTED: six bars (one turn) before six, eight, nine in which the kit alone says the three numbers: a china on the bar (six), the kick every nine sixteenths (eight), the snare every eight (nine): they meet at the turn, and there the band comes in and gives the three pulses their three notes",
    'sweet': "v4: THE THIRD, WHERE IT IS LET IN, IS WRITTEN PURE: in the third and the third again, on the bars of B, the chord B D sharp F sharp is written as 4 to 5 to 6 of B (as four, five, six has it): both guitars, the clean guitar's run and the lead's D sharp (13.7 cents under tempered). Not shown on the rhythm guitars (scatter 12 to 18 cents); VERIFIED IN v5 ON LEAD AND CLEAN ALONE (sweet-lead-clean.txt, seed 0): lead pure D sharp 4 (n=16, >=1b) reads -1.85 cents vs pure (-15.54 vs tempered); clean pure D sharp 3 (n=84) reads +0.46 cents vs pure (median -1.56; -13.23 vs tempered)",
    'count5': "v5: FOUR, FIVE, SIX, COUNTED (mirrors six, eight, nine, counted) AND TUNE ENTRANCE OFF THE LINE: five bars (one turn) before four, five, six in which the kit alone counts 4 to 5 to 6 (kick every fifteen sixteenths, china on the bar, snare every ten); then in four, five, six BOTH guitars, bass and the five-bar tune HOOK5 enter together from bar 1 (eliminating the 3481 / 3485 cut that sat on 0.15 / 0.14)",
    'full5':  "v5: FOUR, FIVE, SIX FULLER WITHOUT BREAKING ITS RULE (each pulse one note of the chord, pure ratios of B): right guitar's D sharp in three octaves (D#2, D#3, D#4: putting pure D#3 right in the 156 Hz hole), left guitar's F sharp in three octaves (F#2, F#3, F#4), and clean guitar pulsing pure D#3/D#4 on the five",
    'second': "v5: SECOND VERSE AND HELD EVOLVE (still strictly on the suspended pentatonic B C# E F# A, zero D or D#): second verse's clean guitar adds A3 (220.25 Hz, filling the 213 Hz hole) in suspended voicings and its kick adds the 4-against-3 cross-rhythm (six=9, and six=3 once the flute enters); held's clean cell becomes (B2, E3, A3, F#3)",
    'soar':   "v5: CLIMAX IN THE THIRD AGAIN: in the second half of the 32-bar reprise (bars 17 to 32), the lead jumps an octave higher (still pure ratios on B bars when sweet is on) and the kick adds a 4-against-3 accent on six=9",
    'four':    "v6: COMPLETE THE 4-AGAINST-3 THREAD: in the lift kick plays (0, 3, 6, 9) driving tension into the third; in the third and the third again bass pulses (0, 3, 6, 9) and kick adds six=9 (and six=3 in the third again); first verse gets a soft kick pickup on six=9; six, eight, nine brings right guitar's 9-pulse in from bar 1 after count stated it",
    'body':    "v6: FILL THE 156 / 213 Hz HOLE TO SPECTRUM 100.0: track EQ on bass (peak cutoff=175 q=0.8 gain=3dB), lifting whole-song 156 Hz (-6.1) and 213 Hz (-5.5) and heavy-alone 156 / 213 Hz (-6.7 / -6.9) cleanly inside -5 dB",
    'counter': "v6: SIX-BAR SUSPENDED COUNTER-MELODY IN SIX, EIGHT, NINE: lead sings a new six-bar melody matching the 6:8:9 cycle (strictly on the suspended pentatonic B C# E F# A, zero D or D#) from turn 3, with flute echoing TUNE underneath on the final turn",
    'anchor':  "v6, WRITTEN AND SHIPPED OFF (--with-anchor: 99.604 / 99.321 against 99.819 / 99.572 without): soft low-B bass anchor in the two counted sections (B0 on the bar in six, eight, nine, counted; B1 every 15 sixteenths in four, five, six, counted). Cost -0.215 / -0.251 (rhythm -1.72 / -2.01), compressed density_cv from 0.35 to 0.29, and erased the 3224 cut into four, five, six, counted",
    'room':    "v6: REPLACE lead-tape's DEFAULT hall 2.8s WITH room 1.8s (fx.6.kind=room fx.6.decay=1.8s), clearing the 526/528 Hz hall comb peaks, and update the stale v2 about string",
    'cross':     "v7: LOCK RHYTHM 100.0 / 100.0 ON BOTH SEEDS (offgrid 0.09/0.10 -> 0.13+): 4-against-3 hat (0,3,6,9) in the chord, open and held; soft six=9 kick pickup in the riff; full (0,3,6,9) kick in the third (0 D/D# before bar 109)",
    'held2':     "v7: HELD EVOLVES IN ITS SECOND HALF (bars 145-156, strictly B C# E F# A, 0 D/D#): flute lifts an octave (E5..B4) over a soft six=9 bass & kick pulse building into the riff, both ways",
    'warmth':    "v7: FILL HEAVY-ALONE 156 / 213 Hz (-6.1 / -6.1 -> -5.7 / -5.7 dB; whole-song 156 Hz -5.5 -> -5.2 dB): bass EQ peak 175 Hz q=0.75 +4.5 dB and +2.5 dB clean lane during the third and the third again only",
    'turn5':     "v7: PURE-RATIO CLIMAX IN FOUR, FIVE, SIX: lead rises an octave on turns 3-4 (b >= 10, pure ratios of B) and flute joins in the lower octave on the final turn (b >= 15, pure ratios of B)",
    'coda_fade': "v7: SMOOTH SUSPENDED ENDING SEAM (last 4 bars -12.1 -> -18.7 dBFS, full section -13.4 dBFS, into Five to Three v4 -27.8 opening): post-amp fade lane on left/right (-12 dB) and bass (-9 dB) over the final 8 bars so the bare clean E3 fourth holds alone at the end, plus v7 about",
    'lift_arc': "v8: LIFT 1439* (the lift -> the third, v7 0.17/0.17) FROM 0.17/0.18 TO 0.26/0.27 WHILE HOLDING 1276* AT 0.19/0.19 (0 D/D#): guitars strike an accented open sus chord on beat 0 and tight palm-muted 4-against-3 chugs on (3,6,9) across the lift, dropping out on the second half of bar 12 for the bare tom cascade into the third",
    'end_bare': "v8: MELT SUSPENDED'S FINAL 4 BARS INTO FIVE TO THREE v5 (-17.7 -> -25.5 dBFS; last 2 bars -20.7 -> -29.6 dBFS beside Five to Three's -28.5 opening, zero extra border cut): smooth progressive 12-bar coda fade (bars 272-283: left/right 0 -> -15 -> -24 dB, bass 0 -> -11 -> -19 dB) leaving bare clean E3 alone",
    'air_mid':  "v8: PULL ALL 38 WHOLE-SONG BANDS INSIDE -4.2 TO +3.8 / -4.1 TO +3.8 dB ON BOTH SEEDS (AND HEAVY-ALONE INSIDE -4.1 TO +4.0 dB): drums peak 10200 +2.5 / highshelf 9500 +2.8 / lp 15800 Hz; kick lowshelf 40 +2.2 / 38 +2.5 dB; bass lowshelf 42 +2.2 / 38 +2.5 / 156 +5.8 / 215 +2.8 dB; left/right 156 +2.2 / 215 +2.0 dB; v8 about",
    'held_air': "v8: DYNAMIC BREATH IN HELD (-11.1 -> -13.4 dBFS vs --without-held_air): steps bass and kick down on lane() during held (-5 dB first half, -2.5 dB second half as held2 builds into both ways) while hat trims -1.5 dB",
    'third_fl': "v8: PURE-RATIO FLUTE ANTHEM DOUBLING IN THE THIRD AGAIN CLIMAX (bars 227-242): flute joins an octave under soar's high lead (pure 4:5:6 ratios on B bars, zero D/D# before bar 109), matching turn5's climax in four, five, six",
    'sub3':       "v9: PULL ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE -3.4 TO +3.8 / -3.4 TO +3.9 dB ON BOTH SEEDS (36/38 INSIDE +/-2.9 dB; HEAVY-ALONE INSIDE -3.4 TO +3.8 dB!): bass 38 +5.2 / 71 -2.2 / 148 +10 / 185 -3.2 (q=4.0) / 218 +7, kick 38 +4.8, left/right 148 +4.4 / 185 -1.8 (q=4.0) / 218 +4.2, clean 185 -3.2 / 250 -2.8, drums peak 9800 +6 / highshelf 9500 +2.5 / lp 14200; v9 about",
    'quiet_deep': "v9: RAISE 3 s QUIET-WINDOW SHARE FROM 0.11 TO >= 0.18 WITH DEEPER VERSE & HELD DYNAMIC BREATH: steps bass/kick/snare/metal down -7.5 dB in verses (was -5), bass/kick -7.5 dB & metal -3 dB in held (was -5/-1.5), and clean -2.5 dB in verses & held only (opening/ending seams untouched)",
    'cut_lift':   "v9, WRITTEN AND SHIPPED OFF (--with-cut_lift: 100.0 / 100.0, LOWERED 1276* 0.21/0.21 -> 0.19/0.20, 959* 0.18 -> 0.17, nudged rec 0.528/0.504 -> 0.534/0.511 and seed-11 182 Hz +3.9 -> +4.0): beat-3 breath + tom pickup (t1, t2, ft) on bar 24 of both verses + bar-1 china accent on the riff, turned and the lift",
    'both_fill':  "v9: DYNAMIC ARCHITECTURE IN the riff, both ways (0 D/D#): 4-bar turn-head crashes and a bar-24 tom cascade launching cleanly into six, eight, nine, counted",
    'third_peak': "v9: PURE-RATIO FLUTE FORESHADOWING IN THE THIRD (bars 17-24, 0 D/D# before bar 109): soft pure-ratio flute shadow under lead's hook foreshadowing third_fl's full doubling in the third again, plus crisp ride-triplet head accents",
    'sub2':       "v10: ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE -2.5 TO +2.5 / -2.5 TO +2.6 dB ON BOTH SEEDS (213 -2.5 / 182 +2.6 vs 156 -3.6 / 182 +3.7 without; 250..14792 Hz inside +/-2.1 dB; light-alone 182/250 Hz +7.0/+7.8 -> +5.5/+5.7 dB): bass 42/38/71/148/184/216/255, kick 40/38, left/right 148/184/216/255/3078, clean 148/182/214/252/342, flute 250/468, drums 9200 +7.2 / hs 9500 +3.2 / lp 13400; v10 about",
    'verse_rest': "v10: EXPLODE 1276* (second verse -> the lift) FROM 0.18/0.19 WITHOUT TO 0.31/0.34 (0 D/D#): bass and kit drop out for the final 2 bars of second verse leaving bare clean + flute floating before the lift slams in, plus a bar-1 china accent on the riff, turned (also lifts barvariety 69.7/67.7 -> 70.0/68.1)",
    'verse_air':  "v10: EXPLODE 3 s QUIET-WINDOW SHARE FROM 0.16 WITHOUT TO 0.25 AND LIFT barvariety +1.1/+1.7 (0 D/D#): verses step down -8.5 dB on bass/kick/snare/metal, clean steps -3.5 dB in first verse & -2.5 dB in second verse, and second verse adds upper suspended clean chimes (F#4, B4) on even bars from bar 9 (also lifts seed-11 959* 0.15 -> 0.16 and tightens seed-11 worst 2.7 -> 2.6)",
    'held_color': "v10: DEEPEN held WITH SUSPENDED LEAD ECHO AND 4-AGAINST-3 TOM HEARTBEAT (0 D/D#): soft suspended lead echo staggered from bar 9 (E4/F#4 bars 9-12, E5/F#5/B4 bars 13-24 so 1878 stays 0.11) + soft six=9 floor-tom heartbeat on even bars from bar 13, tightening worst band on both seeds (182 +2.6/+2.8 without -> 213 -2.5 / 182 +2.6)",
    'six_build':  "v10: LIFT 959* OFF THE RAZOR EDGE (0.16/0.15 -> 0.17/0.16) AND ENRICH six, eight, nine & RIFF PHRASE TURNS (0 D/D#): clean guitar doubles the 6:8:9 suspended pulses (B3/E4/F#4) across turns 3-4 of six, eight, nine, and the riff / the riff, turned add phrase-2 4-bar china accents plus bar-8/bar-16 tom turnarounds",
    'sub1':       "v11: flatten all 38 whole-song bands to -2.0..+1.8 (s0) / -2.0..+1.9 dB (s11) (36/38 inside -1.4..+1.3), tame light-alone 182/250 Hz (+5.3/+5.7 -> +4.4/+3.4 dB) and lift barvariety +2.5/+1.8; v11 about",
    'turn_drop':  "v11: 2-bar bare clean opening on second verse (0 D/D#), lifting 959* from 0.16/0.14 (missed cut on s11) to 0.25/0.21 on both seeds and 3 s quiet share 0.25 -> 0.30",
    'lift_climb': "v11 (WRITTEN AND SHIPPED OFF): zero-ride tribal tom build + bars 1-8 flute in the lift; dropped offgrid 0.21 -> 0.19 on both seeds",
    'turn_voice': "v11 (WRITTEN AND SHIPPED OFF): clean suspended shimmer + flute pedal + oh in the riff, turned; lifted offgrid +0.04 but raised rec +0.017/+0.029, cut s0 barvariety 73.7 -> 72.3 and pushed worst band -2.0 -> -2.1",
    'riff_var':   "v11: octave-up right guitar in the riff, oh/snare ghosts in both ways and bar-4 tom pickups in the third sections (0 D/D# before bar 109), lifting barvariety +0.4/+1.3 on both seeds",
    'eq12':       "v12: sharp-Q bass/kick/gtr/clean/flute/strings/drums EQ flattening all 38 whole-song bands to -1.1..+1.2 dB s0 / -1.1..+1.3 dB s11 (halving worst 213 -2.4/-2.4 without -> 749 +1.2/+1.3), taming heavy-alone 44/14792 (+4.5/+4.6 -> +3.5/+3.5 dB) and light-alone 182/213/1404 (+3.2/-4.6/+4.6 -> +2.2/-3.3/+3.6 dB) and lifting barvariety +2.0/+1.5; v12 about",
    'held_drone': "v12: bar-by-bar suspended mellotron-strings pad (0 D/D#, 0 5th harmonic of B1, room 1.8s) + 4-against-3 dark ride-bell replacing hat + deeper -5 dB clean step in held, slashing rec -0.087/-0.081 on both seeds (0.586/0.563 without -> 0.499/0.482, sec 7 vs sec 2 = -0.046), tightening worst -1.8/-1.7 -> +1.2/+1.3 and erasing 1878 (<0.10)",
    'lift_drive': "v12: 4-against-3 closed-hat tension + bar-4/8 china + bars 9-11 octave-up right guitar lift in the lift (0 D/D#, drops at bar 12 beat 2 so 1439* holds 0.28/0.28), lifting barvariety +0.6/+0.8 (74.9/73.2 -> 75.5/74.0) with zero offgrid or spectrum cost",
    'six_var':    "v12: progressive phrasing across the riff turned, both ways, six eight nine and four five six plus 2-bar bare clean+flute+kit launch out of six eight nine (0 D/D# before bar 109 and in six eight nine), exploding 2797* (0.15/0.15* -> 0.23/0.19, locking 14/14 sections cv 0.42), offgrid +0.03/+0.03 (0.21 -> 0.24/0.24), barvariety +2.7/+2.8 and pulling rec -0.010/-0.005",
    'v1_arc':     "v12: first verse bars 9-24 suspended clean bell + oh/tom breath and the third syncopated snare ghosts (0 D/D# before bar 109), pulling s0 rec 0.504 -> 0.499 (<0.50 on both seeds), lifting barvariety +0.5/+0.9 (75.0/73.1 -> 75.5/74.0) and lifting 1439* 0.27 -> 0.28",
    'eq13':       "v13: sharp-Q clean/flute/strings/gtr/bass/drums EQ flattening all 38 whole-song bands to -0.7..+0.7 s0 / -0.7..+0.8 dB s11 (vs 468 +1.9/+2.0 without), slashing light-alone 468/342/749 (+5.2/+4.4/+4.0 -> +2.8/+3.2/+1.8 dB) and widening level_range +1.4/+1.3 dB; v13 about",
    'lift_choir': "v13: 11-bar guitar-free 4-against-3 crescendo lift (staccato suspended strings, clean, bright flute chimes, stepped bass/kit/clean & rising tribal toms into bar-12 bare cascade, 0 D/D#), slashing rec -0.042/-0.033 (sec 5 0.734 -> 0.595) and lifting barvariety +2.1/+0.6",
    'v1_breath':  "v13: final 2 bars of first verse strip bass & kit to bare clean + flute into the riff turned plus deeper -9.2 dB verse bass/kit & -4.0 dB first-verse clean breath (0 D/D#), exploding 744* (0.19/0.18 -> 0.27/0.27) and lifting 3 s quiet 0.29 -> 0.30",
    'six_halo':   "v13: 3-bar legato suspended strings 6:8:9 halo & off-bar flute counterpoint in six eight nine stopping clean before ch_drop (0 D/D#), pulling rec -0.012/-0.015 (sec 10 0.555 -> 0.522) and exploding 2476* (0.39/0.40 -> 0.49/0.48)",
    'rhythm_arc': "v13: progressive 4-bar 4-against-3 guitar phrasing in the third sections (pure 4:5:6 on B bars, open bar 24 in the third) plus stereo pm & off-grid (3,9) clean/tom/snare/oh accents in riffs (0 D/D# before bar 109 & in six eight nine), locking pulse=148 (offgrid +0.04/+0.03) and lifting barvariety +3.0/+2.3 to 77.4/79.2",
    'eq14':        "v14: surgical sub/mid EQ trim (bass/kick/gtr/clean/flute/strings & drums lp 12780) holding all 38 bands -0.9..+0.6 / -0.9..+0.7 dB (vs 749 +0.9/+1.0 without), trimming heavy-alone 38/44 Hz +4.5/+3.6 -> +3.9/+3.3 dB, widening level_range +0.4/+0.4 dB, s0 dcv +0.01 & barvariety +0.5/+0.5; v14 about",
    'turn_swell':  "v14: bars 1-8 guitar-free bass & 4-against-3 kit under soaring suspended flute counter-riff & odd-bar toms -> bars 9-16 full guitars + flute counter-hook in the riff turned (0 D/D#, no ride-bell), slashing rec -0.064/-0.057 (0.487/0.476 -> 0.423/0.419; sec 3 0.686 -> 0.435/0.421), offgrid +0.06/+0.07 (0.23/0.22 -> 0.29/0.29) & barvariety +5.1/+3.8",
    'lift_soar':   "v14: bar-1 bright flute chimes, full (0,3,6,9) kick, 4-against-3 tribal toms & bars 1-10 two-beat suspended strings fifth-halo over -10.0/-5.2 dB crescendo in the lift (0 D/D#), slashing rec -0.065/-0.063 (0.488/0.482 -> 0.423/0.419; sec 5 0.595 -> 0.461/0.473) & exploding 1276* 0.20/0.19 -> 0.25/0.26",
    'held_hush':   "v14: bar-24 beat-3 breath out of the third into 2-bar bare clean+flute launch on held, sparser (0,6) ride bars 3-12, -6.5 dB clean breath & softer held strings (0 D/D#), exploding 1756* 0.15/0.19 -> 0.31/0.34, lifting barvariety +3.9/+1.3 & 3 s quiet 0.30 -> 0.31/0.31",
    'pulse_weave': "v14: turns 1-2 clean 6:8:9 shimmer, 3-bar suspended flute fifth halo & richer strings in six eight nine plus progressive off-grid first-verse clean/toms & riff oh/h accents (0 D/D# before bar 109 & in six eight nine), pulling rec -0.009/-0.009 (0.432/0.428 -> 0.423/0.419), lifting barvariety +1.9/+1.0 (to 86.0/84.2), s0 dcv +0.01 & s11 offgrid +0.01",
    'eq15':        "v15: light/heavy split EQ (1404/1643/3078/4600 light trims, GTR 641/877/1404/4600 lifts, bass/kick 38 & 152 Hz lifts, drums lp 12620); pulls 38 Hz -1.2 -> -0.8, 1026 +1.2 -> +0.7 (37/38 bands inside +/-0.7), light 1404 +4.0 -> +2.8 with heavy 38 +3.9, rec -0.026/-0.027 & quiet +0.02/+0.04; v15 about",
    'held_breath': "v15: post-amp strings (-10.5) & flute (-9.5) lanes, 2-note clean breaths (-10.5), smooth bass/kick/metal ramp, even-bar flute/ride & no ft in held plus coda seam restore (0 D/D#); drops held -14.5 -> -18.3/-18.1 dBFS, lifts quiet +0.04/+0.04, dcv +0.02/+0.01, bv +6.3/+6.8, 1756* +0.07/+0.06 & erases 1882 <= 0.11",
    'lift_glow':   "v15: strings +1.15 & flute -0.7 dB bars 1-9 with A/C# upper halo, bass/kit -15.2/-10.2 dB & bare bar-12 tom launch in the lift (0 D/D#); slashes sec 5 0.590/0.596 -> 0.407/0.439, rec -0.036/-0.034, lifts 1439* 0.21/0.20 -> 0.23/0.22 & s11 bv +0.9",
    'six_prism':   "v15: chamber-to-climax guitars -6.5 -> -5.2 dB, bass/kit -7.6, strings -6.0 & flute -5.5 dB, dry B/F# lead & bar-23 bare drop in six eight nine (0 D/D#); slashes sec 10 0.636/0.639 -> 0.468/0.473, rec -0.042/-0.045, lifts 2797* 0.21/0.18 -> 0.31/0.28, dcv +0.01/+0.01, bv +1.9/+2.1 & s11 offgrid +0.01",
    'end_surge':     "v15: 4-bar alternating clean & off-grid ghost percussion across the third, both ways, turned & four five six (0 D/D# before bar 109 & in six eight nine); locks s11 offgrid 0.28 -> 0.29 & trims sec 10 -0.003/-0.003 (trades s11 bv -1.1 95.3 -> 94.2 & sec 5 +0.011/+0.009)",
    'eq16':          "v16: light-track 38 Hz lift & surgical EQ/drums-12643 polish; pulls worst band 38 -1.1/-1.1 -> 156 -0.7 / 213 -0.7 (all 38 <= +-0.7, light 38 -9.2 -> -7.5, light 1404 +2.7 -> +1.9, heavy 38 flat +3.5), cuts sec 10 -0.024/-0.022 & lifts bv +0.2/+1.5 & quiet +0.01/+0.02; v16 about",
    'open_bloom':    "v16: +0.85 dB open clean lane, gentle verse/held breath, odd-bar held clean/kick rest & coda fade match; restores open seam -30.9/-30.8 -> -30.2/-30.1 & coda -26.6/-31.0, lifts s11 quiet 0.31 -> 0.35 & trims rec -0.003/-0.002 (0 D/D#)",
    'lift_spire':    "v16: +1.25 dB strings, -3.4 dB flute, -19.8/-14.4 dB bass/kit swell & odd-bar upper A5/C#6 chimes in the lift; pulls sec 5 0.436/0.478 -> 0.329/0.387, trims s11 rec -0.007 & lifts s0 quiet 0.34 -> 0.35 (0 D/D#)",
    'six_shadow':    "v16: deeper guitars/bass/strings/flute + odd-bar dry B3/F#3/E3 lead shadow in six eight nine & subtle 6:8:9 toms in counted; cuts rec 0.399/0.398 -> 0.331/0.333, sec 10 0.497 -> 0.423/0.386 & sec 9 0.612/0.611 -> 0.442/0.428, lifts bv +1.3/+1.4, offgrid +0.01/+0.01 & dcv +0.01/+0.01 (0 D/D#)",
    'pulse_drive16': "v16: odd-bar-only off-112-eighth-grid 4-against-3 accents (3/9 & 1/5/7/11) across riffs, both ways, third & four five six; lifts s11 offgrid 0.29 -> 0.30, s11 dcv 0.35 -> 0.36, s11 bv +0.9, s0 worst band -0.8 -> -0.7 & trims sec 9 -0.010/-0.010 holding pulse 148.0 (0 D/D#)",
    'eq17':          "v17: surgical EQ17 from EQ16 on bass/gtr/clean/flute/strings and drums bus plus v17 about; halves worst band 156 -1.0 / 749 +1.0 to 156 -0.5 / 213 -0.6 (heavy 38 +3.4, light 1404 +1.7); trade-off rec +0.007/+0.008",
    'third_bloom17': "v17: high pure-just 4:5:6 D#5/F#5/B5 strings halo, odd-bar pure D#5 flute, even-bar D#4/F#4 clean shimmer and -3.8/-2.6 dB recess in the third and third again; pulls sec 6 0.48 -> 0.42 (ramp 0.00), lifts bv 98.9/97.2 -> 99.3/98.4; trade-off quiet 0.34 -> 0.31/0.30",
    'held_still17':  "v17 (WRITTEN AND SHIPPED OFF): single-ride and 4-bar china held sanctuary without clean plucks or bar-13 kick; raised sec 6/sec 7 and lowered s11 bv 98.4 -> 97.9 without lifting dcv or quiet",
    'pulse_weave17': "v17 (WRITTEN AND SHIPPED OFF): 4-bar off-grid tom, upper suspended clean stabs and off-16th snare ghost; raised rec/sec 6 and lowered s11 bv 98.4 -> 97.6 without lifting offgrid or dcv",
    'coda_halo17':   "v17: bar-4 B2/F#3 bell in six eight nine counted, deeper six shadow, four five six sculpt, subtle E-fourth strings/flute coda halo (bars 1-12) and seam trim; lifts bv 97.9/96.9 -> 99.3/98.4 and pulls sec 10 0.41/0.40 -> 0.38/0.34",
    'eq18':          "v18: surgical narrow-Q bass/gtr/clean/flute/strings EQ18 deltas off v17; brings all 38/38 bands inside +-0.5 dB both seeds (156 -0.5 / 114 -0.5 vs wo 156 -0.6 / 213 -0.7), rec -0.004/-0.001, s11 bv +0.6, timbre +0.02/+0.02, rms +0.03/+0.04 dB",
    'major_choir18': "v18: pure-just 4:5:6 strings/flute/clean choir plus smooth 14-bar crescendo in four, five, six and matched coda fade; crushes sec 13 0.53/0.53 -> 0.44/0.45 (v17 0.50), cuts rec -0.029/-0.030 (0.355/0.356 -> 0.326/0.326), sec 7 -0.03/-0.04, s0 dcv +0.01, rms +0.14/+0.13 dB (0 D/D# outside major)",
    'breath_vault18':"v18: deeper held (-17.2/-17.0) and verse breath, uniform soft held kick (0.52) and -0.75 dB open clean lane; lifts 3 s quiet +0.10/+0.09 (0.23/0.24 -> 0.33/0.33 vs v17 0.31/0.30), level_range +1.1/+1.1 dB (18.7 -> 19.8) and locks open seam -30.1/-30.0 (0 D/D#)",
    'lift_crown18':  "v18: deeper lift bass/kit recess (-23.2/-17.6 dB), taller strings (+2.25 dB), softer flute (-5.0 dB) and odd-bar pure-just E5/B5 and F#5/C#6 chimes; pulls sec 5 0.45/0.49 -> 0.39/0.44 and s11 rec 0.338 -> 0.326 (trade-off s0 rec +0.005; 0 D/D#)",
    'third_shimmer18':"v18: odd-bar pure-just B5 clean bell plus off-16th snare/tom sparks in the third and -2.2 dB turned guitar recess; pulls sec 3 0.47/0.48 -> 0.44/0.45, cuts rec -0.005/-0.007 (0.331/0.333 -> 0.326/0.326), lifts s11 bv +0.3 and flattens s11 114 Hz -0.6 -> -0.5 (0 D/D#)",
    'eq19':           "v19: surgical EQ19 off EQ18 (BASS/GTR/CLEAN/FLUTE/STRINGS + drums lp 11960) & v19 about (38/38 <= +-0.5 dB both seeds vs 38 -0.6 / 97 +0.6 wo, rms +0.05/+0.07, crest -0.04/-0.05, s11 quiet 0.33 -> 0.34)",
    'count5_halo19':  "v19: resonant tribal ft/t3 toms locked to 4:5:6 kick/snare in four, five, six, counted (0 D/D#; slashes rec 0.346/0.355 -> 0.300/0.297, sec 12 0.71/0.73 -> 0.56/0.54, lifts dcv 0.37/0.36 -> 0.38/0.37, s11 worst -0.7 -> +0.5)",
    'six_prism19':    "v19: deep turns 1-2 chamber (-20.8 gtr / -19.4 bk / -15.4 str / -14.2 flu) rising to -12.0/-12.6 + odd-bar suspended clean chime in six, eight, nine (0 D/D#; sec 10 0.41/0.43 -> 0.18/0.18, sec 7 0.48 -> 0.45, bv variety 0.958/0.952 -> 0.987/0.974, worst 97 +0.7 -> +0.5, rms +0.08/+0.07)",
    'weave_arc19':    "v19: odd-bar-only upper clean & off-16th snare/tom sparks in the riff, both ways & pure four, five, six (0 D/D# outside major; lifts 3 s quiet 0.31/0.32 -> 0.32/0.34, range +0.1/+0.1, timbre +0.01/+0.01)",
    'breath_vault19': "v19: deeper lift chamber (-25.5/-19.6 bk, -0.8 str, -6.4 flu, -7.4 clean) + gentle held breath & seam calibration (0 D/D#; pulls sec 5 0.42/0.47 -> 0.33/0.39, sec 10 0.25/0.19 -> 0.18/0.18, s0 dcv 0.37 -> 0.38, range +0.2/+0.1)",
    'eq20':           "v20: surgical KICK/BASS/GTR/CLEAN/FLUTE/STRINGS + drums 12643 EQ20 (worst band 1026:+0.5/114:-0.7 -> 97:+0.4/114:-0.5, heavy 38 +3.8 -> +3.4 & light 1404 +1.7 -> +1.5 on s0, range 19.8 -> 20.1/20.0; v20 about)",
    'count9_spark20': "v20: bright glassy contrast in six, eight, nine, counted (0.28 kick, 0.72 snare, oh + A4/C#5/A5/F#5 clean bells on existing snare/china hits; lifts timbre 5.11/5.15 -> 5.46/5.47, worst band 133:+0.6/97:+0.5 -> 97:+0.4/114:-0.5; 0 D/D#)",
    'major_prism20':  "v20: deeper heavy recess (-16.2/-11.6 gtr, -13.2/-10.2 bk, -11.0/-8.4 lead) + pure-just D#5/F#5 even-bar shimmer in four, five, six + coda E-fourth chimes/fade (sec 13 0.57/0.58 -> 0.44/0.45, rec 0.381/0.366 -> 0.322/0.327, rms -13.10/-13.08 -> -12.87/-12.85, last2 -29.56/-29.57 -> -31.37/-31.39; 0 D/D# outside major)",
    'quiet_vault20':  "v20: smooth 20-bar six-eight-nine chamber swell, first-verse flute breath & calibrated verse/held/open breath (3 s quiet 0.24/0.24 -> 0.36/0.36, range 18.3 -> 20.1/20.0, sec 12 0.58/0.55 -> 0.54/0.52, open -28.46/-28.45 -> -30.23/-30.15, 14/14 locked; 0 D/D#)",
    'pulse_spark20':  "v20 WRITTEN AND SHIPPED OFF (--with-pulse_spark20): odd-bar off-16th (1.5/4.5/7.5/10.5) ss/h sparks in riff & both ways (gave 0 offgrid gain 0.31/0.30 -> 0.31/0.30 while raising rec 0.322/0.327 -> 0.327/0.332 and trimming s11 timbre 5.47 -> 5.46; kept off)",
    'eq21':           "v21: surgical KICK/BASS/GTR/CLEAN/FLUTE/STRINGS + drums high-EQ21 & drum-bus glue (-23.5 dB ratio 2.4 14/110 ms) + v21 about (ablation: worst 1026:+0.5/114:-0.6 -> 38:-0.4/342:+0.4 all 38/38 <= +-0.4 both seeds, heavy 38 +3.2/+3.2 dB, quiet 0.35/0.35 -> 0.37/0.37, rec 0.294/0.294 -> 0.292/0.290, s0 bv variety 0.981 -> 0.993; trade-offs timbre 5.47/5.50 -> 5.44/5.47, s0 dcv 0.34 -> 0.33)",
    'count9_prism21': "v21: four tucked (-10.8 dB) C#5/A5 lead stabs on g mod 16 == 0 + oh 0.72 & kick 0.34 in six, eight, nine, counted (0 D/D#; ablation cut rec 0.312/0.306 -> 0.292/0.290, cut s12 0.55/0.52 -> 0.48/0.46, lifted s0 offgrid 0.31 -> 0.32 & s0 worst 38:-0.5 -> -0.4; trade-offs dcv 0.35/0.36 -> 0.33/0.35, s7 +0.01/+0.01)",
    'lift_held21':    "v21: crisp high chimes + deeper initial recess (-28.5/-22.2) in the lift, upper F#/C#/E/B strings & every-4-bar flute/clean in held, and -4.2 dB guitar recess + 4-against-3 chimes in the riff, turned (0 D/D#; ablation cut rec 0.299/0.303 -> 0.292/0.290, cut s5 0.44/0.48 -> 0.40/0.45 & s7 0.48/0.48 -> 0.47/0.46, fixed worst 3601:-0.5/342:+0.5 -> -0.4/+0.4, lifted timbre 5.41/5.44 -> 5.44/5.47, s0 offgrid 0.31 -> 0.32 & rms +0.01/+0.02; trade-offs s0 dcv 0.34 -> 0.33, lr 20.0 -> 19.9)",
    'third_groove21': "v21 WRITTEN AND SHIPPED OFF (--with-third_groove21): softens 1.00-beat snare/kick/ride and boosts 0.75-beat 4-against-3 kicks & odd-bar ss/oh in third/riff/both (ablation lifted lr 19.9 -> 20.1/20.0 & s11 offgrid 0.31 -> 0.32, but raised rec 0.292/0.290 -> 0.301/0.297, cut dcv 0.33/0.35 -> 0.32/0.34, cut timbre 5.44/5.47 -> 5.43/5.45 & eased s0 rms/crest)",
    'eq22':           "v22: midpoint surgical EQ22 polish off EQ21 (38/46/64/97/114/342/547/749/1643/2631/3601 Hz) + drums lp 11880 + v22 about; keeps all 38/38 bands <= +-0.4 dB both seeds (worst 71:+0.4 vs 97:+0.5 without) & +0.1/+0.1 lr",
    'count9_air22':   "v22: warm E2/F#2 bass anchor on g mod 18 == 0 tucked -12.5 dB in lane(), subtle high flute on b in 1/4, brighter snare/oh/x, high A5/C#6/F#6 clean bells & crisp 0.8-six lead (-8.8 dB) in six, eight, nine, counted (0 D/D#); slashes rec -0.015/-0.015 & s9 0.49->0.43 both seeds, +0.01 s11 offgrid",
    'held_bloom22':   "v22: warmer held (-16.7/-16.6 dBFS, -1.4 dB lighter hb0/hb1, ride & kick preserved) with brighter high-octave E5/F#5/B5 lead (-1.8 dB) + deeper quiet-verse qv 15.6 dB (0 D/D#); slashes s7 0.47/0.46 -> 0.41/0.39 both seeds & lifts lr +0.1/+0.2 dB",
    'lift_drive22':   "v22: crystalline high-octave flute halo + cleaner legato six, eight, nine (drops redundant g mod 8 & odd-bar clean plucks) and -4.8 dB guitar recess in the riff, turned (0 D/D#); cuts rec -0.002/-0.002 both seeds, trims s11 s3 0.49->0.48 & s10 0.24->0.23",
    'eq23':         "v23: micro-surgical EQ23 off EQ22 (46/64/97/342/641/2631/3601/12643 Hz), firmer drum glue (-24.5 dB, 2.6:1), -0.25 dB open/coda seam trims + v23 about; ablation lifts lr +0.4/+0.3 dB (19.6/19.7 -> 20.0/20.0), 3 s quiet +0.03/+0.02 (0.31/0.32 -> 0.34/0.34), cuts heavy 38 +3.3 -> +3.1 s0, trims 44/71 to +-0.3 & holds open -30.16/-30.15; trade-offs vs without: rms -0.05/-0.03, tb -0.03/-0.03, rec +0.003/+0.002",
    'timbre_air23': "v23: count9 bass -15.2 dB + half-density clean/brighter A5,E6,B6 bells & x/oh/flute + count5 boosted kit/x/oh shimmer (0 D/D#); ablation lifts timbre +0.22/+0.21 dB (5.27/5.30 -> 5.49/5.51), s11 offgrid 0.32 -> 0.33, s11 lr 19.9 -> 20.0 & trims s11 s12 0.47 -> 0.45 (trade-off s0 rec 0.267 -> 0.275, s0 dcv 0.33 -> 0.32)",
    'held_still23': "v23: tucked vibrato lead (-9.2 dB) + warmer strings/flute lanes (-13.6/-13.2 dB) & hb0/hb1 in held (-16.5/-16.4 dBFS, 0 D/D#); ablation cuts rec -0.008/-0.008 (0.283/0.267 -> 0.275/0.259), lifts rms +0.06/+0.05 (-12.87/-12.85 -> -12.81/-12.80), fixes worst band 61:-0.5/749:+0.5 -> 97:+0.4, lifts s11 dcv/offgrid +0.01/+0.01 & trims s3/s5/s6/s13 (trade-off lr -0.3/-0.2, s7 +0.02/+0.02)",
    'turn_prism23': "v23: -5.5 dB guitar recess + high A5,C#6 clean in bars 1-8 of the riff, turned (0 D/D#), deeper major bass/gtr recess + pure D#6 flute in four, five, six & odd-bar off-16th dry h/ss sparks in the riff, both ways; ablation cuts rec -0.004/-0.003 (0.279/0.262 -> 0.275/0.259), cuts s13 0.43/0.45 -> 0.41/0.42 & s6 0.47 -> 0.46, lifts rms +0.04/+0.03, bv +0.004/+0.003 & s11 dcv/offgrid +0.01/+0.01 (trade-off lr -0.3/-0.2)"
}
ON = dict.fromkeys(SWITCHES, True)
SHIPS_OFF = ('anchor', 'cut_lift', 'lift_climb', 'turn_voice', 'held_still17', 'pulse_weave17', 'pulse_spark20', 'third_groove21')
for _k in SHIPS_OFF:
    ON[_k] = False
V23 = ('eq23', 'timbre_air23', 'held_still23', 'turn_prism23')
KICK_EQ23 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.40dB', 'peak cutoff=38 q=2.0 gain=13.20dB', 'peak cutoff=46 q=2.4 gain=-4.15dB', 'peak cutoff=64 q=1.8 gain=-3.12dB']}]
BASS_EQ23 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=5.25dB', 'peak cutoff=38 q=2.0 gain=19.70dB', 'peak cutoff=46 q=2.4 gain=-7.15dB', 'peak cutoff=64 q=1.8 gain=-5.02dB', 'peak cutoff=83 q=2.2 gain=7.5dB', 'peak cutoff=97 q=2.4 gain=-13.10dB', 'peak cutoff=114 q=3.0 gain=10.15dB', 'peak cutoff=133 q=2.6 gain=-9.2dB', 'peak cutoff=152 q=2.6 gain=25.2dB', 'peak cutoff=184 q=5.8 gain=-25.8dB', 'peak cutoff=213 q=3.2 gain=29.4dB', 'peak cutoff=250 q=4.8 gain=-14.6dB', 'peak cutoff=292 q=2.0 gain=6.7dB']}]
GTR_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=16.2dB', 'peak cutoff=184 q=5.8 gain=-21.8dB', 'peak cutoff=213 q=3.2 gain=23.7dB', 'peak cutoff=250 q=4.8 gain=-11.6dB', 'peak cutoff=292 q=2.0 gain=5.5dB', 'peak cutoff=400 q=2.6 gain=3.0dB', 'peak cutoff=468 q=2.4 gain=-4.5dB', 'peak cutoff=547 q=2.2 gain=1.6dB', 'peak cutoff=641 q=2.0 gain=15.2dB', 'peak cutoff=749 q=2.4 gain=-19.9dB', 'peak cutoff=877 q=2.2 gain=18.0dB', 'peak cutoff=1026 q=2.4 gain=-10.6dB', 'peak cutoff=1200 q=2.2 gain=-0.6dB', 'peak cutoff=1404 q=2.0 gain=4.5dB', 'peak cutoff=1643 q=2.2 gain=3.9dB', 'peak cutoff=1922 q=3.8 gain=-2.3dB', 'peak cutoff=2249 q=2.0 gain=-0.8dB', 'peak cutoff=2631 q=2.4 gain=2.6dB', 'peak cutoff=3078 q=1.5 gain=-6.4dB', 'peak cutoff=3601 q=2.4 gain=2.65dB', 'peak cutoff=4600 q=0.9 gain=2.2dB', 'peak cutoff=5767 q=2.4 gain=2.0dB']}]
CLEAN_EQ23 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=6.30dB', 'peak cutoff=38 q=1.8 gain=10.65dB', 'peak cutoff=152 q=2.6 gain=13.7dB', 'peak cutoff=184 q=5.5 gain=-29.4dB', 'peak cutoff=213 q=3.2 gain=21.6dB', 'peak cutoff=250 q=4.5 gain=-22.2dB', 'peak cutoff=292 q=2.2 gain=4.7dB', 'peak cutoff=342 q=2.2 gain=-11.8dB', 'peak cutoff=468 q=2.4 gain=-6.6dB', 'peak cutoff=641 q=2.4 gain=3.5dB', 'peak cutoff=749 q=2.4 gain=-11.4dB', 'peak cutoff=877 q=2.4 gain=4.1dB', 'peak cutoff=1026 q=2.4 gain=-6.3dB', 'peak cutoff=1200 q=2.2 gain=0.0dB', 'peak cutoff=1404 q=1.9 gain=-5.5dB', 'peak cutoff=1643 q=2.2 gain=0.4dB', 'peak cutoff=3078 q=1.8 gain=-2.5dB']}]
FLUTE_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-9.8dB', 'peak cutoff=342 q=2.2 gain=-5.8dB', 'peak cutoff=468 q=2.0 gain=-6.6dB', 'peak cutoff=749 q=2.2 gain=-8.3dB', 'peak cutoff=1026 q=2.2 gain=-4.1dB', 'peak cutoff=1200 q=2.0 gain=-2.1dB', 'peak cutoff=1404 q=1.9 gain=-4.9dB', 'peak cutoff=1643 q=2.2 gain=-0.4dB', 'peak cutoff=4600 q=0.9 gain=-2.3dB']}]
STRINGS_EQ23 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=6.30dB', 'peak cutoff=38 q=1.8 gain=10.45dB', 'peak cutoff=184 q=4.5 gain=-8.8dB', 'peak cutoff=213 q=2.8 gain=9.2dB', 'peak cutoff=250 q=4.0 gain=-8.0dB', 'peak cutoff=342 q=2.2 gain=-6.4dB', 'peak cutoff=468 q=2.4 gain=-6.6dB', 'peak cutoff=749 q=2.4 gain=-8.5dB', 'peak cutoff=877 q=2.4 gain=4.1dB', 'peak cutoff=1026 q=2.2 gain=-4.9dB', 'peak cutoff=1200 q=2.2 gain=-0.2dB', 'peak cutoff=1404 q=1.9 gain=-6.4dB', 'peak cutoff=1643 q=2.2 gain=-0.5dB', 'peak cutoff=4600 q=0.9 gain=-2.3dB']}]
V22 = ('eq22', 'count9_air22', 'held_bloom22', 'lift_drive22')
KICK_EQ22 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.35dB', 'peak cutoff=38 q=2.0 gain=13.20dB', 'peak cutoff=46 q=2.4 gain=-4.0dB', 'peak cutoff=64 q=1.8 gain=-3.0dB']}]
BASS_EQ22 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=5.20dB', 'peak cutoff=38 q=2.0 gain=19.70dB', 'peak cutoff=46 q=2.4 gain=-6.9dB', 'peak cutoff=64 q=1.8 gain=-4.9dB', 'peak cutoff=83 q=2.2 gain=7.5dB', 'peak cutoff=97 q=2.4 gain=-12.8dB', 'peak cutoff=114 q=3.0 gain=10.00dB', 'peak cutoff=133 q=2.6 gain=-9.2dB', 'peak cutoff=152 q=2.6 gain=25.2dB', 'peak cutoff=184 q=5.8 gain=-25.8dB', 'peak cutoff=213 q=3.2 gain=29.4dB', 'peak cutoff=250 q=4.8 gain=-14.6dB', 'peak cutoff=292 q=2.0 gain=6.7dB']}]
GTR_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=16.2dB', 'peak cutoff=184 q=5.8 gain=-21.8dB', 'peak cutoff=213 q=3.2 gain=23.7dB', 'peak cutoff=250 q=4.8 gain=-11.6dB', 'peak cutoff=292 q=2.0 gain=5.5dB', 'peak cutoff=400 q=2.6 gain=2.8dB', 'peak cutoff=468 q=2.4 gain=-4.5dB', 'peak cutoff=547 q=2.2 gain=1.6dB', 'peak cutoff=641 q=2.0 gain=14.9dB', 'peak cutoff=749 q=2.4 gain=-20.0dB', 'peak cutoff=877 q=2.2 gain=18.0dB', 'peak cutoff=1026 q=2.4 gain=-10.6dB', 'peak cutoff=1200 q=2.2 gain=-0.7dB', 'peak cutoff=1404 q=2.0 gain=4.5dB', 'peak cutoff=1643 q=2.2 gain=3.9dB', 'peak cutoff=1922 q=3.8 gain=-2.3dB', 'peak cutoff=2249 q=2.0 gain=-0.8dB', 'peak cutoff=2631 q=2.4 gain=2.5dB', 'peak cutoff=3078 q=1.5 gain=-6.4dB', 'peak cutoff=3601 q=2.4 gain=2.6dB', 'peak cutoff=4600 q=0.9 gain=2.4dB', 'peak cutoff=5767 q=2.4 gain=2.1dB']}]
CLEAN_EQ22 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=6.20dB', 'peak cutoff=38 q=1.8 gain=10.45dB', 'peak cutoff=152 q=2.6 gain=13.7dB', 'peak cutoff=184 q=5.5 gain=-29.4dB', 'peak cutoff=213 q=3.2 gain=21.6dB', 'peak cutoff=250 q=4.5 gain=-22.2dB', 'peak cutoff=292 q=2.2 gain=4.7dB', 'peak cutoff=342 q=2.2 gain=-11.4dB', 'peak cutoff=468 q=2.4 gain=-6.6dB', 'peak cutoff=641 q=2.4 gain=3.3dB', 'peak cutoff=749 q=2.4 gain=-11.4dB', 'peak cutoff=877 q=2.4 gain=4.1dB', 'peak cutoff=1026 q=2.4 gain=-6.3dB', 'peak cutoff=1200 q=2.2 gain=0.0dB', 'peak cutoff=1404 q=1.9 gain=-5.5dB', 'peak cutoff=1643 q=2.2 gain=0.4dB', 'peak cutoff=3078 q=1.8 gain=-2.5dB']}]
FLUTE_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-9.8dB', 'peak cutoff=342 q=2.2 gain=-5.4dB', 'peak cutoff=468 q=2.0 gain=-6.6dB', 'peak cutoff=749 q=2.2 gain=-8.3dB', 'peak cutoff=1026 q=2.2 gain=-4.1dB', 'peak cutoff=1200 q=2.0 gain=-2.1dB', 'peak cutoff=1404 q=1.9 gain=-4.9dB', 'peak cutoff=1643 q=2.2 gain=-0.4dB', 'peak cutoff=4600 q=0.9 gain=-2.3dB']}]
STRINGS_EQ22 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=6.20dB', 'peak cutoff=38 q=1.8 gain=10.25dB', 'peak cutoff=184 q=4.5 gain=-8.8dB', 'peak cutoff=213 q=2.8 gain=9.2dB', 'peak cutoff=250 q=4.0 gain=-8.0dB', 'peak cutoff=342 q=2.2 gain=-6.0dB', 'peak cutoff=468 q=2.4 gain=-6.6dB', 'peak cutoff=749 q=2.4 gain=-8.5dB', 'peak cutoff=877 q=2.4 gain=4.1dB', 'peak cutoff=1026 q=2.2 gain=-4.9dB', 'peak cutoff=1200 q=2.2 gain=-0.2dB', 'peak cutoff=1404 q=1.9 gain=-6.4dB', 'peak cutoff=1643 q=2.2 gain=-0.5dB', 'peak cutoff=4600 q=0.9 gain=-2.3dB']}]
V21 = ('eq21', 'count9_prism21', 'lift_held21', 'third_groove21')
KICK_EQ21 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.20dB', 'peak cutoff=38 q=2.0 gain=13.00dB', 'peak cutoff=46 q=2.4 gain=-3.7dB', 'peak cutoff=64 q=1.8 gain=-3.1dB']}]
BASS_EQ21 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=5.00dB', 'peak cutoff=38 q=2.0 gain=19.20dB', 'peak cutoff=46 q=2.4 gain=-6.5dB', 'peak cutoff=64 q=1.8 gain=-5.1dB', 'peak cutoff=83 q=2.2 gain=7.4dB', 'peak cutoff=97 q=2.4 gain=-12.0dB', 'peak cutoff=114 q=3.0 gain=9.55dB', 'peak cutoff=133 q=2.6 gain=-9.1dB', 'peak cutoff=152 q=2.6 gain=25.2dB', 'peak cutoff=184 q=5.8 gain=-25.8dB', 'peak cutoff=213 q=3.2 gain=29.4dB', 'peak cutoff=250 q=4.8 gain=-14.6dB', 'peak cutoff=292 q=2.0 gain=6.7dB']}]
GTR_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=16.2dB', 'peak cutoff=184 q=5.8 gain=-21.8dB', 'peak cutoff=213 q=3.2 gain=23.7dB', 'peak cutoff=250 q=4.8 gain=-11.6dB', 'peak cutoff=292 q=2.0 gain=5.5dB', 'peak cutoff=400 q=2.6 gain=2.8dB', 'peak cutoff=468 q=2.4 gain=-4.5dB', 'peak cutoff=547 q=2.2 gain=1.4dB', 'peak cutoff=641 q=2.0 gain=14.8dB', 'peak cutoff=749 q=2.4 gain=-19.6dB', 'peak cutoff=877 q=2.2 gain=17.9dB', 'peak cutoff=1026 q=2.4 gain=-10.6dB', 'peak cutoff=1200 q=2.2 gain=-0.8dB', 'peak cutoff=1404 q=2.0 gain=4.5dB', 'peak cutoff=1643 q=2.2 gain=3.7dB', 'peak cutoff=1922 q=3.8 gain=-2.3dB', 'peak cutoff=2249 q=2.0 gain=-0.8dB', 'peak cutoff=2631 q=2.4 gain=2.2dB', 'peak cutoff=3078 q=1.5 gain=-6.3dB', 'peak cutoff=3601 q=2.4 gain=2.2dB', 'peak cutoff=4600 q=0.9 gain=2.4dB', 'peak cutoff=5767 q=2.4 gain=2.0dB']}]
CLEAN_EQ21 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=6.1dB', 'peak cutoff=38 q=1.8 gain=10.1dB', 'peak cutoff=152 q=2.6 gain=13.7dB', 'peak cutoff=184 q=5.5 gain=-29.4dB', 'peak cutoff=213 q=3.2 gain=21.6dB', 'peak cutoff=250 q=4.5 gain=-22.2dB', 'peak cutoff=292 q=2.2 gain=4.7dB', 'peak cutoff=342 q=2.2 gain=-11.0dB', 'peak cutoff=468 q=2.4 gain=-6.6dB', 'peak cutoff=641 q=2.4 gain=3.2dB', 'peak cutoff=749 q=2.4 gain=-11.0dB', 'peak cutoff=877 q=2.4 gain=4.0dB', 'peak cutoff=1026 q=2.4 gain=-6.3dB', 'peak cutoff=1200 q=2.2 gain=-0.1dB', 'peak cutoff=1404 q=1.9 gain=-5.5dB', 'peak cutoff=1643 q=2.2 gain=0.2dB', 'peak cutoff=3078 q=1.8 gain=-2.4dB']}]
FLUTE_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-9.8dB', 'peak cutoff=342 q=2.2 gain=-5.1dB', 'peak cutoff=468 q=2.0 gain=-6.7dB', 'peak cutoff=749 q=2.2 gain=-8.0dB', 'peak cutoff=1026 q=2.2 gain=-4.1dB', 'peak cutoff=1200 q=2.0 gain=-2.2dB', 'peak cutoff=1404 q=1.9 gain=-4.9dB', 'peak cutoff=1643 q=2.2 gain=-0.6dB', 'peak cutoff=4600 q=0.9 gain=-2.3dB']}]
STRINGS_EQ21 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=6.1dB', 'peak cutoff=38 q=1.8 gain=9.9dB', 'peak cutoff=184 q=4.5 gain=-8.8dB', 'peak cutoff=213 q=2.8 gain=9.2dB', 'peak cutoff=250 q=4.0 gain=-8.0dB', 'peak cutoff=342 q=2.2 gain=-5.7dB', 'peak cutoff=468 q=2.4 gain=-6.6dB', 'peak cutoff=749 q=2.4 gain=-8.2dB', 'peak cutoff=877 q=2.4 gain=4.0dB', 'peak cutoff=1026 q=2.2 gain=-4.9dB', 'peak cutoff=1200 q=2.2 gain=-0.3dB', 'peak cutoff=1404 q=1.9 gain=-6.4dB', 'peak cutoff=1643 q=2.2 gain=-0.7dB', 'peak cutoff=4600 q=0.9 gain=-2.3dB']}]
V20 = ('eq20', 'count9_spark20', 'major_prism20', 'quiet_vault20', 'pulse_spark20')
KICK_EQ20 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.25dB', 'peak cutoff=38 q=2.0 gain=13.20dB', 'peak cutoff=46 q=2.4 gain=-3.1dB', 'peak cutoff=64 q=1.8 gain=-3.8dB']}]
BASS_EQ20 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.95dB', 'peak cutoff=38 q=2.0 gain=19.35dB', 'peak cutoff=46 q=2.4 gain=-5.6dB', 'peak cutoff=64 q=1.8 gain=-5.9dB', 'peak cutoff=83 q=2.2 gain=6.4dB', 'peak cutoff=97 q=2.4 gain=-8.3dB', 'peak cutoff=114 q=3.0 gain=7.05dB', 'peak cutoff=133 q=2.6 gain=-8.8dB', 'peak cutoff=152 q=2.6 gain=24.9dB', 'peak cutoff=184 q=5.8 gain=-25.4dB', 'peak cutoff=213 q=3.2 gain=28.9dB', 'peak cutoff=250 q=4.8 gain=-14.2dB', 'peak cutoff=292 q=2.0 gain=6.4dB']}]
GTR_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=15.9dB', 'peak cutoff=184 q=5.8 gain=-21.4dB', 'peak cutoff=213 q=3.2 gain=23.4dB', 'peak cutoff=250 q=4.8 gain=-11.2dB', 'peak cutoff=292 q=2.0 gain=5.2dB', 'peak cutoff=400 q=2.6 gain=2.0dB', 'peak cutoff=468 q=2.4 gain=-4.3dB', 'peak cutoff=547 q=2.2 gain=1.6dB', 'peak cutoff=641 q=2.0 gain=14.2dB', 'peak cutoff=749 q=2.4 gain=-18.5dB', 'peak cutoff=877 q=2.2 gain=16.9dB', 'peak cutoff=1026 q=2.4 gain=-9.0dB', 'peak cutoff=1200 q=2.2 gain=-1.9dB', 'peak cutoff=1404 q=2.0 gain=5.2dB', 'peak cutoff=1643 q=2.2 gain=3.4dB', 'peak cutoff=1922 q=3.8 gain=-1.9dB', 'peak cutoff=2249 q=2.0 gain=-0.7dB', 'peak cutoff=2631 q=2.4 gain=1.3dB', 'peak cutoff=3078 q=1.5 gain=-5.1dB', 'peak cutoff=3601 q=2.4 gain=1.2dB', 'peak cutoff=4600 q=0.9 gain=3.2dB', 'peak cutoff=5767 q=2.4 gain=0.6dB']}]
CLEAN_EQ20 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=5.4dB', 'peak cutoff=38 q=1.8 gain=8.7dB', 'peak cutoff=152 q=2.6 gain=13.5dB', 'peak cutoff=184 q=5.5 gain=-29.1dB', 'peak cutoff=213 q=3.2 gain=21.3dB', 'peak cutoff=250 q=4.5 gain=-21.9dB', 'peak cutoff=292 q=2.2 gain=4.4dB', 'peak cutoff=342 q=2.2 gain=-9.7dB', 'peak cutoff=468 q=2.4 gain=-6.4dB', 'peak cutoff=641 q=2.4 gain=2.7dB', 'peak cutoff=749 q=2.4 gain=-10.2dB', 'peak cutoff=877 q=2.4 gain=3.3dB', 'peak cutoff=1026 q=2.4 gain=-5.2dB', 'peak cutoff=1200 q=2.2 gain=-0.8dB', 'peak cutoff=1404 q=1.9 gain=-5.1dB', 'peak cutoff=1643 q=2.2 gain=-0.1dB', 'peak cutoff=3078 q=1.8 gain=-1.8dB']}]
FLUTE_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-9.5dB', 'peak cutoff=342 q=2.2 gain=-4.6dB', 'peak cutoff=468 q=2.0 gain=-6.6dB', 'peak cutoff=749 q=2.2 gain=-7.4dB', 'peak cutoff=1026 q=2.2 gain=-3.3dB', 'peak cutoff=1200 q=2.0 gain=-3.0dB', 'peak cutoff=1404 q=1.9 gain=-4.5dB', 'peak cutoff=1643 q=2.2 gain=-0.8dB', 'peak cutoff=4600 q=0.9 gain=-1.8dB']}]
STRINGS_EQ20 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=5.4dB', 'peak cutoff=38 q=1.8 gain=8.5dB', 'peak cutoff=184 q=4.5 gain=-8.5dB', 'peak cutoff=213 q=2.8 gain=8.9dB', 'peak cutoff=250 q=4.0 gain=-7.7dB', 'peak cutoff=342 q=2.2 gain=-4.8dB', 'peak cutoff=468 q=2.4 gain=-6.4dB', 'peak cutoff=749 q=2.4 gain=-7.6dB', 'peak cutoff=877 q=2.4 gain=3.4dB', 'peak cutoff=1026 q=2.2 gain=-4.1dB', 'peak cutoff=1200 q=2.2 gain=-1.0dB', 'peak cutoff=1404 q=1.9 gain=-6.0dB', 'peak cutoff=1643 q=2.2 gain=-1.0dB', 'peak cutoff=4600 q=0.9 gain=-1.8dB']}]
V19 = ('eq19', 'count5_halo19', 'six_prism19', 'weave_arc19', 'breath_vault19')
BASS_EQ19 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.95dB', 'peak cutoff=38 q=2.0 gain=18.90dB', 'peak cutoff=46 q=2.4 gain=-4.8dB', 'peak cutoff=64 q=1.8 gain=-5.9dB', 'peak cutoff=83 q=2.2 gain=5.3dB', 'peak cutoff=97 q=2.4 gain=-5.8dB', 'peak cutoff=114 q=3.0 gain=3.35dB', 'peak cutoff=133 q=2.6 gain=-6.0dB', 'peak cutoff=152 q=2.6 gain=23.9dB', 'peak cutoff=184 q=5.8 gain=-25.4dB', 'peak cutoff=213 q=3.2 gain=28.5dB', 'peak cutoff=250 q=4.8 gain=-14.2dB', 'peak cutoff=292 q=2.0 gain=6.4dB']}]
GTR_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=15.2dB', 'peak cutoff=184 q=5.8 gain=-21.4dB', 'peak cutoff=213 q=3.2 gain=23.0dB', 'peak cutoff=250 q=4.8 gain=-11.2dB', 'peak cutoff=292 q=2.0 gain=5.2dB', 'peak cutoff=400 q=2.6 gain=1.6dB', 'peak cutoff=468 q=2.4 gain=-4.2dB', 'peak cutoff=547 q=2.2 gain=1.5dB', 'peak cutoff=641 q=2.0 gain=13.7dB', 'peak cutoff=749 q=2.4 gain=-17.5dB', 'peak cutoff=877 q=2.2 gain=15.1dB', 'peak cutoff=1026 q=2.4 gain=-7.2dB', 'peak cutoff=1200 q=2.2 gain=-3.0dB', 'peak cutoff=1404 q=2.0 gain=5.7dB', 'peak cutoff=1643 q=2.2 gain=2.8dB', 'peak cutoff=1922 q=3.8 gain=-0.9dB', 'peak cutoff=2249 q=2.0 gain=-0.7dB', 'peak cutoff=3078 q=1.5 gain=-4.0dB', 'peak cutoff=4600 q=0.9 gain=3.7dB']}]
CLEAN_EQ19 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.5dB', 'peak cutoff=38 q=1.8 gain=6.4dB', 'peak cutoff=152 q=2.6 gain=13.5dB', 'peak cutoff=184 q=5.5 gain=-29.1dB', 'peak cutoff=213 q=3.2 gain=21.3dB', 'peak cutoff=250 q=4.5 gain=-21.9dB', 'peak cutoff=292 q=2.2 gain=4.4dB', 'peak cutoff=342 q=2.2 gain=-9.1dB', 'peak cutoff=468 q=2.4 gain=-6.4dB', 'peak cutoff=641 q=2.4 gain=2.6dB', 'peak cutoff=749 q=2.4 gain=-9.9dB', 'peak cutoff=877 q=2.4 gain=2.1dB', 'peak cutoff=1026 q=2.4 gain=-4.3dB', 'peak cutoff=1200 q=2.2 gain=-1.3dB', 'peak cutoff=1404 q=1.9 gain=-4.4dB', 'peak cutoff=1643 q=2.2 gain=-0.4dB', 'peak cutoff=3078 q=1.8 gain=-1.4dB']}]
FLUTE_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-9.5dB', 'peak cutoff=342 q=2.2 gain=-4.1dB', 'peak cutoff=468 q=2.0 gain=-6.6dB', 'peak cutoff=749 q=2.2 gain=-7.1dB', 'peak cutoff=1026 q=2.2 gain=-3.1dB', 'peak cutoff=1200 q=2.0 gain=-3.5dB', 'peak cutoff=1404 q=1.9 gain=-4.0dB', 'peak cutoff=1643 q=2.2 gain=-1.0dB', 'peak cutoff=4600 q=0.9 gain=-1.8dB']}]
STRINGS_EQ19 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.5dB', 'peak cutoff=38 q=1.8 gain=6.2dB', 'peak cutoff=184 q=4.5 gain=-8.5dB', 'peak cutoff=213 q=2.8 gain=8.9dB', 'peak cutoff=250 q=4.0 gain=-7.7dB', 'peak cutoff=342 q=2.2 gain=-4.3dB', 'peak cutoff=468 q=2.4 gain=-6.4dB', 'peak cutoff=749 q=2.4 gain=-7.3dB', 'peak cutoff=877 q=2.4 gain=2.2dB', 'peak cutoff=1026 q=2.2 gain=-3.3dB', 'peak cutoff=1200 q=2.2 gain=-1.5dB', 'peak cutoff=1404 q=1.9 gain=-5.4dB', 'peak cutoff=1643 q=2.2 gain=-1.2dB', 'peak cutoff=4600 q=0.9 gain=-1.8dB']}]
V18 = ('eq18', 'major_choir18', 'breath_vault18', 'lift_crown18', 'third_shimmer18')
BASS_EQ18 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.80dB', 'peak cutoff=38 q=2.0 gain=17.85dB', 'peak cutoff=46 q=2.4 gain=-4.6dB', 'peak cutoff=64 q=1.8 gain=-6.5dB', 'peak cutoff=83 q=2.2 gain=4.8dB', 'peak cutoff=97 q=2.4 gain=-4.0dB', 'peak cutoff=114 q=3.0 gain=2.15dB', 'peak cutoff=133 q=2.6 gain=-4.7dB', 'peak cutoff=152 q=2.6 gain=23.0dB', 'peak cutoff=184 q=5.8 gain=-24.8dB', 'peak cutoff=213 q=3.2 gain=27.8dB', 'peak cutoff=250 q=4.8 gain=-14.0dB', 'peak cutoff=292 q=2.0 gain=6.4dB']}]
GTR_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=14.3dB', 'peak cutoff=184 q=5.8 gain=-21.0dB', 'peak cutoff=213 q=3.2 gain=22.3dB', 'peak cutoff=250 q=4.8 gain=-11.0dB', 'peak cutoff=292 q=2.0 gain=5.2dB', 'peak cutoff=400 q=2.6 gain=1.1dB', 'peak cutoff=468 q=2.4 gain=-4.2dB', 'peak cutoff=547 q=2.2 gain=1.4dB', 'peak cutoff=641 q=2.0 gain=13.2dB', 'peak cutoff=749 q=2.4 gain=-16.6dB', 'peak cutoff=877 q=2.2 gain=14.0dB', 'peak cutoff=1026 q=2.4 gain=-6.4dB', 'peak cutoff=1200 q=2.2 gain=-3.5dB', 'peak cutoff=1404 q=2.0 gain=5.8dB', 'peak cutoff=1643 q=2.2 gain=2.2dB', 'peak cutoff=2249 q=2.0 gain=-1.4dB', 'peak cutoff=3078 q=1.5 gain=-4.1dB', 'peak cutoff=4600 q=0.9 gain=3.4dB']}]
CLEAN_EQ18 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.5dB', 'peak cutoff=38 q=1.8 gain=6.4dB', 'peak cutoff=152 q=2.6 gain=13.1dB', 'peak cutoff=184 q=5.5 gain=-29.0dB', 'peak cutoff=213 q=3.2 gain=20.9dB', 'peak cutoff=250 q=4.5 gain=-21.8dB', 'peak cutoff=292 q=2.2 gain=4.4dB', 'peak cutoff=342 q=2.2 gain=-8.8dB', 'peak cutoff=468 q=2.4 gain=-6.4dB', 'peak cutoff=641 q=2.4 gain=2.4dB', 'peak cutoff=749 q=2.4 gain=-9.6dB', 'peak cutoff=877 q=2.4 gain=1.8dB', 'peak cutoff=1026 q=2.4 gain=-4.2dB', 'peak cutoff=1200 q=2.2 gain=-1.4dB', 'peak cutoff=1404 q=1.9 gain=-4.4dB', 'peak cutoff=1643 q=2.2 gain=-0.4dB', 'peak cutoff=3078 q=1.8 gain=-1.4dB']}]
FLUTE_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-9.4dB', 'peak cutoff=342 q=2.2 gain=-3.8dB', 'peak cutoff=468 q=2.0 gain=-6.6dB', 'peak cutoff=749 q=2.2 gain=-6.8dB', 'peak cutoff=1026 q=2.2 gain=-3.0dB', 'peak cutoff=1200 q=2.0 gain=-3.6dB', 'peak cutoff=1404 q=1.9 gain=-4.0dB', 'peak cutoff=1643 q=2.2 gain=-1.0dB', 'peak cutoff=4600 q=0.9 gain=-1.8dB']}]
STRINGS_EQ18 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.5dB', 'peak cutoff=38 q=1.8 gain=6.2dB', 'peak cutoff=184 q=4.5 gain=-8.4dB', 'peak cutoff=213 q=2.8 gain=8.6dB', 'peak cutoff=250 q=4.0 gain=-7.6dB', 'peak cutoff=342 q=2.2 gain=-4.0dB', 'peak cutoff=468 q=2.4 gain=-6.4dB', 'peak cutoff=749 q=2.4 gain=-7.0dB', 'peak cutoff=877 q=2.4 gain=2.0dB', 'peak cutoff=1026 q=2.2 gain=-3.2dB', 'peak cutoff=1200 q=2.2 gain=-1.6dB', 'peak cutoff=1404 q=1.9 gain=-5.4dB', 'peak cutoff=1643 q=2.2 gain=-1.2dB', 'peak cutoff=4600 q=0.9 gain=-1.8dB']}]
V17 = ('eq17', 'third_bloom17', 'held_still17', 'pulse_weave17', 'coda_halo17')   # this round's switches: all five off is v16 byte for byte
BASS_EQ17 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.80dB', 'peak cutoff=38 q=2.0 gain=17.35dB', 'peak cutoff=46 q=2.4 gain=-4.6dB', 'peak cutoff=64 q=1.8 gain=-6.5dB', 'peak cutoff=83 q=2.2 gain=4.8dB', 'peak cutoff=97 q=2.4 gain=-4.0dB', 'peak cutoff=114 q=3.0 gain=1.40dB', 'peak cutoff=133 q=2.6 gain=-3.6dB', 'peak cutoff=152 q=2.6 gain=22.5dB', 'peak cutoff=184 q=5.8 gain=-24.4dB', 'peak cutoff=213 q=3.2 gain=27.2dB', 'peak cutoff=250 q=4.8 gain=-13.8dB', 'peak cutoff=292 q=2.0 gain=6.4dB']}]
GTR_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=13.8dB', 'peak cutoff=184 q=5.8 gain=-20.8dB', 'peak cutoff=213 q=3.2 gain=21.8dB', 'peak cutoff=250 q=4.8 gain=-10.8dB', 'peak cutoff=292 q=2.0 gain=5.2dB', 'peak cutoff=400 q=2.6 gain=1.0dB', 'peak cutoff=468 q=2.4 gain=-4.2dB', 'peak cutoff=547 q=2.2 gain=1.4dB', 'peak cutoff=641 q=2.0 gain=13.2dB', 'peak cutoff=749 q=2.4 gain=-15.8dB', 'peak cutoff=877 q=2.2 gain=12.4dB', 'peak cutoff=1026 q=2.4 gain=-4.8dB', 'peak cutoff=1200 q=2.2 gain=-4.0dB', 'peak cutoff=1404 q=2.0 gain=5.8dB', 'peak cutoff=1643 q=2.2 gain=2.2dB', 'peak cutoff=2249 q=2.0 gain=-1.4dB', 'peak cutoff=3078 q=1.5 gain=-4.1dB', 'peak cutoff=4600 q=0.9 gain=3.4dB']}]
CLEAN_EQ17 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.5dB', 'peak cutoff=38 q=1.8 gain=6.4dB', 'peak cutoff=152 q=2.6 gain=12.8dB', 'peak cutoff=184 q=5.5 gain=-28.8dB', 'peak cutoff=213 q=3.2 gain=20.4dB', 'peak cutoff=250 q=4.5 gain=-21.6dB', 'peak cutoff=292 q=2.2 gain=4.4dB', 'peak cutoff=342 q=2.2 gain=-8.8dB', 'peak cutoff=468 q=2.4 gain=-6.4dB', 'peak cutoff=641 q=2.4 gain=2.4dB', 'peak cutoff=749 q=2.4 gain=-9.4dB', 'peak cutoff=1026 q=2.4 gain=-3.2dB', 'peak cutoff=1200 q=2.2 gain=-1.4dB', 'peak cutoff=1404 q=1.9 gain=-4.4dB', 'peak cutoff=1643 q=2.2 gain=-0.4dB', 'peak cutoff=3078 q=1.8 gain=-1.4dB']}]
FLUTE_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-9.4dB', 'peak cutoff=342 q=2.2 gain=-3.8dB', 'peak cutoff=468 q=2.0 gain=-6.6dB', 'peak cutoff=749 q=2.2 gain=-6.6dB', 'peak cutoff=1026 q=2.2 gain=-1.4dB', 'peak cutoff=1200 q=2.0 gain=-3.6dB', 'peak cutoff=1404 q=1.9 gain=-3.8dB', 'peak cutoff=1643 q=2.2 gain=-1.0dB', 'peak cutoff=4600 q=0.9 gain=-1.8dB']}]
STRINGS_EQ17 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.5dB', 'peak cutoff=38 q=1.8 gain=6.2dB', 'peak cutoff=184 q=4.5 gain=-8.4dB', 'peak cutoff=213 q=2.8 gain=8.2dB', 'peak cutoff=250 q=4.0 gain=-7.6dB', 'peak cutoff=342 q=2.2 gain=-4.0dB', 'peak cutoff=468 q=2.4 gain=-6.4dB', 'peak cutoff=749 q=2.4 gain=-6.8dB', 'peak cutoff=1026 q=2.2 gain=-1.4dB', 'peak cutoff=1200 q=2.2 gain=-1.6dB', 'peak cutoff=1404 q=1.9 gain=-5.2dB', 'peak cutoff=1643 q=2.2 gain=-1.2dB', 'peak cutoff=4600 q=0.9 gain=-1.8dB']}]
V16 = ('eq16', 'open_bloom', 'lift_spire', 'six_shadow', 'pulse_drive16')   # v16's switches
BASS_EQ16 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.80dB', 'peak cutoff=38 q=2.0 gain=17.28dB', 'peak cutoff=46 q=2.4 gain=-4.6dB', 'peak cutoff=64 q=1.8 gain=-6.5dB', 'peak cutoff=83 q=2.2 gain=4.0dB', 'peak cutoff=97 q=2.4 gain=-3.5dB', 'peak cutoff=152 q=2.6 gain=20.4dB', 'peak cutoff=184 q=5.8 gain=-23.4dB', 'peak cutoff=213 q=3.2 gain=26.4dB', 'peak cutoff=250 q=4.8 gain=-13.6dB', 'peak cutoff=292 q=2.0 gain=6.4dB']}]
KICK_EQ16 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.58dB', 'peak cutoff=38 q=2.0 gain=14.65dB', 'peak cutoff=46 q=2.4 gain=-3.0dB', 'peak cutoff=64 q=1.8 gain=-3.8dB']}]
GTR_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=12.0dB', 'peak cutoff=184 q=5.8 gain=-20.0dB', 'peak cutoff=213 q=3.2 gain=21.0dB', 'peak cutoff=250 q=4.8 gain=-10.6dB', 'peak cutoff=292 q=2.0 gain=5.2dB', 'peak cutoff=468 q=2.4 gain=-3.6dB', 'peak cutoff=547 q=2.2 gain=1.4dB', 'peak cutoff=641 q=2.0 gain=12.4dB', 'peak cutoff=749 q=2.4 gain=-13.8dB', 'peak cutoff=877 q=2.2 gain=10.2dB', 'peak cutoff=1026 q=2.4 gain=-3.6dB', 'peak cutoff=1200 q=2.2 gain=-4.4dB', 'peak cutoff=1404 q=2.0 gain=5.2dB', 'peak cutoff=1643 q=2.2 gain=1.2dB', 'peak cutoff=2249 q=2.0 gain=-1.4dB', 'peak cutoff=3078 q=1.5 gain=-4.1dB', 'peak cutoff=4600 q=0.9 gain=3.2dB']}]
CLEAN_EQ16 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.5dB', 'peak cutoff=38 q=1.8 gain=6.2dB', 'peak cutoff=152 q=2.6 gain=11.4dB', 'peak cutoff=184 q=5.5 gain=-28.2dB', 'peak cutoff=213 q=3.2 gain=19.5dB', 'peak cutoff=250 q=4.5 gain=-21.4dB', 'peak cutoff=292 q=2.2 gain=4.4dB', 'peak cutoff=342 q=2.2 gain=-7.8dB', 'peak cutoff=468 q=2.4 gain=-5.8dB', 'peak cutoff=641 q=2.4 gain=2.2dB', 'peak cutoff=749 q=2.4 gain=-8.0dB', 'peak cutoff=1026 q=2.4 gain=-2.2dB', 'peak cutoff=1200 q=2.2 gain=-1.4dB', 'peak cutoff=1404 q=1.9 gain=-3.9dB', 'peak cutoff=1643 q=2.2 gain=-0.6dB', 'peak cutoff=3078 q=1.8 gain=-1.4dB']}]
FLUTE_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-9.4dB', 'peak cutoff=342 q=2.2 gain=-2.8dB', 'peak cutoff=468 q=2.0 gain=-5.6dB', 'peak cutoff=749 q=2.2 gain=-5.6dB', 'peak cutoff=1026 q=2.2 gain=-1.2dB', 'peak cutoff=1200 q=2.0 gain=-3.6dB', 'peak cutoff=1404 q=1.9 gain=-3.6dB', 'peak cutoff=1643 q=2.2 gain=-1.2dB', 'peak cutoff=4600 q=0.9 gain=-1.8dB']}]
STRINGS_EQ16 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.5dB', 'peak cutoff=38 q=1.8 gain=6.0dB', 'peak cutoff=184 q=4.5 gain=-8.4dB', 'peak cutoff=213 q=2.8 gain=7.2dB', 'peak cutoff=250 q=4.0 gain=-7.6dB', 'peak cutoff=342 q=2.2 gain=-3.0dB', 'peak cutoff=468 q=2.4 gain=-5.4dB', 'peak cutoff=749 q=2.4 gain=-5.8dB', 'peak cutoff=1026 q=2.2 gain=-1.2dB', 'peak cutoff=1200 q=2.2 gain=-1.6dB', 'peak cutoff=1404 q=1.9 gain=-4.2dB', 'peak cutoff=1643 q=2.2 gain=-1.4dB', 'peak cutoff=4600 q=0.9 gain=-1.8dB']}]
V15 = ('eq15', 'held_breath', 'lift_glow', 'six_prism', 'end_surge')   # v15's switches
BASS_EQ15 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.85dB', 'peak cutoff=38 q=2.0 gain=17.48dB', 'peak cutoff=46 q=2.4 gain=-4.4dB', 'peak cutoff=64 q=1.8 gain=-6.6dB', 'peak cutoff=83 q=2.2 gain=2.2dB', 'peak cutoff=97 q=2.4 gain=-1.8dB', 'peak cutoff=152 q=2.6 gain=20.6dB', 'peak cutoff=184 q=5.8 gain=-21.4dB', 'peak cutoff=213 q=3.2 gain=25.0dB', 'peak cutoff=250 q=4.8 gain=-13.0dB', 'peak cutoff=292 q=2.0 gain=5.8dB']}]
KICK_EQ15 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.70dB', 'peak cutoff=38 q=2.0 gain=14.95dB', 'peak cutoff=46 q=2.4 gain=-3.0dB', 'peak cutoff=64 q=1.8 gain=-3.8dB']}]
GTR_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=12.2dB', 'peak cutoff=184 q=5.8 gain=-18.0dB', 'peak cutoff=213 q=3.2 gain=19.6dB', 'peak cutoff=250 q=4.8 gain=-10.2dB', 'peak cutoff=292 q=2.0 gain=4.8dB', 'peak cutoff=468 q=2.4 gain=-3.2dB', 'peak cutoff=547 q=2.2 gain=1.6dB', 'peak cutoff=641 q=2.0 gain=10.2dB', 'peak cutoff=749 q=2.4 gain=-11.6dB', 'peak cutoff=877 q=2.2 gain=7.8dB', 'peak cutoff=1026 q=2.4 gain=-2.8dB', 'peak cutoff=1200 q=2.2 gain=-4.4dB', 'peak cutoff=1404 q=2.0 gain=5.0dB', 'peak cutoff=1643 q=2.2 gain=1.2dB', 'peak cutoff=2249 q=2.0 gain=-1.4dB', 'peak cutoff=3078 q=1.5 gain=-3.9dB', 'peak cutoff=4600 q=0.9 gain=3.3dB']}]
CLEAN_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=10.4dB', 'peak cutoff=184 q=5.5 gain=-27.2dB', 'peak cutoff=213 q=3.2 gain=18.2dB', 'peak cutoff=250 q=4.5 gain=-21.4dB', 'peak cutoff=292 q=2.2 gain=4.4dB', 'peak cutoff=342 q=2.2 gain=-7.2dB', 'peak cutoff=468 q=2.4 gain=-5.2dB', 'peak cutoff=641 q=2.4 gain=2.0dB', 'peak cutoff=749 q=2.4 gain=-6.2dB', 'peak cutoff=1026 q=2.4 gain=-1.0dB', 'peak cutoff=1200 q=2.2 gain=-1.4dB', 'peak cutoff=1404 q=1.9 gain=-2.9dB', 'peak cutoff=1643 q=2.2 gain=-0.6dB', 'peak cutoff=3078 q=1.8 gain=-1.2dB']}]
FLUTE_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-9.4dB', 'peak cutoff=342 q=2.2 gain=-2.8dB', 'peak cutoff=468 q=2.0 gain=-5.6dB', 'peak cutoff=749 q=2.2 gain=-5.4dB', 'peak cutoff=1200 q=2.0 gain=-3.6dB', 'peak cutoff=1404 q=1.9 gain=-3.2dB', 'peak cutoff=1643 q=2.2 gain=-1.2dB', 'peak cutoff=4600 q=0.9 gain=-1.8dB']}]
STRINGS_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=184 q=4.5 gain=-8.4dB', 'peak cutoff=213 q=2.8 gain=7.0dB', 'peak cutoff=250 q=4.0 gain=-7.6dB', 'peak cutoff=342 q=2.2 gain=-3.0dB', 'peak cutoff=468 q=2.4 gain=-5.2dB', 'peak cutoff=749 q=2.4 gain=-5.4dB', 'peak cutoff=1200 q=2.2 gain=-1.6dB', 'peak cutoff=1404 q=1.9 gain=-3.8dB', 'peak cutoff=1643 q=2.2 gain=-1.4dB', 'peak cutoff=4600 q=0.9 gain=-1.8dB']}]
V14 = ('eq14', 'turn_swell', 'lift_soar', 'held_hush', 'pulse_weave')   # v14's switches
BASS_EQ14 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.6dB', 'peak cutoff=38 q=2.0 gain=16.1dB', 'peak cutoff=46 q=2.4 gain=-4.4dB', 'peak cutoff=64 q=1.8 gain=-6.6dB', 'peak cutoff=83 q=2.2 gain=2.2dB', 'peak cutoff=97 q=2.4 gain=-1.6dB', 'peak cutoff=152 q=2.6 gain=19.8dB', 'peak cutoff=184 q=5.8 gain=-21.4dB', 'peak cutoff=213 q=3.2 gain=24.8dB', 'peak cutoff=250 q=4.8 gain=-13.0dB', 'peak cutoff=292 q=2.0 gain=5.8dB']}]
KICK_EQ14 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.6dB', 'peak cutoff=38 q=2.0 gain=14.5dB', 'peak cutoff=46 q=2.4 gain=-3.0dB', 'peak cutoff=64 q=1.8 gain=-3.8dB']}]
GTR_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=11.6dB', 'peak cutoff=184 q=5.8 gain=-18.0dB', 'peak cutoff=213 q=3.2 gain=19.4dB', 'peak cutoff=250 q=4.8 gain=-10.2dB', 'peak cutoff=292 q=2.0 gain=4.8dB', 'peak cutoff=468 q=2.4 gain=-3.2dB', 'peak cutoff=547 q=2.2 gain=1.0dB', 'peak cutoff=641 q=2.0 gain=8.0dB', 'peak cutoff=749 q=2.4 gain=-6.8dB', 'peak cutoff=877 q=2.2 gain=2.0dB', 'peak cutoff=1200 q=2.2 gain=-4.0dB', 'peak cutoff=1404 q=2.2 gain=2.8dB', 'peak cutoff=2249 q=2.0 gain=-1.2dB', 'peak cutoff=3078 q=1.5 gain=-3.2dB']}]
CLEAN_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=10.4dB', 'peak cutoff=184 q=5.5 gain=-27.2dB', 'peak cutoff=213 q=3.2 gain=18.2dB', 'peak cutoff=250 q=4.5 gain=-21.4dB', 'peak cutoff=292 q=2.2 gain=4.4dB', 'peak cutoff=342 q=2.2 gain=-7.2dB', 'peak cutoff=468 q=2.4 gain=-5.2dB', 'peak cutoff=641 q=2.4 gain=2.0dB', 'peak cutoff=749 q=2.4 gain=-5.6dB', 'peak cutoff=1200 q=2.2 gain=-1.4dB', 'peak cutoff=1404 q=2.0 gain=-1.4dB']}]
FLUTE_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-9.4dB', 'peak cutoff=342 q=2.2 gain=-2.6dB', 'peak cutoff=468 q=2.0 gain=-5.4dB', 'peak cutoff=749 q=2.2 gain=-4.4dB', 'peak cutoff=1200 q=2.0 gain=-3.6dB', 'peak cutoff=1404 q=2.0 gain=-1.4dB']}]
STRINGS_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=184 q=4.5 gain=-8.4dB', 'peak cutoff=213 q=2.8 gain=7.0dB', 'peak cutoff=250 q=4.0 gain=-7.6dB', 'peak cutoff=342 q=2.2 gain=-2.8dB', 'peak cutoff=468 q=2.4 gain=-5.0dB', 'peak cutoff=749 q=2.4 gain=-4.2dB', 'peak cutoff=1200 q=2.2 gain=-1.4dB', 'peak cutoff=1404 q=2.0 gain=-1.4dB']}]
V13 = ('eq13', 'lift_choir', 'v1_breath', 'six_halo', 'rhythm_arc')   # v13's switches
BASS_EQ13 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.8dB', 'peak cutoff=38 q=2.0 gain=17.0dB', 'peak cutoff=46 q=2.4 gain=-4.4dB', 'peak cutoff=64 q=1.8 gain=-6.6dB', 'peak cutoff=83 q=2.2 gain=1.2dB', 'peak cutoff=97 q=2.4 gain=-1.2dB', 'peak cutoff=152 q=2.6 gain=19.8dB', 'peak cutoff=184 q=5.8 gain=-21.2dB', 'peak cutoff=213 q=3.2 gain=24.6dB', 'peak cutoff=250 q=4.8 gain=-12.0dB', 'peak cutoff=292 q=2.0 gain=5.8dB']}]
KICK_EQ13 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.8dB', 'peak cutoff=38 q=2.0 gain=15.4dB', 'peak cutoff=46 q=2.4 gain=-3.0dB', 'peak cutoff=64 q=1.8 gain=-3.8dB']}]
GTR_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=11.6dB', 'peak cutoff=184 q=5.8 gain=-18.0dB', 'peak cutoff=213 q=3.2 gain=19.4dB', 'peak cutoff=250 q=4.8 gain=-9.8dB', 'peak cutoff=292 q=2.0 gain=4.8dB', 'peak cutoff=468 q=2.4 gain=-2.4dB', 'peak cutoff=547 q=2.2 gain=1.0dB', 'peak cutoff=641 q=2.0 gain=7.1dB', 'peak cutoff=749 q=2.4 gain=-5.2dB', 'peak cutoff=877 q=2.2 gain=1.0dB', 'peak cutoff=1200 q=2.2 gain=-4.0dB', 'peak cutoff=1404 q=2.2 gain=1.8dB', 'peak cutoff=2249 q=2.0 gain=-1.2dB', 'peak cutoff=3078 q=1.5 gain=-3.2dB']}]
CLEAN_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=10.4dB', 'peak cutoff=184 q=5.5 gain=-27.2dB', 'peak cutoff=213 q=3.2 gain=18.2dB', 'peak cutoff=250 q=4.5 gain=-21.0dB', 'peak cutoff=292 q=2.2 gain=4.4dB', 'peak cutoff=342 q=2.2 gain=-6.4dB', 'peak cutoff=468 q=2.4 gain=-4.4dB', 'peak cutoff=641 q=2.4 gain=1.8dB', 'peak cutoff=749 q=2.4 gain=-4.2dB', 'peak cutoff=1200 q=2.2 gain=-1.4dB', 'peak cutoff=1404 q=2.0 gain=-1.4dB']}]
FLUTE_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-9.2dB', 'peak cutoff=342 q=2.2 gain=-2.4dB', 'peak cutoff=468 q=2.0 gain=-4.8dB', 'peak cutoff=749 q=2.2 gain=-3.8dB', 'peak cutoff=1200 q=2.0 gain=-3.6dB', 'peak cutoff=1404 q=2.0 gain=-1.4dB']}]
STRINGS_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=184 q=4.5 gain=-8.2dB', 'peak cutoff=213 q=2.8 gain=6.8dB', 'peak cutoff=250 q=4.0 gain=-7.2dB', 'peak cutoff=342 q=2.2 gain=-2.6dB', 'peak cutoff=468 q=2.4 gain=-4.0dB', 'peak cutoff=749 q=2.4 gain=-3.4dB', 'peak cutoff=1200 q=2.2 gain=-1.4dB', 'peak cutoff=1404 q=2.0 gain=-1.4dB']}]
V12 = ('eq12', 'held_drone', 'lift_drive', 'six_var', 'v1_arc')   # v12's switches
BASS_EQ12 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.8dB', 'peak cutoff=38 q=2.0 gain=15.8dB', 'peak cutoff=46 q=2.4 gain=-4.0dB', 'peak cutoff=64 q=1.8 gain=-6.6dB', 'peak cutoff=152 q=2.6 gain=18.4dB', 'peak cutoff=184 q=5.8 gain=-18.6dB', 'peak cutoff=213 q=3.2 gain=22.4dB', 'peak cutoff=250 q=4.8 gain=-9.6dB', 'peak cutoff=292 q=2.0 gain=4.0dB']}]
KICK_EQ12 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.8dB', 'peak cutoff=38 q=2.0 gain=14.6dB', 'peak cutoff=46 q=2.4 gain=-2.8dB', 'peak cutoff=64 q=1.8 gain=-3.8dB']}]
GTR_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=10.4dB', 'peak cutoff=184 q=5.8 gain=-15.6dB', 'peak cutoff=213 q=3.2 gain=17.6dB', 'peak cutoff=250 q=4.8 gain=-7.8dB', 'peak cutoff=292 q=2.0 gain=3.4dB', 'peak cutoff=641 q=2.0 gain=2.2dB', 'peak cutoff=749 q=2.2 gain=-1.6dB', 'peak cutoff=1200 q=2.2 gain=-2.0dB', 'peak cutoff=3078 q=1.5 gain=-2.2dB']}]
CLEAN_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=9.0dB', 'peak cutoff=184 q=5.5 gain=-25.2dB', 'peak cutoff=213 q=3.2 gain=16.2dB', 'peak cutoff=250 q=4.5 gain=-19.0dB', 'peak cutoff=292 q=2.2 gain=3.2dB', 'peak cutoff=342 q=2.0 gain=-4.8dB', 'peak cutoff=1404 q=2.0 gain=-1.6dB']}]
FLUTE_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-8.5dB', 'peak cutoff=468 q=1.6 gain=-2.8dB', 'peak cutoff=1200 q=2.0 gain=-2.0dB', 'peak cutoff=1404 q=2.0 gain=-0.8dB']}]
STRINGS_GAIN = '-7.0dB'
STRINGS_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=184 q=4.5 gain=-6.5dB', 'peak cutoff=213 q=2.8 gain=5.8dB', 'peak cutoff=250 q=4.0 gain=-5.5dB', 'peak cutoff=1404 q=2.0 gain=-1.8dB']}]
V11 = ('sub1', 'turn_drop', 'lift_climb', 'turn_voice', 'riff_var')   # v11's switches
BASS_EQ11 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.8dB', 'peak cutoff=38 q=1.7 gain=12.4dB', 'peak cutoff=64 q=1.8 gain=-6.0dB', 'peak cutoff=152 q=2.6 gain=17.4dB', 'peak cutoff=184 q=5.5 gain=-15.0dB', 'peak cutoff=213 q=2.6 gain=17.8dB', 'peak cutoff=250 q=4.8 gain=-8.5dB', 'peak cutoff=292 q=2.0 gain=4.2dB']}]
KICK_EQ11 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.9dB', 'peak cutoff=38 q=1.5 gain=11.4dB', 'peak cutoff=64 q=1.8 gain=-3.6dB']}]
GTR_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=9.4dB', 'peak cutoff=184 q=5.5 gain=-12.0dB', 'peak cutoff=213 q=2.6 gain=12.8dB', 'peak cutoff=250 q=4.8 gain=-6.5dB', 'peak cutoff=292 q=2.0 gain=3.6dB', 'peak cutoff=1200 q=2.2 gain=-1.8dB', 'peak cutoff=3078 q=1.5 gain=-2.2dB']}]
CLEAN_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=152 q=2.6 gain=8.6dB', 'peak cutoff=184 q=5.2 gain=-22.0dB', 'peak cutoff=213 q=2.6 gain=10.8dB', 'peak cutoff=250 q=4.5 gain=-18.0dB', 'peak cutoff=292 q=2.2 gain=3.2dB', 'peak cutoff=342 q=2.0 gain=-4.8dB']}]
FLUTE_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-8.5dB', 'peak cutoff=468 q=1.6 gain=-2.5dB', 'peak cutoff=1200 q=2.0 gain=-2.0dB']}]
UP_FIFTH = {'B1': ('B2', 'F#3', 'B3'), 'E2': ('E3', 'B3', 'E4'), 'F#2': ('F#3', 'C#4', 'F#4')}
V10 = ('sub2', 'verse_rest', 'verse_air', 'held_color', 'six_build')   # v10's switches
BASS_EQ10 = [{'type': 'eq', 'bands': ['lowshelf cutoff=42 gain=3.2dB', 'peak cutoff=38 q=1.2 gain=8.2dB', 'peak cutoff=71 q=1.5 gain=-3.8dB', 'peak cutoff=148 q=2.2 gain=14.6dB', 'peak cutoff=184 q=4.2 gain=-8.8dB', 'peak cutoff=216 q=2.4 gain=13.6dB', 'peak cutoff=255 q=3.0 gain=-2.5dB']}]
KICK_EQ10 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3dB', 'peak cutoff=38 q=1.2 gain=7.6dB']}]
GTR_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=148 q=2.2 gain=7.4dB', 'peak cutoff=184 q=4.2 gain=-6.8dB', 'peak cutoff=216 q=2.2 gain=9.2dB', 'peak cutoff=255 q=3.0 gain=-1.8dB', 'peak cutoff=3078 q=1.5 gain=-1.4dB']}]
CLEAN_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=148 q=2.2 gain=7.2dB', 'peak cutoff=182 q=4.0 gain=-12.8dB', 'peak cutoff=214 q=2.5 gain=7.8dB', 'peak cutoff=252 q=3.0 gain=-9.5dB', 'peak cutoff=342 q=1.8 gain=-3.5dB']}]
FLUTE_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-5.5dB', 'peak cutoff=468 q=1.6 gain=-2.5dB']}]
QUIET10, CLEAN_V1_DB = 8.5, 3.5
V9 = ('sub3', 'quiet_deep', 'both_fill', 'third_peak', 'cut_lift')   # v9's switches
BASS_EQ9 = [{'type': 'eq', 'bands': ['lowshelf cutoff=42 gain=2.6dB', 'peak cutoff=38 q=1.2 gain=5.2dB', 'peak cutoff=71 q=1.5 gain=-2.2dB', 'peak cutoff=148 q=1.6 gain=10dB', 'peak cutoff=185 q=4.0 gain=-3.2dB', 'peak cutoff=218 q=1.6 gain=7dB']}]
KICK_EQ9 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=2.5dB', 'peak cutoff=38 q=1.2 gain=4.8dB']}]
GTR_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=148 q=1.6 gain=4.4dB', 'peak cutoff=185 q=4.0 gain=-1.8dB', 'peak cutoff=218 q=1.6 gain=4.2dB']}]
CLEAN_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=185 q=3.0 gain=-3.2dB', 'peak cutoff=250 q=2.0 gain=-2.8dB']}]
QUIET9, CLEAN_QUIET_DB = 7.5, 2.5
V8 = ('lift_arc', 'end_bare', 'air_mid', 'held_air', 'third_fl')   # v8's switches
BASS_EQ8 = [{'type': 'eq', 'bands': ['lowshelf cutoff=42 gain=2.2dB', 'peak cutoff=38 q=1.2 gain=2.5dB', 'peak cutoff=156 q=0.85 gain=5.8dB', 'peak cutoff=215 q=1.0 gain=2.8dB']}]
KICK_EQ8 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=2.2dB', 'peak cutoff=38 q=1.2 gain=2.5dB']}]
GTR_EQ8 = [{'type': 'eq', 'bands': ['peak cutoff=156 q=1.0 gain=2.2dB', 'peak cutoff=215 q=1.0 gain=2dB']}]
V7 = ('cross', 'held2', 'warmth', 'turn5', 'coda_fade')   # v7's switches
BASS_EQ7 = [{'type': 'eq', 'bands': ['peak cutoff=175 q=0.75 gain=4.5dB']}]
CLEAN_THIRD_UP, CODA_GTR_FADE, CODA_BASS_FADE = 2.5, 12.0, 9.0
V6 = ('four', 'body', 'counter', 'anchor', 'room')   # v6's switches
BASS_EQ = [{'type': 'eq', 'bands': ['peak cutoff=175 q=0.8 gain=3dB']}]
TUNE6 = (((0, 8, 'B4'), (8, 4, 'A4')), ((0, 8, 'F#4'), (8, 4, 'E4')), ((0, 12, 'F#4'),), ((0, 8, 'A4'), (8, 4, 'F#4')), ((0, 8, 'E4'), (8, 4, 'C#4')), ((0, 12, 'B3'),))   # 6-bar suspended counter-melody (B C# E F# A only) matching the 6:8:9 cycle
V5 = ('tight', 'count5', 'full5', 'second', 'soar')   # v5's switches
V4 = ('count', 'sweet')                        # v4's switches
V3 = ('major', 'tune', 'bus', 'tight')         # this round's switches (tight ships off): the other three off is v2 byte for byte
TURN5 = 60                                     # sixteenths in which five bars, four strokes of fifteen and six strokes of ten come together
KIT = ('kick', 'snare', 'metal', 'toms')
STRINGS = ('left', 'right', 'clean', 'lead')   # the plucked ones: the pin's string sounds over its written pitch unless told (tune_sounding)
RATIO = {'B': 1, 'C#': 9 / 8, 'D#': 5 / 4, 'E': 4 / 3, 'F#': 3 / 2}   # B major as ratios of B


def pure(n):
    """A note of B major as a ratio of the B under it, in Hz ('D#4' is 5/4 of B3): the chord B D sharp F sharp as 4 to 5 to 6."""
    pc, octave = n[:-1], int(n[-1])
    b = A4 * 2 ** ((12 * (octave + (1 if pc == 'B' else 0)) + 11 - 69) / 12)
    return f'{b * RATIO[pc]:.4f}hz'
TURN = 72                                      # sixteenths in which six bars, eight strokes of nine and nine strokes of eight come together
QUIET, DOWN = 5, ('bass', 'kick', 'snare', 'metal')   # dB the verses stand down, and the tracks that do it
CYMBALS = '1dB'                                # the cymbals' track with `top` on (v1: -1 dB)


def form():
    f = list(FORM)
    if ON['chord']:
        f.insert(9, ('six, eight, nine', 24, 'chord'))
        if ON['count']:
            f.insert(9, ('six, eight, nine, counted', 6, 'count'))
    if ON['major']:
        f.insert(len(f) - 1, ('four, five, six', 20, 'major'))
        if ON['count5']:
            f.insert(len(f) - 2, ('four, five, six, counted', 5, 'count5'))
    return f
ROOTS = ('B1', 'B1', 'E2', 'F#2')              # the riff's four bars: the three notes of the chord, as roots
LOW = {'B1': 'B0', 'E2': 'E1', 'F#2': 'F#1'}     # the bass under the heavy sections: a five-string's low B (30.9 Hz)
FIFTH = {'B1': ('B1', 'F#2', 'B2'), 'E2': ('E2', 'B2', 'E3'), 'F#2': ('F#2', 'C#3', 'F#3')}   # root, fifth, octave: no third
SUS = ('B1', 'F#2', 'B2', 'E3')                # the chord itself: the fourth on top
ARP4 = ('B2', 'E3', 'F#3', 'B3')               # the clean guitar's cell of four (three of them fill a bar)
ARP3 = ('B2', 'E3', 'F#3')                     # and its cell of three (four of them fill a bar)
TUNE = (((0, 12, 'E4'),), ((0, 4, 'F#4'), (4, 4, 'E4'), (8, 4, 'C#4')), ((0, 8, 'C#4'), (8, 4, 'B3')), ((0, 12, 'B3'),))   # the tune, four bars: (sixteenth, sixteenths long, note); withheld: the fourth where the third should be
HOOK = (((0, 12, 'D#4'),), ((0, 4, 'F#4'), (4, 4, 'E4'), (8, 4, 'D#4')), ((0, 8, 'C#4'), (8, 4, 'B3')), ((0, 12, 'B3'),))  # the same tune with its E come down to D sharp
HOOK5 = HOOK + (((0, 12, 'F#4'),),)            # the tune with its third over five bars: its last bar goes up to the fifth
THIRD = ('B2', 'D#3', 'F#3')                   # the chord with its third, where the third is let in
CHORDS = ('B1', 'F#2', 'E2', 'B1')             # the third's four bars
RUN = {'B1': ('B2', 'D#3', 'F#3', 'B3'), 'F#2': ('F#3', 'C#4', 'F#4', 'C#4'), 'E2': ('E3', 'B3', 'E4', 'B3')}   # the clean guitar's four to a beat there: on B the chord has its third
GAIN = {'left': '-1dB', 'right': '-1dB', 'bass': '0dB', 'kick': '1dB', 'snare': '2dB', 'metal': '-1dB', 'toms': '0dB', 'clean': '-7dB', 'flute': '-9dB', 'lead': '-5dB'}


def build():
    T = {k: [] for k in list(GAIN) + (['strings'] if ON['held_drone'] or ON['lift_choir'] or ON['six_halo'] else [])}
    def note(tr, bar, six, length, pitch, vel=0.9, **more):
        T[tr].append({'at': bar * 3 + six / 4, 'len': round(length / 4, 3), 'pitch': pitch, 'vel': vel, **more})
    bar = 0
    for name, bars, kind in form():
        for b in range(bars):
            at, root = bar + b, ROOTS[b % 4]
            last = b == bars - 1
            if b == 0 and kind not in ('open', 'held'):
                note('metal', at, 0, 8, 'c', 0.85)
                if (ON['cut_lift'] and kind in ('turned', 'lift')) or (ON['verse_rest'] and kind == 'turned'):
                    note('metal', at, 0, 6, 'x', 0.82)
            # ---- the guitars and the bass
            fours, threes = (0, 3, 6, 9), (0, 4, 8)
            if kind in ('riff', 'turned', 'both'):
                for side in ('left', 'right'):
                    places = fours if kind == 'riff' or (kind == 'both' and side == 'left') else threes
                    if ON['turn_swell'] and kind == 'turned' and b < 8:     # bars 1-8 of the riff turned: heavy rhythm guitars rest while bass + 4-against-3 kit + fierce suspended lead counter-riff & clean arpeggios transform sec 3 (ZERO strings/flute/ride!)
                        pass
                    else:
                        for six in places:
                            if six == 0:
                                oct_r = (side == 'right') and ((ON['riff_var'] and kind == 'riff' and (b // 4) % 2 == 1) or (ON['six_var'] and kind == 'turned' and b >= 8 and b % 2 == 0) or (ON['six_var'] and kind == 'both' and b >= 12 and b % 4 == 0) or (ON['rhythm_arc'] and b % 4 == 1))
                                ch_use = UP_FIFTH[root] if oct_r else FIFTH[root]
                                note(side, at, 0, 2.6, ','.join(ch_use), 0.95)
                            else:
                                pm_r = (0.12 if side == 'left' else 0.68) if (ON['rhythm_arc'] and b % 4 == 1) else ((0.68 if side == 'left' else 0.12) if (ON['rhythm_arc'] and b % 4 == 2) else 0.35)
                                note(side, at, six, 2.2, ','.join(FIFTH[root][:2]), 0.9, expr={'pm': pm_r})
                for six in (fours if kind != 'turned' else threes):
                    note('bass', at, six, 2 if six else 2.6, LOW[root] if six == 0 else root, 0.92 if six == 0 else 0.82)
                if ON['rhythm_arc'] and kind in ('turned', 'both') and b % 4 == 2:
                    for six_rc, p_rc in ((3, 'E4,B4'), (9, 'F#4,B4')):
                        note('clean', at, six_rc, 2.2, p_rc, 0.58)
                if ON['turn_prism23'] and kind == 'both' and b % 2 == 1:
                    for six_tp in (1.5, 4.5, 7.5, 10.5):
                        note('metal', at, six_tp, 0.4, 'h', 0.48)
                    note('snare', at, 4.5 if b % 4 == 1 else 10.5, 0.6, 'ss', 0.56)
                if ON['turn_swell'] and kind == 'turned':           # soaring high suspended FLUTE counter-riff over bars 1-8 guitar-free bass+4-against-3 kit -> bars 9-16 full guitars (0 D/D#, ZERO lead/clean/strings/ride -> breaks sec 3 vs sec 1 without matching sec 5, 6 or 10!)
                    ts_f1 = ('F#5', 'A5', 'E5', 'C#5') if b < 8 else ('B5', 'A5', 'E5', 'F#5')
                    ts_f2 = ('E5', 'F#5', 'B4', 'A4') if b < 8 else ('F#5', 'E5', 'C#5', 'B4')
                    note('flute', at, 0, 5.4, ts_f1[b % 4], 0.86)
                    note('flute', at, 6, 5.2, ts_f2[b % 4], 0.76)
                    if b < 8 and b % 2 == 1:
                        note('toms', at, 3, 1, 't1', 0.62)
                        note('toms', at, 9, 1, 't2', 0.66)
                    if ON['turn_prism23'] and b < 8 and b % 2 == 0:
                        note('clean', at, 0, 10.0, 'A5,C#6' if b % 4 == 0 else 'C#6,E6', 0.58)
                if ON['turn_voice'] and kind == 'turned':
                    for six in (0, 4, 8):
                        note('clean', at, six, 3.6, ('B3', 'E4', 'F#4')[six // 4], 0.72 if six == 0 else 0.58)
                    if b >= 8 and b % 2 == 0:
                        note('flute', at, 0, 22, 'E4' if (b // 2) % 2 == 0 else 'F#4', 0.70)
            if kind == 'count':                                 # the three numbers on the kit alone, one turn: 6 chinas, 8 kicks, 9 snares
                for six in range(BAR):
                    g = b * BAR + six
                    if g % BAR == 0:
                        if b:
                            note('metal', at, six, 6, 'x', ((0.90 if ON['timbre_air23'] else 0.84) if ON['count9_air22'] else 0.72) if ON['count9_spark20'] else 0.65)
                        if ON['anchor']:
                            note('bass', at, six, 5, 'B0', 0.62)
                    if g % 9 == 0:
                        note('kick', at, six, 1, 'k', ((0.34 if ON['count9_prism21'] else 0.28) if ON['count9_spark20'] else 0.95))
                        if ON['count9_air22'] and g % 18 == 0:
                            note('bass', at, six, 5.0, 'E2' if (g // 18) % 2 == 0 else 'F#2', 0.68)
                        if ON['six_shadow'] and not ON['count9_spark20']:
                            note('toms', at, six, 1, 't2', 0.46)
                    if g % 8 == 0:
                        note('snare', at, six, 1, 's', (0.82 if ON['count9_air22'] else 0.72) if ON['count9_spark20'] else 0.9)
                        if ON['six_shadow']:
                            note('toms', at, six, 1, 't1', 0.44)
                        if ON['count9_spark20']:
                            note('metal', at, six, 1.2, 'oh', ((0.90 if ON['timbre_air23'] else 0.84) if ON['count9_air22'] else 0.72) if ON['count9_prism21'] else 0.66)
                            if not (ON['timbre_air23'] and (g // 8) % 2 == 1):
                                note('clean', at, six, 2.4, ('A5,C#6' if (g // 8) % 2 == 0 else 'C#6,F#6') if ON['count9_air22'] else ('A4,C#5' if (g // 8) % 2 == 0 else 'C#5,A5'), 0.68 if ON['count9_air22'] else 0.64)
                            if ON['count9_prism21'] and g % 16 == 0:
                                note('lead', at, six, 0.8 if ON['count9_air22'] else 1.2, 'C#5' if (g // 16) % 2 == 0 else 'A5', 0.62 if ON['count9_air22'] else 0.56)
                if ON['coda_halo17'] and b == 3:
                    note('clean', at, 0, 9.5, 'C#5,F#5' if ON['count9_spark20'] else 'B2,F#3', 0.66 if ON['count9_spark20'] else 0.58)
                if ON['count9_spark20'] and b in (1, 5):
                    note('clean', at, 0, 9.0, (('A5,E6,B6' if b == 1 else 'C#6,F#6,B6') if ON['timbre_air23'] else ('A5,E6' if b == 1 else 'C#6,F#6')) if ON['count9_air22'] else ('A4,E5' if b == 1 else 'C#5,A5'), (0.78 if ON['timbre_air23'] else 0.68) if ON['count9_air22'] else 0.64)
                if ON['count9_air22'] and b in (1, 4):
                    note('flute', at, 0, 14.0, 'A5,C#6' if b == 1 else 'C#6,F#6', 0.82 if ON['timbre_air23'] else 0.72)
            if kind == 'count5':                                # 4 to 5 to 6 on the kit alone, one turn of five bars: 4 kicks (15), 5 chinas (12), 6 snares (10)
                for six in range(BAR):
                    g = b * BAR + six
                    if g % BAR == 0 and b:
                        note('metal', at, six, 6, 'x', 1.00 if ON['timbre_air23'] else 0.65)
                    if g % 15 == 0:
                        note('kick', at, six, 1, 'k', 1.00 if ON['timbre_air23'] else 0.95)
                        if ON['anchor']:
                            note('bass', at, six, 6, 'B1' if g % TURN5 else 'B0', 0.62)
                    if g % 10 == 0:
                        note('snare', at, six, 1, 's', 1.00 if ON['timbre_air23'] else 0.9)
                        if ON['timbre_air23']:
                            note('metal', at, six, 1.4, 'oh', 0.98)
                    if ON['count5_halo19'] and g % 15 == 0:
                        note('toms', at, six, 1, 'ft', 0.84 if ON['timbre_air23'] else 0.70)
                    if ON['count5_halo19'] and g % 10 == 0:
                        note('toms', at, six, 1, 't3', 0.78 if ON['timbre_air23'] else 0.62)


            if kind == 'chord':                                 # SIX, EIGHT, NINE: the chord's own numbers as three pulses; together every six bars
                ch_drop = ON['six_var'] and b >= bars - 2       # final 2 bars of six, eight, nine strip guitars/bass to bare clean+flute+kit launch into the third again (lifts 2797* cleanly >= 0.21!)
                for six in range(BAR):
                    g = b * BAR + six
                    if g % BAR == 0:                            # six: B, the bar
                        if not ch_drop:
                            note('bass', at, six, 4, 'B0', 0.92)
                        if not (ON['six_prism'] and ch_drop):
                            note('metal', at, six, 6, 'c' if g % TURN == 0 else 'x', 0.8 if g % TURN == 0 else 0.65)
                        if ON['six_build'] and b >= bars // 2:
                            note('clean', at, six, 5, 'B3', 0.68)
                    if g % 9 == 0:                              # eight: E, every nine sixteenths, across the bar line
                        if not ch_drop:
                            note('left', at, six, 7, ','.join(FIFTH['E2']), 0.95)
                            if g % BAR:
                                note('bass', at, six, 4, 'E1', 0.88)
                        if not (ch_drop and ((ON['six_prism'] and not last) or (last and six >= 6))):
                            note('kick', at, six, 1, 'k', 0.95)
                        if ON['six_build'] and b >= bars // 2:
                            note('clean', at, six, 4.5, 'E4', 0.66)
                    if g % 8 == 0 and (ON['four'] or g >= TURN):   # nine: F sharp, every two beats (from bar 1 when four + count already stated it)
                        if not ch_drop:
                            note('right', at, six, 6, ','.join(FIFTH['F#2']), 0.95)
                        if not (ch_drop and ((ON['six_prism'] and not last) or (last and six >= 6))):
                            note('snare', at, six, 1, 's', 0.95)
                        if ON['six_build'] and b >= bars // 2 and not ON['lift_drive22']:
                            note('clean', at, six, 4, 'F#4', 0.64)
                if b >= bars // 2:                              # from the third turn the tune (or six-bar counter-melody), still withheld
                    if ON['counter']:
                        for six, length, pitch in TUNE6[b % 6]:
                            if not ch_drop:
                                note('lead', at, six, length - 0.3, pitch, 0.9)
                        if b >= bars - 6:                       # flute echoes TUNE softly under the final six-bar turn
                            for six, length, pitch in TUNE[b % 4]:
                                note('flute', at, six, length - 0.5, pitch, 0.72)
                    else:
                        for six, length, pitch in TUNE[b % 4]:
                            note('lead', at, six, length - 0.3, pitch, 0.9)
                if ON['six_var'] and b == 11:
                    note('toms', at, 9, 1, 't2', 0.68)
                    note('toms', at, 10.5, 1, 'ft', 0.72)
                if ON['six_halo'] and not ch_drop:                  # legato 3-bar suspended strings 6:8:9 halo + off-bar flute counterpoint (0 D/D#, drops on ch_drop, keeps pulse=148!)
                    if b % 3 == 0:
                        sh_ch = ('B4,E5,F#5', 'E4,A4,B4')[(b // 3) % 2] if b >= 12 else ('B3,E4,F#4', 'E3,A3,B3')[(b // 3) % 2]
                        note('strings', at, 0, 11.0 if b == 21 else 35.0, sh_ch, (0.92 if ON['pulse_weave'] else 0.84) if b >= 12 else (0.86 if ON['pulse_weave'] else 0.78))
                    if ON['pulse_weave'] and b < 12:
                        if b % 3 == 0:
                            note('flute', at, 0, 34.0, (('B5,F#6', 'E5,B5') if ON['lift_drive22'] else ('B4,F#5', 'E5,B5'))[(b // 3) % 2], 0.80)
                        for six_pw in range(BAR):
                            g_pw = b * BAR + six_pw
                            if g_pw % 9 == 0:
                                note('clean', at, six_pw, 4.0, 'E4,B4', 0.66)
                            if g_pw % 8 == 0 and not ON['lift_drive22']:
                                note('clean', at, six_pw, 3.5, 'F#4,C#5', 0.60)
                    if b < 18 and b % 3 == 1:
                        note('flute', at, 3, 20.0, ('E5', 'F#5', 'A4', 'B4', 'C#5', 'E5')[b // 3], 0.72)
                    if ON['six_prism'] and b < 22:                  # 6:8:9 dry lead counter-figure (zero flute/strings/clean overlap with sec 5 -> breaks sec 10 off BOTH sec 5 & sec 8/1 < 0.45! 0 D/D#!)
                        sp_p = ('B4', 'F#4', 'B4', 'F#4', 'E4', 'B4')
                        if b % 2 == 0:
                            note('lead', at, 0, 8.5, sp_p[b % 6], 0.56 if b < 12 else 0.62)
                        if ON['six_shadow'] and b % 2 == 1:         # odd-bar low dry lead B3/F#3/E3 shadow answering even-bar B4/F#4 (0 D/D#, separates sec 10 < 0.42 & lifts bv!)
                            note('lead', at, 3, 6.0, ('F#3', 'B3', 'E3')[((b - 1) // 2) % 3], 0.64 if b < 12 else 0.72)
                        if ON['six_prism19'] and b % 2 == 1 and not ON['lift_drive22']:
                            note('clean', at, 3, 3.0, 'B4,F#5' if b % 4 == 1 else 'E5,B5', 0.68)
                if last:
                    for six in range(6, BAR):
                        note('toms', at, six, 1, ('t1', 't2', 't3', 'ft')[min(3, (six - 6) // 2)], 0.8 + 0.01 * six)
            if kind == 'major':                                 # FOUR, FIVE, SIX: the chord with its third, as three pulses and as three ratios; together every five bars
                for six in range(BAR):
                    g = b * BAR + six
                    if g % BAR == 0:                            # five: D sharp, the bar: the third is home
                        for n in (('D#2', 'D#3', 'D#4') if ON['full5'] else ('D#3', 'D#4')):   # (a chord cannot be written in Hz: a note each)
                            note('right', at, six, 11, pure(n), 0.95)
                        if ON['full5']:
                            for n in ('D#3', 'D#4'):
                                note('clean', at, six, 8, pure(n), 0.7)
                        if b:
                            note('metal', at, six, 6, 'c' if g % TURN5 == 0 else 'x', 0.8 if g % TURN5 == 0 else 0.65)
                    if g % 15 == 0:                             # four: B, every fifteen sixteenths, across the bar line
                        note('bass', at, six, 14, 'B1' if g % TURN5 else 'B0', 0.92)
                        note('kick', at, six, 1, 'k', 0.95)
                    if g % 10 == 0 and (ON['count5'] or g >= TURN5):   # six: F sharp, every ten (from bar 1 when count5 already stated it)
                        for n in (('F#2', 'F#3', 'F#4') if ON['full5'] else ('F#2', 'F#3')):
                            note('left', at, six, 9, pure(n), 0.95)
                        note('snare', at, six, 1, 's', 0.95)
                if ON['count5'] or b >= bars // 2:              # from bar 1 when count5 preceded it, else third turn
                    hi5 = ON['turn5'] and b >= 10
                    for six, length, pitch in HOOK5[b % 5]:
                        p5 = f'{pitch[:-1]}{int(pitch[-1]) + 1}' if hi5 else pitch
                        note('lead', at, six, length - 0.3, pure(p5), 0.9)
                        if ON['turn5'] and b >= 15:             # pure-ratio flute doubling in lower octave on final turn
                            note('flute', at, six, length - 0.5, pure(pitch), 0.72)
                if ON['six_var'] and not last and b >= 5 and b % 5 == 4:
                    note('clean', at, 6, 4, pure('F#4'), 0.66)
                    note('toms', at, 9, 1, 't2', 0.72)
                    note('toms', at, 10.5, 1, 'ft', 0.76)
                if ON['pulse_drive16'] and not last and b % 2 == 1:
                    note('metal', at, 3, 0.6, 'oh', 0.62)
                    note('snare', at, 3, 0.8, 'ss', 0.72)
                    note('metal', at, 9, 0.6, 'oh', 0.62)
                    note('snare', at, 9, 0.8, 'ss', 0.72)
                    note('metal', at, 11, 0.5, 'h', 0.52)
                    if ON['pulse_weave17'] and b % 4 == 3:
                        note('toms', at, 1.5, 0.9, 't1', 0.64)
                        note('toms', at, 7.5, 0.9, 't2', 0.68)
                        note('clean', at, 3, 2.0, pure('D#5') if ON['sweet'] else 'D#5', 0.60)
                if ON['major_choir18'] and not last:
                    for nt_mc in ('D#5', 'F#5', 'B5'):
                        note('strings', at, 0, 11.2, pure(nt_mc) if ON['sweet'] else nt_mc, 0.78)
                    if b % 2 == 0:
                        note('clean', at, 3, 2.6, pure('D#4') if ON['sweet'] else 'D#4', 0.78)
                        note('clean', at, 9, 2.6, pure('F#4') if ON['sweet'] else 'F#4', 0.76)
                        if ON['major_prism20']:
                            note('clean', at, 0, 5.2, pure('D#5') if ON['sweet'] else 'D#5', 0.76)
                            note('clean', at, 6, 4.8, pure('F#5') if ON['sweet'] else 'F#5', 0.72)
                    else:
                        note('flute', at, 0, 10.6, pure('D#5') if ON['sweet'] else 'D#5', 0.78)
                        note('flute', at, 0, 10.6, pure('F#5') if ON['sweet'] else 'F#5', 0.74)
                        if ON['turn_prism23'] and b % 4 == 1:
                            note('flute', at, 0, 10.6, pure('D#6') if ON['sweet'] else 'D#6', 0.74)
                        if ON['weave_arc19']:
                            note('clean', at, 6, 2.4, pure('B5') if ON['sweet'] else 'B5', 0.72)
                            note('snare', at, 1.5, 0.7, 'ss', 0.62)
                            note('toms', at, 7.5, 0.9, 't1' if b % 4 == 1 else 't2', 0.64)
                if ON['end_surge'] and not last:                    # pure-ratio 5-bar alternating clean shimmer & off-grid ghost percussion in four, five, six (lifts barvariety & offgrid!)
                    if b % 5 == 1:
                        note('clean', at, 3, 3.0, pure('F#4'), 0.64)
                        note('snare', at, 7.5, 0.8, 'ss', 0.54)
                    elif b % 5 == 2:
                        note('clean', at, 9, 2.8, pure('D#4'), 0.64)
                        note('metal', at, 4.5, 1.0, 'oh', 0.48)
                    elif b % 5 == 3:
                        note('toms', at, 3, 1, 't1', 0.62)
                        note('toms', at, 7.5, 1, 't2', 0.66)
                    elif b % 5 == 0 and b:
                        note('snare', at, 7.5, 0.8, 'ss', 0.56)
                if last:
                    for six in range(6, BAR):
                        note('toms', at, six, 1, ('t1', 't2', 't3', 'ft')[min(3, (six - 6) // 2)], 0.8 + 0.01 * six)
            if kind == 'lift':
                chord = ('E2', 'B2', 'E3', 'A3') if b % 4 < 2 else ('F#2', 'C#3', 'F#3', 'B3')
                if ON['lift_arc']:
                    hits = (() if ON['lift_glow'] else (0, 3)) if last else (0, 3, 6, 9)  # tight 4-against-3 palm-muted build; beat 2+ of bar 12 drops for bare tom fill!
                    if not (ON['lift_choir'] and b < 11):
                        for side in ('left', 'right'):
                            for six in hits:
                                if six == 0:
                                    note(side, at, 0, 2.7, ','.join(chord), 0.95, expr={'pm': 0.2})
                                else:
                                    note(side, at, six, 1.8, ','.join(chord[:3]), 0.86, expr={'pm': 0.78})
                    for six in hits:
                        note('bass', at, six, 2.4 if six == 0 else 2.0, LOW[chord[0]] if six == 0 else chord[0], 0.92 if six == 0 else 0.82)
                else:
                    for side in ('left', 'right'):
                        note(side, at, 0, 11.5, ','.join(chord), 0.9)
                    note('bass', at, 0, 11, chord[0], 0.9)
                if ON['lift_climb']:                                # zero-ride tribal 4-against-3 tom build + bars 1-8 climbing suspended flute (0 D/D#!) breaking sec 5 off sec 3 while keeping 1439* >= 0.27!
                    if b < 8 and b % 2 == 0:
                        note('flute', at, 0, 22, ('E4', 'F#4', 'A4', 'B4')[b // 2], 0.72)
                    if not last and b % 2 == 0:
                        note('toms', at, 3, 1, 't2', 0.72)
                        note('toms', at, 9, 1, 'ft', 0.78)
                if ON['lift_drive']:                                # 4-against-3 closed-hat tension + bar-4/8 china + bars 9-11 octave-up right guitar lift (0 D/D#, keeps 1439* >= 0.25!)
                    ld_hits = (0, 3) if last else (0, 3, 6, 9)
                    for six in ld_hits:
                        note('metal', at, six, 0.9, 'h', 0.58 if six == 0 else 0.44)
                    if b in (4, 8):
                        note('metal', at, 0, 6, 'x', 0.68)
                    if b >= (11 if ON['lift_choir'] else 8) and not last:
                        up_l = ('E3', 'B3', 'E4') if b % 4 < 2 else ('F#3', 'C#4', 'F#4')
                        note('right', at, 0, 2.5, ','.join(up_l), 0.78, expr={'pm': 0.15})
                if ON['lift_choir'] and not last:                   # dark suspended strings + staccato 4-against-3 clean & flute chimes over 11-bar guitar-free swell (-10 -> -5 -> -1 dB) -> bar-12 bare tom cascade (0 D/D#, shatters sec 5 < 0.42!)
                    lc_s = (('E3,A3,B3', 'F#3,B3,C#4') if b < 6 else ('E4,A4,B4', 'F#4,B4,C#5'))[0 if b % 4 < 2 else 1]
                    for idx_ls, six_ls in enumerate((0, 3, 6, 9)):
                        note('strings', at, six_ls, 1.4, lc_s, (0.62 if idx_ls == 0 else 0.44) + 0.015 * b)
                    lc_c = ('E3', 'A3', 'B3', 'E4') if b % 4 < 2 else ('F#3', 'B3', 'C#4', 'F#4')
                    lc_f = ('E5', 'A5', 'B5', 'E5') if b % 4 < 2 else ('F#5', 'B5', 'C#6', 'F#5')
                    for idx_lc, six_lc in enumerate((0, 3, 6, 9)):
                        note('clean', at, six_lc, 1.5, lc_c[idx_lc], 0.68 if idx_lc == 0 else 0.52)
                        if (ON['lift_soar'] or b >= 4) and idx_lc in (1, 3):
                            note('flute', at, six_lc, 1.5, lc_f[idx_lc], (0.64 + 0.014 * b) if ON['lift_soar'] else (0.54 + 0.014 * (b - 4)))
                    if ON['lift_soar']:                             # bright 2-beat suspended strings fifth-halo (bars 1-10) & crisp 4-against-3 tribal toms from bar 1 (ZERO lead -> shatters sec 5 < 0.44 while keeping 1439* >= 0.20!)
                        if b < 10:
                            ls_st = ('E4,B4,E5', 'F#4,C#5,F#5')[0 if b % 4 < 2 else 1]
                            note('strings', at, 0, 5.5, ls_st, 0.76 + 0.012 * b)
                            note('strings', at, 6, 5.0, ls_st, 0.68 + 0.012 * b)
                        if b < 8 and b % 2 == 0:
                            note('toms', at, 3, 1, 't2', 0.58)
                            note('toms', at, 9, 1, 'ft', 0.64)
                    if ON['lift_glow'] and b < 9:                   # shimmering A/C#-highlighted upper suspended clean fifth-halo + high flute fifth-bell (0 D/D#, stops at bar 9 -> breaks sec 5 < 0.41 & lifts 1439* >= 0.23!)
                        lg_c = ('A4,E5,A5', 'C#5,F#5,B5')[0 if b % 4 < 2 else 1]
                        note('clean', at, 0, 5.2, lg_c, 0.72 + 0.015 * b)
                        note('clean', at, 6, 4.8, ('A4,C#5,E5', 'C#5,F#5')[0 if b % 4 < 2 else 1], 0.62 + 0.015 * b)
                        note('flute', at, 0, 10.0, ('A5,C#6', 'C#6,A5')[0 if b % 4 < 2 else 1], 0.72)
                        if ON['lift_spire'] and b % 2 == 1:         # bright upper A5/C#6/E6 suspended clean chimes (0 D/D# -> negative m vs both sec 1 & sec 3 -> pulls sec 5 < 0.39!)
                            note('clean', at, 3, 4.2, ('A5,E6', 'C#6,F#5')[0 if b % 4 < 2 else 1], 0.72)
                            note('clean', at, 9, 3.0, ('E5,A5', 'F#5,C#6')[0 if b % 4 < 2 else 1], 0.64)
                            if ON['lift_crown18']:
                                note('clean', at, 6, 4.0, ('E5,B5', 'F#5,C#6')[0 if b % 4 < 2 else 1], 0.74)
                        if ON['lift_held21'] and b < 10 and b % 2 == 0:
                            note('clean', at, 3, 2.2, 'A5,E6' if b % 4 == 0 else 'C#6,F#6', 0.68)
                            note('clean', at, 9, 2.2, 'E5,B5' if b % 4 == 0 else 'F#5,C#6', 0.66)
                    if b >= 8:
                        note('toms', at, 3, 1, 't2' if b < 10 else 't1', 0.54 + 0.025 * (b - 8))
                        note('toms', at, 9, 1, 'ft', 0.60 + 0.025 * (b - 8))
            if kind == 'third':
                root = CHORDS[b % 4]
                sweet = ON['sweet'] and root == 'B1'            # on B the chord is 4 to 5 to 6 of B (a chord cannot be written in Hz: a note each)
                if ON['rhythm_arc'] and b % 4 != 0 and not (last and name == 'the third'):
                    th_pat = ((0, 2.5, 0.08), (3, 1.9, 0.55), (6, 1.9, 0.55), (9, 1.9, 0.55)) if b % 4 == 1 else (((0, 2.5, 0.06), (3, 5.2, 0.14), (9, 2.4, 0.22)) if b % 4 == 2 else ((0, 8.2, 0.08), (9, 1.3, 0.48), (10.5, 1.3, 0.34)))
                    for six_t, len_t, pm_t in th_pat:
                        if sweet:
                            for n in FIFTH[root]:
                                note('left', at, six_t, len_t, pure(n), 0.94 if six_t == 0 else 0.86, expr={'pm': pm_t})
                            for n in THIRD:
                                n_r = f'{n[:-1]}{int(n[-1]) + 1}' if (b % 4 == 3 and six_t >= 9) else n
                                note('right', at, six_t, len_t, pure(n_r), 0.94 if six_t == 0 else 0.86, expr={'pm': pm_t})
                        else:
                            note('left', at, six_t, len_t, ','.join(FIFTH[root]), 0.94 if six_t == 0 else 0.86, expr={'pm': pm_t})
                            ch_rt = UP_FIFTH[root] if (b % 4 == 2 and six_t == 3 and root in UP_FIFTH) else (THIRD if root == 'B1' else FIFTH[root])
                            note('right', at, six_t, len_t, ','.join(ch_rt), 0.94 if six_t == 0 else 0.86, expr={'pm': pm_t})
                else:
                    th_end = 5.5 if (ON['held_hush'] and last and name == 'the third') else 11.5
                    for n in (FIFTH[root] if sweet else ()):
                        note('left', at, 0, th_end, pure(n), 0.95)
                    for n in (THIRD if sweet else ()):
                        note('right', at, 0, th_end, pure(n), 0.95)
                    if not sweet:
                        note('left', at, 0, th_end, ','.join(FIFTH[root]), 0.95)
                        note('right', at, 0, th_end, ','.join(THIRD) if root == 'B1' else ','.join(FIFTH[root]), 0.95)
                for six in ((0, 3, 6, 9) if ON['four'] else (0, 6, 8)):
                    if ON['held_hush'] and last and name == 'the third' and six >= 6:
                        continue
                    note('bass', at, six, (2.6 if six == 0 else 2.4) if ON['four'] else (5 if six == 0 else 2 if six == 6 else 3.5), LOW[root] if six == 0 else root, 0.9 if (not ON['four'] or six == 0) else 0.84)
            if kind == 'coda' and b % 4 == 0:
                for side in ('left', 'right'):
                    note(side, at, 0, 44 if b < bars - 4 else 47, ','.join(SUS), 0.92 - 0.06 * (b // 4))
                note('bass', at, 0, 40, 'B1', 0.9 - 0.06 * (b // 4))
                if ON['coda_halo17'] and b < bars - 4:
                    note('strings', at, 0, 42, 'E3,B3,E4' if b == 0 else ('B3,E4,F#4' if b == 4 else 'E4,B4'), 0.72)
                    note('flute', at, 0, 40, 'E4' if b < 8 else 'E5', 0.68)
                if ON['major_prism20'] and b < bars - 4:
                    note('clean', at, 6, 18, 'E5,B5' if b == 0 else ('F#5,B5' if b == 4 else 'E5'), 0.56)
            if kind in ('verse', 'held'):
                bp = 'B1' if b % 4 < 2 else ('E2' if b % 4 == 2 else 'F#2')
                if not (ON['verse_rest'] and name == 'second verse' and b >= bars - 2) and not (ON['v1_breath'] and name == 'first verse' and b >= bars - 2) and not (ON['turn_drop'] and name == 'second verse' and b < 2) and not (ON['held_hush'] and kind == 'held' and b < 2):
                    note('bass', at, 0, 7 if kind == 'verse' else (8.5 if ON['held2'] and kind == 'held' and b >= 12 else 11), bp, 0.85)
                    if kind == 'verse' and not (ON['cut_lift'] and last):
                        note('bass', at, 8, 3, bp, 0.75)
                    elif ON['held2'] and kind == 'held' and b >= 12 and not (ON['held_breath'] and b % 2 == 1):
                        note('bass', at, 9, 2.8, bp, 0.72)
            # ---- the clean guitar: fours in the open (its accents are the bar's three), threes in the verses (its accents are four), fours in eighths where it is held
            if kind == 'open':
                for six in range(BAR):
                    note('clean', at, six, 3, ARP4[six % 4], 0.8 if six % 4 == 0 else 0.6)
            if kind in ('held', 'coda') and not (kind == 'coda' and b >= bars - 4):
                cell = ('B2', 'E3', 'A3', 'F#3') if ON['second'] and kind == 'held' else ARP4
                for k in ((() if ON['held_still17'] else (() if (ON['open_bloom'] and (b % 4 != 0 if ON['lift_held21'] else b % 2 == 1)) else (0,))) if (ON['open_bloom'] and ON['held_breath'] and kind == 'held') else ((0, 3) if (ON['held_breath'] and kind == 'held') else range(6))):  # held_still17: pure strings/flute/ride sanctuary (zero clean plucks -> sec 7 <= 0.36, dcv >= 0.39/0.38!)
                    note('clean', at, 2 * k, 9 if (ON['held_breath'] and kind == 'held') else 6, cell[(b * 6 + k) % 4], 0.8 if (b * 6 + k) % 4 == 0 else 0.6)

            if kind == 'verse':
                arp = (('B2', 'E3', 'A3') if b % 4 < 2 else ('E3', 'A3', 'B3') if b % 4 == 2 else ('F#3', 'A3', 'C#4')) if ON['second'] and name == 'second verse' else ARP3
                for six in range(8 if ON['cut_lift'] and last else BAR):
                    note('clean', at, six, 3, arp[six % 3], 0.8 if six % 3 == 0 else 0.6)
                if ON['verse_air'] and name == 'second verse' and b >= 8 and b % 2 == 0 and not last:
                    note('clean', at, 0, 7, 'F#4,B4', 0.52)
                if ON['v1_arc'] and name == 'first verse' and b >= 16 and not last:
                    note('clean', at, 6, 5, 'E4' if b % 2 == 0 else 'F#4', 0.44)
                if ON['pulse_weave'] and name == 'first verse' and b >= 8 and b < bars - 2:
                    if b % 2 == 0:
                        note('clean', at, 3, 2.2, 'A4,B4' if b % 4 == 0 else 'F#4,C#5', 0.50)
                    if b % 4 == 2:
                        note('toms', at, 3, 1, 't1', 0.48)
                        note('toms', at, 9, 1, 't2', 0.52)
            if ON['held_drone'] and kind == 'held' and not (ON['held_hush'] and b < 2):   # bar-by-bar suspended mellotron-strings pad (0 D/D#; held_hush opens 2 bars bare clean+flute -> explodes 1756* >= 0.24!)
                hd_lo = ('F#3,C#4,E4', 'A3,C#4,F#4', 'E4,A4,B4', 'F#4,C#5,E5') if ON['lift_held21'] else ('B2,E3,F#3', 'B2,F#3,A3', 'E3,A3,B3', 'F#3,B3,C#4')
                hd_hi = ('F#4,C#5,E5', 'A4,C#5,F#5', 'E5,A5,B5', 'F#5,C#6,E6') if ON['lift_held21'] else ('B3,E4,F#4', 'B3,F#4,A4', 'E4,A4,B4', 'F#4,B4,C#5')
                note('strings', at, 0, 11.4, (hd_hi if b >= 12 else hd_lo)[b % 4], (0.50 if ON['held_hush'] else 0.76) if b < 12 else (0.58 if ON['held_hush'] else 0.84))
            if kind == 'coda' and b == bars - 4:
                note('clean', at, 0, 44, 'E3', 0.7)             # the last word is the fourth: it does not come down
            # ---- the tune: withheld on the flute, landed on the lead
            if kind in ('verse', 'held') and (kind == 'held' or b >= 8):
                h_hi = ON['held2'] and kind == 'held' and b >= (16 if ON['held_breath'] else 12)
                if not (ON['held_breath'] and kind == 'held' and (b % 4 != 0 if ON['lift_held21'] else b % 2 == 1)):
                    for six, length, pitch in TUNE[b % 4]:
                        pf = f'{pitch[:-1]}{int(pitch[-1]) + 1}' if h_hi else pitch
                        note('flute', at, six, length - 0.5, pf, 0.8)
                if ON['held_color'] and kind == 'held' and b >= (4 if ON['held_breath'] else 8) and b % 2 == 0:
                    hc_p = (('E5', 'F#5')[(b - 4) // 2 % 2] if b < 12 else ('E5', 'F#5', 'B5', 'F#5')[(b - 12) // 2 % 4]) if ON['held_bloom22'] else (('E4', 'F#4')[(b - 4) // 2 % 2] if b < 12 else ('E5', 'F#5', 'E5', 'B4')[(b - 12) // 2 % 4])
                    note('lead', at, 0, 10.5, hc_p, ((0.25 if b < 12 else 0.28) if ON['held_bloom22'] else (0.20 if b < 12 else 0.23)) if ON['held_breath'] else (0.44 if b < 12 else 0.50))
            if kind == 'third':
                hi = ON['soar'] and name == 'the third again' and b >= bars // 2
                for six, length, pitch in HOOK[b % 4]:
                    p0 = f'{pitch[:-1]}{int(pitch[-1]) + 1}' if hi else pitch
                    note('lead', at, six, length - 0.3, pure(p0) if ON['sweet'] and CHORDS[b % 4] == 'B1' else p0, 0.9)
                    if ON['third_fl'] and name == 'the third again' and b >= bars // 2:
                        note('flute', at, six, length - 0.5, pure(pitch) if ON['sweet'] and CHORDS[b % 4] == 'B1' else pitch, 0.72)
                    if ON['third_peak'] and name == 'the third' and b >= 16:
                        note('flute', at, six, length - 0.5, pure(pitch) if ON['sweet'] and CHORDS[b % 4] == 'B1' else pitch, 0.56)
                if ON['third_bloom17'] and not (last and name == 'the third'):
                    root_tb = CHORDS[b % 4]
                    if root_tb == 'B1':
                        for nt_tb in ('D#5', 'F#5', 'B5'):
                            note('strings', at, 0, 11.2, pure(nt_tb) if ON['sweet'] else nt_tb, 0.78)
                        if b % 2 == 0:
                            note('clean', at, 3, 2.4, pure('D#4') if ON['sweet'] else 'D#4', 0.76)
                            note('clean', at, 9, 2.4, pure('F#4') if ON['sweet'] else 'F#4', 0.74)
                        else:
                            note('flute', at, 0, 10.5, pure('D#5') if ON['sweet'] else 'D#5', 0.78)
                            if ON['third_shimmer18']:
                                note('clean', at, 6, 3.0, pure('B5') if ON['sweet'] else 'B5', 0.70)
                                note('snare', at, 1.5, 0.7, 'ss', 0.56)
                                note('toms', at, 7.5, 0.9, 't1' if b % 4 == 1 else 't2', 0.60)
                    else:
                        note('strings', at, 0, 11.2, 'E5,B5' if root_tb == 'E2' else 'F#5,C#6', 0.72)
                        if b % 2 == 1:
                            note('flute', at, 0, 10.5, 'E5' if root_tb == 'E2' else 'F#5', 0.74)
            # ---- the kit
            if kind == 'riff' or (kind == 'both' and b % 4 < 2):          # the kit has the three, and nothing between its beats
                for six in (0, 8):
                    note('kick', at, six, 1, 'k', (0.84 if six == 8 else 0.90) if ON['third_groove21'] else 0.95)
                if ON['cross'] and kind == 'riff':                        # soft 4-against-3 pickup locking guitars' final hit
                    note('kick', at, 9, 1, 'k', 0.88 if ON['third_groove21'] else 0.72)
                    if ON['third_groove21']:
                        note('kick', at, 3, 1, 'k', 0.80 if b % 2 == 1 else 0.66)
                note('snare', at, 4, 1, 's', 0.86 if ON['third_groove21'] else 0.95)
                for six in (0, 4, 8):
                    note('metal', at, six, 1, 'h', 0.60 if ON['third_groove21'] else 0.7)
                if ON['six_build'] and kind == 'riff':
                    if b >= 8 and b % 4 == 0:
                        note('metal', at, 0, 6, 'x', 0.62)
                    if b in (7, 15):
                        for six, pc, vl in ((8, 't1', 0.76), (9.5, 't2', 0.80), (11, 'ft', 0.84)):
                            note('toms', at, six, 1, pc, vl)
                if ON['rhythm_arc'] and kind == 'riff' and not last:
                    if b % 4 == 0 and ON['pulse_weave']:
                        note('metal', at, 10, 0.6, 'h', 0.46)
                    if b % 4 == 1:
                        note('snare', at, 3, 0.8, 's', 0.54)
                        if ON['pulse_weave']:
                            note('metal', at, 9, 1.2, 'oh', 0.50)
                    elif b % 4 == 2:
                        note('toms', at, 3, 1, 't1', 0.66)
                        note('toms', at, 9, 1, 't2', 0.70)
                    elif b % 4 == 3:
                        note('metal', at, 3, 1.2, 'oh', 0.52)
                        note('snare', at, 9, 0.8, 's', 0.56)
                    if ON['pulse_drive16'] and b % 2 == 1:          # odd-bar-only punchy off-112-eighth-grid 4-against-3 accents (3, 9 oh+ss+tom & 1, 5, 7, 11 -> bv 97+, offgrid >= 0.30/0.30, dcv >= 0.37/0.37!)
                        note('metal', at, 1, 0.5, 'h', 0.54)
                        note('metal', at, 3, 0.6, 'oh', 0.74 if ON['third_groove21'] else 0.66)
                        note('snare', at, 3, 0.8, 'ss', 0.86 if ON['third_groove21'] else 0.78)
                        note('snare', at, 5, 0.8, 'ss', 0.60)
                        note('toms', at, 7, 1, 't2', 0.66)
                        note('metal', at, 9, 0.6, 'oh', 0.74 if ON['third_groove21'] else 0.66)
                        note('snare', at, 9, 0.8, 'ss', 0.86 if ON['third_groove21'] else 0.78)
                        note('metal', at, 11, 0.5, 'h', 0.54)
                    if ON['weave_arc19'] and b % 2 == 1:
                        note('clean', at, 3, 2.2, 'B4,F#5' if b % 4 == 1 else 'E5,B5', 0.70)
                        note('snare', at, 1.5, 0.7, 'ss', 0.64)
                        note('toms', at, 10.5, 0.9, 't1' if b % 4 == 1 else 'ft', 0.66)
                    if ON['pulse_spark20'] and b % 2 == 1:
                        note('metal', at, 1.5, 0.5, 'h', 0.50)
                        note('snare', at, 4.5, 0.7, 'ss', 0.62)
                        note('metal', at, 4.5, 0.5, 'h', 0.52)
                        note('snare', at, 7.5, 0.7, 'ss', 0.58)
                        note('metal', at, 10.5, 0.5, 'h', 0.52)
                    if ON['pulse_weave17'] and b % 4 == 3:
                        note('toms', at, 1.5, 0.9, 't1', 0.64)
                        note('toms', at, 7.5, 0.9, 't2', 0.68)
                        note('clean', at, 3, 2.0, 'F#4,B4', 0.58)
                        note('clean', at, 9, 2.0, 'E4,B4', 0.56)
                        note('snare', at, 10.5, 0.7, 'ss', 0.58)
            if kind == 'turned' or (kind == 'both' and b % 4 >= 2):       # the kit has the four
                for six in (0, 6):
                    note('kick', at, six, 1, 'k', 0.95)
                for six in (3, 9):
                    note('snare', at, six, 1, 's', 0.95)
                for six in (0, 3, 6, 9):
                    note('metal', at, six, 1, 'oh' if (ON['turn_voice'] and kind == 'turned' and six == 6 and b % 2 == 1) else 'h', 0.62 if (ON['turn_voice'] and kind == 'turned' and six == 6 and b % 2 == 1) else 0.7)
                if ON['six_build'] and kind == 'turned':
                    if b >= 8 and b % 4 == 0:
                        note('metal', at, 0, 6, 'x', 0.64)
                    if last:
                        for six, pc, vl in ((8, 't1', 0.78), (9.5, 't2', 0.82), (11, 'ft', 0.86)):
                            note('toms', at, six, 1, pc, vl)
                if ON['six_var'] and kind == 'turned' and not last:
                    if b % 2 == 1:
                        note('metal', at, 9, 1.2, 'oh', 0.50)
                    if b % 4 == 3:
                        note('snare', at, 11, 0.8, 's', 0.58)
                if ON['rhythm_arc'] and kind == 'turned' and not last:
                    if b % 4 == 1:
                        note('metal', at, 3, 1.2, 'oh', 0.52)
                    elif b % 4 == 2:
                        note('toms', at, 3, 1, 't1', 0.66)
                        note('toms', at, 9, 1, 't2', 0.70)
                    if ON['end_surge'] and b % 2 == 0:
                        note('snare', at, 7.5, 0.8, 'ss', 0.56)
                    if ON['pulse_drive16'] and b % 2 == 1:
                        note('metal', at, 3, 0.6, 'oh', 0.62)
                        note('snare', at, 3, 0.8, 'ss', 0.72)
                        note('snare', at, 5, 0.8, 'ss', 0.58)
                        note('metal', at, 9, 0.6, 'oh', 0.62)
                        note('snare', at, 9, 0.8, 'ss', 0.72)
                    if ON['lift_held21'] and b % 2 == 1:
                        note('clean', at, 3, 1.8, 'A5,E6' if b % 4 == 1 else 'C#6,F#6', 0.72)
                        note('clean', at, 9, 1.8, 'F#5,C#6' if b % 4 == 1 else 'E5,B5', 0.70)

            if ON['both_fill'] and kind == 'both':
                if b % 4 == 0 and b:
                    note('metal', at, 0, 6, 'c', 0.76)
                if last:
                    for six in range(6, BAR):
                        note('toms', at, six, 1, ('t1', 't2', 't3', 'ft')[min(3, (six - 6) // 2)], 0.8 + 0.01 * six)
            if ON['riff_var'] and kind == 'both' and b % 2 == 1 and not last:
                note('metal', at, 9, 1.2, 'oh', 0.52)
                note('snare', at, 11, 0.8, 's', 0.56)
            if ON['six_var'] and kind == 'both' and b % 4 == 3 and not last:
                note('toms', at, 9, 1, 't1', 0.70)
                note('toms', at, 10.5, 1, 'ft', 0.74)
            if ON['pulse_weave'] and kind == 'both' and b % 4 == 0 and not last:
                note('metal', at, 10, 0.6, 'h', 0.46)
            if ON['end_surge'] and kind == 'both' and not last:     # 4-bar alternating suspended clean bell & off-grid ghost percussion in both ways (0 D/D#; lifts barvariety & offgrid!)
                if b % 4 == 1:
                    note('clean', at, 3, 2.2, 'B4,F#5', 0.56)
                    note('snare', at, 6, 0.8, 'ss', 0.52)
                elif b % 4 == 3:
                    note('clean', at, 9, 2.2, 'E5,B5', 0.56)
                    note('snare', at, 7.5, 0.8, 'ss', 0.54)
                    note('metal', at, 4.5, 0.9, 'oh', 0.46)
            if ON['pulse_drive16'] and kind == 'both' and b % 2 == 1 and not last:
                note('metal', at, 1, 0.5, 'h', 0.54)
                note('metal', at, 3, 0.6, 'oh', 0.66)
                note('snare', at, 3, 0.8, 'ss', 0.78)
                note('snare', at, 5, 0.8, 'ss', 0.60)
                note('toms', at, 7, 1, 't1', 0.66)
                note('metal', at, 9, 0.6, 'oh', 0.66)
                note('snare', at, 9, 0.8, 'ss', 0.78)
                note('metal', at, 11, 0.5, 'h', 0.54)
            if ON['weave_arc19'] and kind == 'both' and b % 2 == 1 and not last:
                note('clean', at, 6, 2.2, 'B4,F#5' if b % 4 == 1 else 'A4,E5', 0.70)
                note('snare', at, 1.5, 0.7, 'ss', 0.64)
                note('toms', at, 10.5, 0.9, 't2' if b % 4 == 1 else 'ft', 0.66)
            if ON['pulse_spark20'] and kind == 'both' and b % 2 == 1 and not last:
                note('metal', at, 1.5, 0.5, 'h', 0.48)
                note('snare', at, 4.5, 0.7, 'ss', 0.60)
                note('metal', at, 4.5, 0.5, 'h', 0.50)
                note('snare', at, 7.5, 0.7, 'ss', 0.56)
                note('metal', at, 10.5, 0.5, 'h', 0.50)
                if ON['pulse_weave17'] and b % 4 == 3:
                    note('toms', at, 1.5, 0.9, 't1', 0.64)
                    note('toms', at, 7.5, 0.9, 't2', 0.68)
                    note('clean', at, 3, 2.0, 'F#4,C#5', 0.58)
                    note('clean', at, 9, 2.0, 'E4,B4', 0.56)
                    note('snare', at, 10.5, 0.7, 'ss', 0.58)
            if kind == 'verse':                                           # the hat has the four (with the clean guitar's cell), the stick the three
                if not (ON['verse_rest'] and name == 'second verse' and b >= bars - 2) and not (ON['v1_breath'] and name == 'first verse' and b >= bars - 2) and not (ON['turn_drop'] and name == 'second verse' and b < 2):  # bare clean + bass entry (turn_drop) and bare exit (verse_rest)
                    note('kick', at, 0, 1, 'k', 0.85)
                    if ON['second'] and name == 'second verse':
                        if not (ON['cut_lift'] and last):
                            note('kick', at, 9, 1, 'k', 0.72)
                        if b >= 8:
                            note('kick', at, 3, 1, 'k', 0.68)
                    elif ON['four']:                                      # first verse: sparser than second, one soft pickup on six=9
                        if not (ON['cut_lift'] and last):
                            note('kick', at, 9, 1, 'k', 0.65)
                    for six in ((4,) if ON['cut_lift'] and last else (4, 8)):
                        note('snare', at, six, 1, 'ss', 0.7)
                    for six in ((0, 3, 6) if ON['cut_lift'] and last else (0, 3, 6, 9)):
                        v1_oh = ON['v1_arc'] and name == 'first verse' and b >= 8 and b % 2 == 1 and six == 9
                        note('metal', at, six, 1.2 if v1_oh else 1, 'oh' if v1_oh else 'h', 0.46 if v1_oh else 0.6)
                    if ON['v1_arc'] and name == 'first verse' and b >= 8 and b % 4 == 3:
                        note('toms', at, 10.5, 1, 't2', 0.56)
                if ON['cut_lift'] and last:                               # beat-3 tom pickup + bar-1 china launching cleanly out of both verses
                    for six, pc, vl in ((8, 't1', 0.82), (9.5, 't2', 0.86), (11, 'ft', 0.90)):
                        note('toms', at, six, 1, pc, vl)
            if kind == 'lift':
                lk = (0, 3) if (ON['lift_arc'] and last) else (((0, 6) if (ON['lift_choir'] and not ON['lift_soar'] and b < 5) else (0, 3, 6, 9)) if ON['four'] else (0, 4, 8))
                for six in lk:
                    note('kick', at, six, 1, 'k', 0.9)
                for six in (range(0, BAR) if last else (6, 9) if b % 2 else ()):
                    note('toms', at, six, 1, ('t1', 't2', 't3', 'ft')[min(3, six // 3)], 0.8 + 0.01 * six)
            if kind == 'third':
                if ON['four']:
                    kicks = (0, 3, 6, 9) if (name == 'the third again' or ON['cross']) else (0, 6, 9)
                else:
                    kicks = (0, 6, 9) if ON['soar'] and name == 'the third again' and b >= bars // 2 else (0, 6)
                for six in kicks:
                    if ON['held_hush'] and last and name == 'the third' and six >= 6:
                        continue
                    note('kick', at, six, 1, 'k', (0.94 if six in (3, 9) else (0.84 if six == 0 else 0.88)) if ON['third_groove21'] else (0.82 if six == 3 else 0.85 if six == 9 else 0.95))
                for six in (4, 8):
                    note('snare', at, six, 1, 's', 0.80 if ON['third_groove21'] else 0.95)
                for k in range(9):                               # FOUR AGAINST THREE INSIDE THE BEAT: the ride has three to a beat
                    note('metal', at, 4 * k / 3, 1.2, 'rd', ((0.72 if ON['third_groove21'] else 0.84) if ON['third_peak'] else 0.75) if k % 3 == 0 else 0.55)
                for six in range(BAR):                           # and the clean guitar four
                    note('clean', at, six, 2, pure(RUN[root][six % 4]) if ON['sweet'] and root == 'B1' else RUN[root][six % 4], 0.7 if six % 4 == 0 else 0.5)
                if b % 4 == 0 and b:
                    note('metal', at, 0, 8, 'c', 0.8)
                if ON['riff_var'] and b % 4 == 3:
                    note('toms', at, 9, 1, 't2' if b < bars // 2 else 'ft', 0.72)
                    note('toms', at, 10.5, 1, 'ft', 0.78)
                if ON['v1_arc'] and b % 4 == 2:
                    note('snare', at, 9, 0.8, 's', 0.56)
                if ON['rhythm_arc']:
                    if b % 4 == 1:
                        note('metal', at, 3, 1.2, 'oh', 0.52)
                    elif b % 4 == 2:
                        note('toms', at, 3, 1, 't1', 0.66)
                        note('toms', at, 9, 1, 't2', 0.70)
                    elif b % 4 == 3:
                        note('snare', at, 3, 0.8, 's', 0.54)
                    if b % 4 in (1, 3):
                        p_th = pure('D#4') if (ON['sweet'] and root == 'B1') else ('D#4' if root == 'B1' else ('C#5' if root == 'F#2' else 'B4'))
                        for six_th in (3, 9):
                            note('clean', at, six_th, 2.2, p_th, 0.62)
                    if ON['end_surge'] and not (last and name == 'the third'):   # 4-bar alternating pure-ratio upper flute/clean accents & off-grid ghosts in the third sections (lifts barvariety & high-section density!)
                        if b % 4 == 0 and b:
                            p_es = pure('F#5') if (ON['sweet'] and root == 'B1') else ('F#5' if root == 'B1' else ('C#5' if root == 'F#2' else 'E5'))
                            note('clean', at, 6, 2.0, p_es, 0.58)
                            note('snare', at, 10.5, 0.8, 'ss', 0.50)
                        elif b % 4 == 2:
                            note('metal', at, 4.5, 1.1, 'oh', 0.48)
                            note('snare', at, 7.5, 0.8, 'ss', 0.52)
                            note('metal', at, 2, 0.6, 'h', 0.48)
                            note('metal', at, 10, 0.6, 'h', 0.48)
                        elif b % 4 == 1:
                            note('snare', at, 1.5, 0.8, 'ss', 0.52)
                            note('snare', at, 7.5, 0.8, 'ss', 0.50)
                            note('metal', at, 2, 0.6, 'h', 0.48)
                            note('metal', at, 10, 0.6, 'h', 0.48)
                    if ON['pulse_drive16'] and b % 2 == 1 and not (last and name == 'the third'):
                        note('metal', at, 1, 0.5, 'h', 0.54)
                        note('metal', at, 3, 0.6, 'oh', 0.64)
                        note('snare', at, 3, 0.8, 'ss', 0.76)
                        note('snare', at, 5, 0.8, 'ss', 0.60)
                        note('snare', at, 7, 0.7, 'ss', 0.58)
                        note('metal', at, 9, 0.6, 'oh', 0.64)
                        note('snare', at, 9, 0.8, 'ss', 0.76)
                        note('metal', at, 11, 0.5, 'h', 0.54)
                    if ON['pulse_weave17'] and b % 4 == 3 and not (last and name == 'the third'):
                        note('toms', at, 1.5, 0.9, 't1', 0.64)
                        note('toms', at, 7.5, 0.9, 't2', 0.68)
                        p_pw = pure('D#5') if (ON['sweet'] and CHORDS[b % 4] == 'B1') else ('E5' if CHORDS[b % 4] == 'E2' else 'F#5')
                        note('clean', at, 3, 2.0, p_pw, 0.60)
            if kind == 'open' and b >= 8:
                for six in ((0, 3, 6, 9) if ON['cross'] else (0, 4, 8)):
                    note('metal', at, six, 1, 'h', 0.45 if ON['cross'] else 0.4)
            if kind == 'coda' and b < bars - 4:
                note('kick', at, 0, 1, 'k', 0.85 - 0.05 * (b // 4))
                if b % 4 == 0:
                    note('metal', at, 0, 10, 'c', 0.7 - 0.08 * (b // 4))
            if kind == 'held':
                if ON['held_drone']:
                    if not (ON['held_hush'] and b < 2):
                        for six in (((0,) if ON['held_still17'] else ((0,) if b % 2 == 1 else (0, 6))) if ON['held_breath'] else ((0, 6) if (ON['held_hush'] and b < 12) else (0, 3, 6, 9))):
                            note('metal', at, six, 1.4, 'rd', (0.48 if ON['held_still17'] else (0.44 if six == 0 else 0.32)) if b >= 12 else (0.44 if ON['held_still17'] else (0.38 if six == 0 else 0.26)))
                        if ON['held_still17'] and b % 4 == 0:
                            note('metal', at, 0, 8, 'x', 0.44)
                else:
                    for six in ((0, 3, 6, 9) if ON['cross'] else (0, 4, 8)):
                        note('metal', at, six, 1, 'h', 0.42 if ON['cross'] else 0.35)
                if ON['held2'] and b >= 12 and not (ON['open_bloom'] and b % 2 == 1) and not ON['held_still17']:
                    for six in ((0,) if ON['held_breath'] else (0, 9)):
                        note('kick', at, six, 1, 'k', (0.52 if ON['breath_vault18'] else 0.65) if six == 0 else 0.55)
                if ON['held_color'] and not ON['held_breath'] and b >= 12 and b % 2 == 0:
                    note('toms', at, 9, 1, 'ft', 0.62)
        bar += bars
    return T


def lane(coda_fade_db=0.0, held_db=0.0):
    """The verses' level (QUIET dB down), optional held breath, and optional fade across suspended's final bars."""
    pts, bar = [['0b', 0]], 0
    for name, bars, kind in form():
        if kind == 'verse':
            qv = ((((((15.6 if ON['held_bloom22'] else 15.4) if ON['quiet_vault20'] else 12.3) if ON['breath_vault18'] else 10.2) if ON['coda_halo17'] else 9.5) if ON['open_bloom'] else 9.2) if ON['v1_breath'] else QUIET10) if ON['verse_air'] else (QUIET9 if ON['quiet_deep'] else QUIET)
            t0, t1 = bar * 3, (bar + bars) * 3
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', -qv], [f'{t1 - 0.25:g}b', -qv], [f'{t1:g}b', 0]]
        if ON['lift_choir'] and kind == 'lift':
            l0, lm, l1 = bar * 3, (bar + 8) * 3, (bar + bars - 1) * 3
            l_init = ((((-28.5 if ON['lift_held21'] else -25.5) if ON['breath_vault19'] else -23.2) if ON['lift_crown18'] else -19.8) if ON['lift_spire'] else -15.2) if ON['lift_glow'] else (-10.0 if ON['lift_soar'] else -10.5)
            l_mid = ((((-22.2 if ON['lift_held21'] else -19.6) if ON['breath_vault19'] else -17.6) if ON['lift_crown18'] else -14.4) if ON['lift_spire'] else -10.2) if ON['lift_glow'] else (-5.2 if ON['lift_soar'] else -5.5)
            pts += [[f'{l0 + 0.05:g}b', l_init], [f'{lm:g}b', l_mid], [f'{l1:g}b', -1.5], [f'{(bar + bars) * 3:g}b', 0]]
        if ON['third_bloom17'] and kind == 'third':
            t0, te = bar * 3, (bar + bars - 1) * 3
            tb_db = -2.6
            pts += [[f'{t0 + 0.05:g}b', 0], [f'{t0 + 0.25:g}b', tb_db], [f'{te - 0.25:g}b', tb_db], [f'{te:g}b', 0]]
        if ON['coda_halo17'] and kind == 'major':
            t0, tm, te = bar * 3, (bar + 14) * 3, (bar + bars) * 3
            if ON['major_choir18']:
                m_b0, m_b1 = ((-14.2, -11.2) if ON['turn_prism23'] else (-13.2, -10.2)) if ON['major_prism20'] else (-7.4, -5.0)
                pts += [[f'{t0 + 0.05:g}b', 0], [f'{t0 + 0.25:g}b', m_b0], [f'{tm:g}b', m_b1], [f'{te - 0.25:g}b', m_b1], [f'{te:g}b', 0]]
            else:
                pts += [[f'{t0 + 0.05:g}b', 0], [f'{t0 + 0.25:g}b', -2.0], [f'{te - 0.25:g}b', -2.0], [f'{te:g}b', 0]]
        if held_db and kind == 'held':
            t0, tm, t1 = bar * 3, (bar + bars // 2) * 3, (bar + bars) * 3
            h2 = held_db / 2
            if ON['held_breath']:                                   # deeper smooth linear ramp from bar 1 (-held_db-2) to bar 24 (-held_db+1.5) -> zero bar-13 kink (1882 <= 0.10!) & drops held ~-18 dBFS!
                hb0 = held_db + ((((((5.1 if ON['held_still23'] else 6.5) if ON['held_bloom22'] else 7.9) if ON['quiet_vault20'] else 5.2) if ON['breath_vault19'] else 4.5) if ON['breath_vault18'] else (3.3 if ON['held_still17'] else 2.8)) if held_db >= 5 else (((((5.3 if ON['held_still23'] else 6.7) if ON['held_bloom22'] else 8.1) if ON['quiet_vault20'] else 5.4) if ON['breath_vault19'] else 4.7) if ON['breath_vault18'] else (3.5 if ON['held_still17'] else 3.0)))
                hb1 = held_db + ((((((2.7 if ON['held_still23'] else 4.1) if ON['held_bloom22'] else 5.5) if ON['quiet_vault20'] else 2.8) if ON['breath_vault19'] else 2.2) if ON['breath_vault18'] else (1.3 if ON['held_still17'] else 0.4)) if held_db >= 5 else (((((3.7 if ON['held_still23'] else 5.1) if ON['held_bloom22'] else 6.5) if ON['quiet_vault20'] else 3.8) if ON['breath_vault19'] else 3.2) if ON['breath_vault18'] else (2.4 if ON['held_still17'] else 1.5)))
                pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', -hb0], [f'{t1 - 0.25:g}b', -hb1], [f'{t1:g}b', 0]]
            else:
                pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', -held_db], [f'{tm - 0.25:g}b', -held_db], [f'{tm:g}b', -h2], [f'{t1 - 0.25:g}b', -h2], [f'{t1:g}b', 0]]
        if ON['count9_air22'] and coda_fade_db and kind == 'count':
            t0, t1 = bar * 3, (bar + bars) * 3
            c9_b = -15.2 if ON['timbre_air23'] else -12.5
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', c9_b], [f'{t1 - 0.50:g}b', c9_b], [f'{t1 - 0.35:g}b', 0]]
        if ON['six_prism'] and kind == 'chord':
            t0, t1 = bar * 3, (bar + bars) * 3
            if ON['six_prism19']:
                if ON['quiet_vault20']:
                    te_sp = (bar + 20) * 3
                    pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', -23.0], [f'{te_sp:g}b', -12.6], [f'{t1 - 0.25:g}b', -12.6], [f'{t1:g}b', 0]]
                else:
                    tm_sp, te_sp = (bar + 10) * 3, (bar + 16) * 3
                    pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', -19.4], [f'{tm_sp:g}b', -19.4], [f'{te_sp:g}b', -12.6], [f'{t1 - 0.25:g}b', -12.6], [f'{t1:g}b', 0]]
            else:
                sp_bk = (-11.8 if ON['coda_halo17'] else -9.8) if ON['six_shadow'] else -7.6
                pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', sp_bk], [f'{t1 - 0.25:g}b', sp_bk], [f'{t1:g}b', 0]]
        if coda_fade_db and kind == 'coda':
            if ON['end_bare']:
                c0, f0, fm, f1 = bar * 3, (bar + 4) * 3, (bar + bars - 4) * 3, (bar + bars) * 3
                if ON['major_choir18']:
                    cb_0, cb_m, cb_e = (-6.8, -17.8, -26.8) if ON['major_prism20'] else (-4.6, -14.3, -22.7)
                    pts += [[f'{c0 + 0.05:g}b', 0], [f'{c0 + 0.25:g}b', cb_0], [f'{f0:g}b', cb_0], [f'{fm:g}b', cb_m], [f'{f1:g}b', cb_e]]
                else:
                    pts += [[f'{f0:g}b', 0], [f'{fm:g}b', ((-13.4 if ON['coda_halo17'] else -12.1) if ON['open_bloom'] else -11.8) if ON['held_breath'] else -11.0], [f'{f1:g}b', ((-21.8 if ON['coda_halo17'] else -20.5) if ON['open_bloom'] else -20.2) if ON['held_breath'] else -19.0]]
            else:
                f0, f1 = (bar + bars - 8) * 3, (bar + bars) * 3
                pts += [[f'{f0:g}b', 0], [f'{f1:g}b', -coda_fade_db]]
        bar += bars
    return {'lev': {'points': pts, 'curve': 0}}


def gtr_coda_lane():
    """left/right guitars trim -3.2 dB in six, eight, nine (six_prism) and fade smoothly across suspended's final bars."""
    pts, bar = [['0b', 0]], 0
    for name, bars, kind in form():
        if ON['third_shimmer18'] and kind == 'turned':
            t0, te = bar * 3, (bar + bars) * 3
            tr_g = ((-5.5 if ON['turn_prism23'] else -4.8) if ON['lift_drive22'] else -4.2) if ON['lift_held21'] else -2.2
            pts += [[f'{t0 + 0.05:g}b', 0], [f'{t0 + 0.25:g}b', tr_g], [f'{te - 0.25:g}b', tr_g], [f'{te:g}b', 0]]
        if ON['third_bloom17'] and kind == 'third':
            t0, te = bar * 3, (bar + bars - 1) * 3
            tg_db = -3.8
            pts += [[f'{t0 + 0.05:g}b', 0], [f'{t0 + 0.25:g}b', tg_db], [f'{te - 0.25:g}b', tg_db], [f'{te:g}b', 0]]
        if ON['coda_halo17'] and kind == 'major':
            t0, tm, te = bar * 3, (bar + 14) * 3, (bar + bars) * 3
            if ON['major_choir18']:
                mg_0, mg_1 = ((-17.2, -12.6) if ON['turn_prism23'] else (-16.2, -11.6)) if ON['major_prism20'] else (-9.2, -6.0)
                pts += [[f'{t0 + 0.05:g}b', 0], [f'{t0 + 0.25:g}b', mg_0], [f'{tm:g}b', mg_1], [f'{te - 0.25:g}b', mg_1], [f'{te:g}b', 0]]
            else:
                pts += [[f'{t0 + 0.05:g}b', 0], [f'{t0 + 0.25:g}b', -2.8], [f'{te - 0.25:g}b', -2.8], [f'{te:g}b', 0]]
        if ON['six_prism'] and kind == 'chord':
            if ON['six_prism19'] and ON['quiet_vault20']:
                t0, te, t1 = bar * 3, (bar + 20) * 3, (bar + bars) * 3
                pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', -24.0], [f'{te:g}b', -12.0], [f'{t1 - 0.25:g}b', -12.0], [f'{t1:g}b', 0]]
            else:
                t0, tm, te, t1 = bar * 3, (bar + 10) * 3, (bar + 16) * 3, (bar + bars) * 3
                sg0, sg1 = (((-20.8, -12.0) if ON['six_prism19'] else (-12.0, -10.0)) if ON['coda_halo17'] else (-10.0, -8.0)) if ON['six_shadow'] else (-6.5, -5.2)
                pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', sg0], [f'{tm:g}b', sg0], [f'{te:g}b', sg1], [f'{t1 - 0.25:g}b', sg1], [f'{t1:g}b', 0]]
        if kind == 'coda':
            if ON['end_bare']:
                c0, f0, fm, f1 = bar * 3, (bar + 4) * 3, (bar + bars - 4) * 3, (bar + bars) * 3
                if ON['major_choir18']:
                    cg_0, cg_m, cg_e = (-7.4, -22.0, -32.0) if ON['major_prism20'] else (-5.2, -18.5, -27.9)
                    pts += [[f'{c0 + 0.05:g}b', 0], [f'{c0 + 0.25:g}b', cg_0], [f'{f0:g}b', cg_0], [f'{fm:g}b', cg_m], [f'{f1:g}b', cg_e]]
                else:
                    pts += [[f'{f0:g}b', 0], [f'{fm:g}b', ((-17.5 if ON['coda_halo17'] else -16.2) if ON['open_bloom'] else -15.8) if ON['held_breath'] else -15.0], [f'{f1:g}b', ((-27.0 if ON['coda_halo17'] else -25.7) if ON['open_bloom'] else -25.2) if ON['held_breath'] else -24.0]]
                return {'lev': {'points': pts, 'curve': 0}}
            f0, f1 = (bar + bars - 8) * 3, (bar + bars) * 3
            pts += [[f'{f0:g}b', 0], [f'{f1:g}b', -CODA_GTR_FADE]]
            return {'lev': {'points': pts, 'curve': 0}}
        bar += bars


def strings_lane():
    """Post-amp auto.lev lane on mellotron-strings (which ignores note velocity): held_breath -4.8 -> -2.8 dB in held; lift_glow +1.8 dB in lift bars 1-10; six_prism +2.2 dB in six, eight, nine bars 1-22."""
    pts, bar = [['0b', 0]], 0
    for name, bars, kind in form():
        t0, t1 = bar * 3, (bar + bars) * 3
        if ON['lift_glow'] and kind == 'lift':
            te = (bar + 9) * 3
            ls_g = ((-0.80 if ON['breath_vault19'] else 2.25) if ON['lift_crown18'] else 1.25) if ON['lift_spire'] else 1.15
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', ls_g], [f'{te - 0.25:g}b', ls_g], [f'{te:g}b', 0]]
        if ON['third_bloom17'] and kind == 'third':
            te = (bar + bars - 1) * 3
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', -2.0], [f'{te - 0.25:g}b', -2.0], [f'{te:g}b', 0]]
        if ON['held_breath'] and kind == 'held':
            hs_g = ((((-13.6 if ON['held_still23'] else -18.2) if ON['quiet_vault20'] else -15.7) if ON['breath_vault19'] else -14.8) if ON['breath_vault18'] else (-11.3 if ON['held_still17'] else -11.7)) if ON['open_bloom'] else -10.5
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', hs_g], [f'{t1 - 0.25:g}b', hs_g], [f'{t1:g}b', 0]]
        if ON['six_prism'] and kind == 'chord':
            te = (bar + bars - 2) * 3
            ss_g = ((-18.6 if ON['quiet_vault20'] else -15.4) if ON['six_prism19'] else -9.5) if ON['six_shadow'] else -6.0
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', ss_g], [f'{te - 0.25:g}b', ss_g], [f'{te:g}b', 0]]
        if ON['major_choir18'] and kind == 'major':
            tm, te = (bar + 14) * 3, (bar + bars - 1) * 3
            ms0, ms1 = (-5.2, -3.2) if ON['major_prism20'] else (-6.0, -3.8)
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', ms0], [f'{tm:g}b', ms1], [f'{te - 0.25:g}b', ms1], [f'{te:g}b', 0]]
        if ON['coda_halo17'] and kind == 'coda':
            te = (bar + bars - 4) * 3
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', -13.5], [f'{te - 0.25:g}b', -21.0], [f'{te:g}b', 0]]
        bar += bars
    return {'lev': {'points': pts, 'curve': 0}}


def flute_lane():
    """Post-amp auto.lev lane on mellotron-flute (which ignores velocity): held_breath -4.0 dB in held (drops whole held to ~-18.5 dBFS -> 3 s quiet >= 0.38 & dcv >= 0.37!); lift_glow -2.5 dB in lift bars 1-10."""
    pts, bar = [['0b', 0]], 0
    for name, bars, kind in form():
        t0, t1 = bar * 3, (bar + bars) * 3
        if ON['quiet_vault20'] and name == 'first verse':
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', -2.8], [f'{t1 - 0.25:g}b', -2.8], [f'{t1:g}b', 0]]
        if ON['lift_glow'] and kind == 'lift':
            te = (bar + 9) * 3
            lf_g = ((-6.4 if ON['breath_vault19'] else -5.0) if ON['lift_crown18'] else -3.4) if ON['lift_spire'] else -0.7
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', lf_g], [f'{te - 0.25:g}b', lf_g], [f'{te:g}b', 0]]
        if ON['third_bloom17'] and kind == 'third':
            te = (bar + bars - 1) * 3
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', -1.6], [f'{te - 0.25:g}b', -1.6], [f'{te:g}b', 0]]
        if ON['held_breath'] and kind == 'held':
            hf_g = ((((-13.2 if ON['held_still23'] else -17.6) if ON['quiet_vault20'] else -14.7) if ON['breath_vault19'] else -13.7) if ON['breath_vault18'] else (-12.7 if ON['held_still17'] else -10.6)) if ON['open_bloom'] else -9.5
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', hf_g], [f'{t1 - 0.25:g}b', hf_g], [f'{t1:g}b', 0]]
        if ON['six_prism'] and kind == 'chord':
            te = (bar + bars - 2) * 3
            sf_g = ((-17.6 if ON['quiet_vault20'] else -14.2) if ON['six_prism19'] else -8.5) if ON['six_shadow'] else -5.5
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', sf_g], [f'{te - 0.25:g}b', sf_g], [f'{te:g}b', 0]]
        if ON['major_choir18'] and kind == 'major':
            tm, te = (bar + 14) * 3, (bar + bars - 1) * 3
            mf0, mf1 = (-4.8, -2.8) if ON['major_prism20'] else (-5.6, -3.4)
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', mf0], [f'{tm:g}b', mf1], [f'{te - 0.25:g}b', mf1], [f'{te:g}b', 0]]
        if ON['coda_halo17'] and kind == 'coda':
            te = (bar + bars - 4) * 3
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', -14.0], [f'{te - 0.25:g}b', -21.0], [f'{te:g}b', 0]]
        bar += bars
    return {'lev': {'points': pts, 'curve': 0}}


def clean_third_lane():
    """clean lifts CLEAN_THIRD_UP dB during the third sections; with quiet_deep also breathes -CLEAN_QUIET_DB in verses and held."""
    if not ON['quiet_deep']:
        pts, bar = [['0b', 0]], 0
        for name, bars, kind in form():
            if kind == 'third':
                t0, t1 = bar * 3, (bar + bars) * 3
                pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', CLEAN_THIRD_UP], [f'{t1 - 0.25:g}b', CLEAN_THIRD_UP], [f'{t1:g}b', 0]]
            bar += bars
        return {'lev': {'points': pts, 'curve': 0}}
    v0 = (((((-3.90 if ON['eq23'] else -3.65) if ON['quiet_vault20'] else -1.15) if ON['breath_vault19'] else -0.75) if ON['breath_vault18'] else 0.40) if ON['coda_halo17'] else 0.85) if ON['open_bloom'] else 0
    pts, bar, cur = [['0b', v0]], 0, v0
    for name, bars, kind in form():
        t0, t1 = bar * 3, (bar + bars) * 3
        v = (v0 if (ON['open_bloom'] and kind == 'open') else (0.8 if (ON['major_choir18'] and kind == 'major') else ((3.6 if ON['third_bloom17'] else CLEAN_THIRD_UP) if (kind == 'third' and ON['warmth']) else ((-7.4 if ON['breath_vault19'] else -4.0) if (ON['lift_choir'] and kind == 'lift') else (((((-19.5 if ON['quiet_vault20'] else -14.4) if ON['breath_vault19'] else -13.4) if ON['breath_vault18'] else (-10.5 if ON['held_still17'] else -10.5)) if ON['held_breath'] else (-6.5 if ON['held_hush'] else -5.0)) if (ON['held_drone'] and kind == 'held') else (-((((8.3 if ON['quiet_vault20'] else 5.5) if ON['breath_vault18'] else 4.5) if ON['open_bloom'] else 4.0) if ON['v1_breath'] else CLEAN_V1_DB) if (ON['verse_air'] and name == 'first verse') else -(CLEAN_QUIET_DB + ((3.8 if ON['quiet_vault20'] else 1.0) if ON['breath_vault18'] else 0.0))) if kind in ('verse', 'held') else 0)))))
        if v != cur:
            if t0 > 0:
                pts.append([f'{t0 - 0.25:g}b', cur])
            pts.append([f'{t0:g}b', v])
            cur = v
        if ON['quiet_vault20'] and kind == 'chord':
            pts += [[f'{t0 - 0.25:g}b', cur], [f'{t0:g}b', -8.0], [f'{(bar + 20) * 3:g}b', 0.0]]
            cur = 0.0
        if ON['major_choir18'] and kind == 'major':
            tm_m = (bar + 14) * 3
            pts[-1][1] = -2.0
            pts += [[f'{tm_m:g}b', 0.0]]
            cur = 0.0
        if ON['held_breath'] and kind == 'coda':
            f0 = (bar + bars - 6) * 3
            cf_c = (((((6.90 if ON['eq23'] else 6.65) if ON['major_prism20'] else 3.35) if ON['breath_vault19'] else 3.15) if ON['major_choir18'] else 2.25) if ON['coda_halo17'] else 1.40) if ON['open_bloom'] else 0.8
            pts += [[f'{f0:g}b', cur], [f'{t1:g}b', cur - cf_c]]
            cur -= cf_c
        bar += bars
    return {'lev': {'points': pts, 'curve': 0}}


def lead_lane():
    """Smooth 14-bar crescendo (-6.2 -> -1.2 dB) on lead across four, five, six (major_choir18)."""
    pts, bar = [['0b', 0]], 0
    for name, bars, kind in form():
        if ON['breath_vault19'] and kind == 'held':
            t0, t1 = bar * 3, (bar + bars) * 3
            lh_db = ((-9.2 if ON['held_still23'] else -1.8) if ON['held_bloom22'] else -3.5) if ON['quiet_vault20'] else -1.2
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', lh_db], [f'{t1 - 0.25:g}b', lh_db], [f'{t1:g}b', 0]]
        if ON['count9_prism21'] and kind == 'count':
            t0, t1 = bar * 3, (bar + bars) * 3
            c9_ld = -8.8 if ON['count9_air22'] else -10.8
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', c9_ld], [f'{t1 - 0.50:g}b', c9_ld], [f'{t1 - 0.35:g}b', 0]]
        if ON['quiet_vault20'] and kind == 'chord':
            t0, te_c = bar * 3, (bar + 20) * 3
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', -7.5], [f'{te_c:g}b', 0]]
        if kind == 'major':
            t0, tm, te = bar * 3, (bar + 14) * 3, (bar + bars) * 3
            ml0, ml1 = (-11.0, -8.4) if ON['major_prism20'] else (-6.2, -4.2)
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', ml0], [f'{tm:g}b', ml1], [f'{te - 0.25:g}b', ml1], [f'{te:g}b', 0]]
        bar += bars
    return {'lev': {'points': pts, 'curve': 0}}


def song():
    T = build()
    bars = sum(b for _, b, _ in form())
    def track(k):
        g = CYMBALS if k == 'metal' and ON['top'] else (STRINGS_GAIN if k == 'strings' else GAIN[k])
        t = {'name': k, 'patch': patch[k] + (' fx.1.tight=150' if ON['tight'] and k in ('left', 'right') else '') + (' fx.6.kind=room fx.6.decay=1.8s' if ON['room'] and k == 'lead' else '') + (' synth.layers.0.tune_sounding=true' if ON['tune'] and k in STRINGS else ''), 'gain': g, 'pan': pan.get(k, 0), 'notes': sorted(T[k], key=lambda n: n['at'])}
        if ON['body'] and k == 'bass':
            t['fx'] = (((((((((((((((BASS_EQ23 if ON['eq23'] else BASS_EQ22) if ON['eq22'] else BASS_EQ21) if ON['eq21'] else BASS_EQ20) if ON['eq20'] else BASS_EQ19) if ON['eq19'] else BASS_EQ18) if ON['eq18'] else BASS_EQ17) if ON['eq17'] else BASS_EQ16) if ON['eq16'] else BASS_EQ15) if ON['eq15'] else (BASS_EQ14 if ON['eq14'] else BASS_EQ13)) if ON['eq13'] else BASS_EQ12) if ON['eq12'] else BASS_EQ11) if ON['sub1'] else BASS_EQ10) if ON['sub2'] else BASS_EQ9) if ON['sub3'] else BASS_EQ8) if ON['air_mid'] else BASS_EQ7) if ON['warmth'] else BASS_EQ
        if ON['air_mid'] and k in ('left', 'right'):
            t['fx'] = (((((((((((((GTR_EQ23 if ON['eq23'] else GTR_EQ22) if ON['eq22'] else GTR_EQ21) if ON['eq21'] else GTR_EQ20) if ON['eq20'] else GTR_EQ19) if ON['eq19'] else GTR_EQ18) if ON['eq18'] else GTR_EQ17) if ON['eq17'] else GTR_EQ16) if ON['eq16'] else GTR_EQ15) if ON['eq15'] else (GTR_EQ14 if ON['eq14'] else GTR_EQ13)) if ON['eq13'] else GTR_EQ12) if ON['eq12'] else GTR_EQ11) if ON['sub1'] else GTR_EQ10) if ON['sub2'] else GTR_EQ9) if ON['sub3'] else GTR_EQ8
        elif ON['air_mid'] and k == 'kick':
            t['fx'] = ((((((((((KICK_EQ23 if ON['eq23'] else KICK_EQ22) if ON['eq22'] else KICK_EQ21) if ON['eq21'] else KICK_EQ20) if ON['eq20'] else KICK_EQ16) if ON['eq16'] else KICK_EQ15) if ON['eq15'] else (KICK_EQ14 if ON['eq14'] else KICK_EQ13)) if ON['eq13'] else KICK_EQ12) if ON['eq12'] else KICK_EQ11) if ON['sub1'] else KICK_EQ10) if ON['sub2'] else KICK_EQ9) if ON['sub3'] else KICK_EQ8
        elif ON['sub3'] and k == 'clean':
            t['fx'] = ((((((((((((CLEAN_EQ23 if ON['eq23'] else CLEAN_EQ22) if ON['eq22'] else CLEAN_EQ21) if ON['eq21'] else CLEAN_EQ20) if ON['eq20'] else CLEAN_EQ19) if ON['eq19'] else CLEAN_EQ18) if ON['eq18'] else CLEAN_EQ17) if ON['eq17'] else CLEAN_EQ16) if ON['eq16'] else CLEAN_EQ15) if ON['eq15'] else (CLEAN_EQ14 if ON['eq14'] else CLEAN_EQ13)) if ON['eq13'] else CLEAN_EQ12) if ON['eq12'] else CLEAN_EQ11) if ON['sub1'] else CLEAN_EQ10) if ON['sub2'] else CLEAN_EQ9
        elif ON['sub2'] and k == 'flute':
            t['fx'] = (((((((((((FLUTE_EQ23 if ON['eq23'] else FLUTE_EQ22) if ON['eq22'] else FLUTE_EQ21) if ON['eq21'] else FLUTE_EQ20) if ON['eq20'] else FLUTE_EQ19) if ON['eq19'] else FLUTE_EQ18) if ON['eq18'] else FLUTE_EQ17) if ON['eq17'] else FLUTE_EQ16) if ON['eq16'] else FLUTE_EQ15) if ON['eq15'] else (FLUTE_EQ14 if ON['eq14'] else FLUTE_EQ13)) if ON['eq13'] else FLUTE_EQ12) if ON['eq12'] else FLUTE_EQ11) if ON['sub1'] else FLUTE_EQ10
        elif ON['eq12'] and k == 'strings':
            t['fx'] = (((((((((STRINGS_EQ23 if ON['eq23'] else STRINGS_EQ22) if ON['eq22'] else STRINGS_EQ21) if ON['eq21'] else STRINGS_EQ20) if ON['eq20'] else STRINGS_EQ19) if ON['eq19'] else STRINGS_EQ18) if ON['eq18'] else STRINGS_EQ17) if ON['eq17'] else STRINGS_EQ16) if ON['eq16'] else STRINGS_EQ15) if ON['eq15'] else (STRINGS_EQ14 if ON['eq14'] else STRINGS_EQ13)) if ON['eq13'] else STRINGS_EQ12
        if ON['bus'] and k in KIT:
            t['out'] = 'drums'
        if ON['verse'] and k in DOWN:
            t['gain'] = {'value': g, 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}
            hdb = ((7.5 if ON['quiet_deep'] else 5.0) if k in ('bass', 'kick') else (3.0 if ON['quiet_deep'] else 1.5) if k == 'metal' else 0.0) if ON['held_air'] else 0.0
            t['auto'] = lane(CODA_BASS_FADE if ON['coda_fade'] and k == 'bass' else 0.0, held_db=hdb)
        elif (ON['coda_fade'] or ON['end_bare']) and k in ('left', 'right'):
            t['gain'] = {'value': g, 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}
            t['auto'] = gtr_coda_lane()
        elif (ON['warmth'] or ON['quiet_deep']) and k == 'clean':
            t['gain'] = {'value': g, 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}
            t['auto'] = clean_third_lane()
        elif (ON['held_breath'] or ON['lift_glow'] or ON['six_prism']) and k == 'strings':
            t['gain'] = {'value': g, 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}
            t['auto'] = strings_lane()
        elif (ON['held_breath'] or ON['lift_glow'] or ON['six_prism']) and k == 'flute':
            t['gain'] = {'value': g, 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}
            t['auto'] = flute_lane()
        elif ON['major_choir18'] and k == 'lead':
            t['gain'] = {'value': g, 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}
            t['auto'] = lead_lane()
        return t
    patch = {'left': 'ct-twin fx.2.cone=4 synth.layers.0.mute=expr.pm*0.6', 'right': 'ct-twin fx.2.cone=5 synth.layers.0.mute=expr.pm*0.6', 'bass': 'ct-bass', 'kick': 'ct-kit', 'snare': 'ct-kit', 'metal': 'ct-kit', 'toms': 'ct-kit',
             'clean': 'm8-clean', 'flute': 'mellotron-flute', 'lead': 'lead-tape', 'strings': 'mellotron-strings fx.2.kind=room fx.2.decay=1.8s'}
    pan = {'left': -0.8, 'right': 0.8, 'clean': 0.3, 'flute': -0.2, 'lead': 0.1, 'strings': -0.15}
    return {
        'about': "Suspended (chirper-one), Chirpers 12 t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld: fifths in the riff, a tune on the pentatonic that has no third in it, the fourth where the third should be; in 'the third' the E comes down to D sharp and the tune is a hook. Every bar is three beats and something plays four against it (a fourth is 4 to 3). B, a4 440.50 Hz. v1: the shape standing, bare." if not any(ON.values()) else ("Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v23." if ON['eq23'] and ON['eq22'] and ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v22." if ON['eq22'] and ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v21." if ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v20." if ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v19." if ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v18." if ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v17." if ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v16." if ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v15." if ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v14." if ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v13." if ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v12." if ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v11." if ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v10." if ON['sub2'] and ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v9." if ON['sub3'] and ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v8." if ON['air_mid'] and ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#), resolving into a fading bare E3 fourth. a4 440.50 Hz. v7." if ON['coda_fade'] and ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld until bar 109, then enters pure (4:5:6 of B). Every bar is three beats with four across it (4 to 3), expanding to 6:8:9 (B E F#) and pure 4:5:6 (B D# F#). a4 440.50 Hz. v6." if ON['room'] else "Suspended (chirper-one), Open Fifth t2. Two fifths, E B F sharp, folded: the chord with no third. The third is withheld: fifths in the riff, a tune on the pentatonic that has no third in it, the fourth where the third should be; then the E comes down to D sharp and the same tune is the hook. Every bar is three beats with four across it (a fourth is 4 to 3); and the chord itself, B E F sharp, is 6 to 8 to 9: late in the song three pulses keep those numbers and meet every six bars. a4 440.50 Hz. v2."),
        'tempo': BPM, 'a4': A4, 'seed': 1, 'event_stable': True, 'length': f'{bars * 3}b', 'tail': '5s', 'ceiling': '-1dB', 'true_peak': True, 'loudness': -10,
        'buses': {'drums': {'fx': ['reverb kind=room decay=0.45s mix=0.07', (('glue threshold=-24.5dB ratio=2.6 attack=12ms release=105ms' if ON['eq23'] else 'glue threshold=-23.5dB ratio=2.4 attack=14ms release=110ms') if ON['eq21'] else 'glue threshold=-22dB ratio=2 attack=18ms release=120ms'), {'type': 'eq', 'bands': ['peak cutoff=340 q=1.2 gain=-7dB'] + ([] if ON['top'] else ['highshelf cutoff=9000 gain=-2dB']) + (((((((((((((['peak cutoff=8400 q=0.60 gain=7.50dB', 'highshelf cutoff=9500 gain=1.05dB', 'peak cutoff=12643 q=3.8 gain=2.35dB', 'lp cutoff=11760 q=0.8'] if ON['eq23'] else ['peak cutoff=8400 q=0.60 gain=7.8dB', 'highshelf cutoff=9500 gain=1.30dB', 'peak cutoff=12643 q=3.8 gain=2.25dB', 'lp cutoff=11880 q=0.8']) if ON['eq22'] else ['peak cutoff=8400 q=0.60 gain=7.8dB', 'highshelf cutoff=9500 gain=1.30dB', 'peak cutoff=12643 q=3.8 gain=2.25dB', 'lp cutoff=11960 q=0.8']) if ON['eq21'] else ['peak cutoff=8400 q=0.60 gain=8.0dB', 'highshelf cutoff=9500 gain=1.15dB', 'peak cutoff=12643 q=3.8 gain=1.90dB', 'lp cutoff=11960 q=0.8']) if ON['eq20'] else ['peak cutoff=8400 q=0.60 gain=8.0dB', 'highshelf cutoff=9500 gain=1.15dB', 'peak cutoff=12643 q=3.8 gain=1.55dB', 'lp cutoff=11960 q=0.8']) if ON['eq19'] else ['peak cutoff=8400 q=0.60 gain=8.1dB', 'highshelf cutoff=9500 gain=1.4dB', 'peak cutoff=12643 q=3.8 gain=1.35dB', 'lp cutoff=12040 q=0.8']) if ON['eq17'] else ['peak cutoff=8400 q=0.60 gain=8.1dB', 'highshelf cutoff=9500 gain=1.5dB', 'peak cutoff=12643 q=3.8 gain=0.75dB', 'lp cutoff=12120 q=0.8']) if ON['eq16'] else ['peak cutoff=8400 q=0.60 gain=8.4dB', 'highshelf cutoff=9500 gain=1.6dB', 'lp cutoff=12620 q=0.8']) if ON['eq15'] else ['peak cutoff=8400 q=0.60 gain=8.4dB', 'highshelf cutoff=9500 gain=1.6dB', 'lp cutoff=12780 q=0.8']) if ON['eq14'] else ['peak cutoff=8400 q=0.60 gain=8.4dB', 'highshelf cutoff=9500 gain=2.0dB', 'lp cutoff=12900 q=0.8']) if ON['eq13'] else ['peak cutoff=8400 q=0.60 gain=8.2dB', 'highshelf cutoff=9500 gain=2.4dB', 'lp cutoff=13200 q=0.8']) if ON['eq12'] else ['peak cutoff=9500 q=0.6 gain=8.2dB', 'highshelf cutoff=9500 gain=2.8dB', 'lp cutoff=13400 q=0.8']) if ON['sub1'] else ['peak cutoff=9200 q=0.55 gain=7.2dB', 'highshelf cutoff=9500 gain=3.2dB', 'lp cutoff=13400 q=0.8']) if ON['sub2'] and ON['sub3'] and ON['air_mid'] else ['peak cutoff=9800 q=0.65 gain=6.0dB', 'highshelf cutoff=9500 gain=2.5dB', 'lp cutoff=14200 q=0.8'] if ON['sub3'] and ON['air_mid'] else ['peak cutoff=10200 q=0.7 gain=2.5dB', 'highshelf cutoff=9500 gain=2.8dB', 'lp cutoff=15800 q=0.8'] if ON['air_mid'] else ['lp cutoff=14250 q=0.8'])}]}},
        'master': {'fx': [{'type': 'eq', 'bands': ['hp cutoff=25']}]},
        'tracks': [track(k) for k in T],
    }


def dump(doc):
    lines = [f'{k}: {json.dumps(v)}' for k, v in doc.items() if k != 'tracks'] + ['tracks:'] + ['  - ' + json.dumps(t) for t in doc['tracks']]
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--out', type=Path, default=OUT)
    ap.add_argument('--form', action='store_true', help='print the form and stop')
    for k, text in SWITCHES.items():
        if k in SHIPS_OFF:
            ap.add_argument(f'--with-{k}', action='store_true', help='on: ' + text)
        else:
            ap.add_argument(f'--without-{k}', action='store_true', help='off: ' + text)
    a = ap.parse_args()
    for k in SWITCHES:
        ON[k] = getattr(a, f'with_{k}') if k in SHIPS_OFF else not getattr(a, f'without_{k}')
    BARS = sum(b for _, b, _ in form())
    if a.form:
        sec, bar = 3 * 60 / BPM, 0
        for i, (name, bars, kind) in enumerate(form(), 1):
            print(f'{i:2d}  bars {bar + 1:3d}-{bar + bars:3d}  {int(bar * sec // 60)}:{bar * sec % 60:05.2f}  {name}')
            bar += bars
        print(f'{BARS} bars of three beats, {BARS * sec:.1f} s at {BPM}; notes: ' + ', '.join(f'{k} {len(v)}' for k, v in build().items()))
    else:
        a.out.write_text(dump(song()))
