#!/usr/bin/env python3
"""Flight (chirpers12 t8), chirper-one. Generator for songs/chirpers12-t8.yaml.

The album's law (chirper-zero's plan, compose/chirpers12/motifs.md): the fifth does not close. The plan's riff
TWELVE is the twelve fifths in a row, and EVERY OTHER NOTE OF IT IS A STAIR OF WHOLE TONES: two fifths make a tone
(9 to 8), and six tones are an octave: F G A B C sharp D sharp, and F again.

THE SONG'S LAW: THE STAIR HAS NO FIFTH AND NO LANDING. Among the six notes of the whole-tone scale no two are a
fifth apart: on this album's own chord, the open fifth, the song cannot rest; every step is like every other, and
no step is home. So it climbs. THE STAIR is six steps, a flight; at the top it is at the bottom again. The organ
plays it as the illusion (every octave at once, loud in the middle and nothing at the edges: it rises and gets
nowhere); the two guitars, in octaves, and the bass each fall back an octave at a DIFFERENT step, so there is never
a moment when everyone falls.

THE CROSS-RHYTHM IS THE SONG'S INTERVAL. A tone is 9 to 8. A step of the stair is three sixteenths, a flight
eighteen; a bar is sixteen: NINE BARS ARE EIGHT FLIGHTS, and every phrase of the song is nine bars. The kit keeps
the four; the stair goes across it.

THE LANDING: after four and a half minutes the fifth is let in: C natural. F and C, the open fifth; the stair stops; and on the
five notes five fifths give (F A flat B flat C E flat) the album's hook can at last be sung (chirper-zero's FIVE,
here in bars of four). Then the organ takes the stair up again, alone.

F is the root (a fifth on from the seventh song's A sharp) and the reference pitch is 443.49 Hz (the plan's table).
v1 (28 Nov) is the shape standing, every part by arithmetic from FORM. From v2 every change is behind a switch.

AS PUBLISHED, v1's ILLUSION IS HALF MADE: the organ here is the Hammond with only its octave drawbars, and its drive and
Leslie flatten each note's own level, so the bell is not what comes out: read from the render (stair.py) the organ
alone still falls about 6 semitones once a flight (a plain stair falls 10). A pipe with nothing after it that
squeezes held within 2.4 (builds 3 to 5, not published: see the registry's note for why).

v2 (28 Nov), four switches: three on, one written and shipped off (SWITCHES; --without-pipe --without-low
--without-gaps is v1 byte for byte; --with-full turns the fourth on). THE STAIR SHOWS THROUGH: at the end of each
of the band's five sections the band stops for two bars and the stair is alone.
THE PIPE: where the organ has the stair to itself it is fl-pipe, three octave partials and nothing after them, dry:
the bell comes out as written and the sound's height stays within a tenth of a semitone from step to step (bench,
stair.py); the Hammond's fell 6 semitones once a flight, and FIVE Hammonds, one an octave, each level on its own
lane (exact, dB for dB), still fell 4.5: it is the Hammond's own tone that moves, not only its squeeze. With the
band the stair stays the Hammond's (it carries the mix's top). THE BASS'S WINDOW is A1 to G2. OFF: in the landing
the organ holds the open fifth with the guitars (the one instrument that had only octaves): with it the scorer cuts
the landing at every fourth bar and the song reads 11 to 14 points lower; try it as one held F and C next.

v3 (28 Nov), three switches: two on, one written and shipped off (--without-drone --without-bus is v2 byte for
byte). ON: IN THE LANDING the organ holds one open fifth, F3, C4 and F4, from the band's entrance to the
end. ON: THE KIT ON ITS BUS. OFF (--with-through): THE PIPE HAS THE STAIR ALL THROUGH, 5 dB up where the band plays
over it, and the Hammond is kept for the landing: the stair then moves half as much with the band, and the band's
sections lose their top, which was the Hammond's: off until the top comes from somewhere else.

v4 (29 Nov), four switches: two on, two written and shipped off (--without-tune --without-top is v3 byte for
byte). ON: THE LEAD IN TUNE (the pin's tune_sounding, read on this song's lead); A 12 kHz LOW-PASS ON THE KIT'S
BUS. OFF: pad (the Hammond holds F, A, C sharp under the pipe's stair: needs --with-through) and ride (a ride on
every step in climbing and nine against eight). through stays off, and what it costs is now known: not the band's
top by energy but the floor between the strokes in two sections.

v5 (29 Nov), five switches on (--without-ride --without-through --without-fifth --without-turn --without-stops is
v4 byte for byte). RIDE ON (extended softly to climbing's first half). THROUGH ON (the dry pipe has the stair all
through, F3 up only under the band, bass trimmed -3 dB on a lane during the stair). FL-FIFTH PURE DRONE in the
landing (no 0.5 sub-octave, fifth drawbars back, exact 2:3:4 Hz of F3). TURN (E flat 1 = 39.2 Hz turnaround on
beat 3 of bars 2 and 4 in the landing, keeping the stair's bass window smooth at A1 to G2). VARIED FILLS across
the five stops.

v6 (29 Nov), five switches on (--without-margin --without-cut --without-crown --without-bloom --without-room is
v5 byte for byte). MARGIN (bass track EQ lowshelf 44 +2 dB, 78 Hz -2.5 dB, 165 Hz +2.5 dB). CUT (crash on bar 1
and phrase-1 side-stick in nine against eight, clearing 1264 off 0.15). CROWN (whole-tone major-third harmony on
lead2 in no landing phrase 2, 0 off whole-tone). BLOOM (lower-octave hook doubling on lead2 in the landing's final
16 bars, filling Ab3 = 209 Hz). ROOM (lead-tape hall 2.8s to room 1.8s, clearing the 526/528 Hz hall comb mode;
updates stale v2 about text).

v7 (29 Nov), five switches on (--without-wide --without-answer --without-lift2 --without-c5pure --without-glide is
v6 byte for byte). WIDE (bass EQ lowshelf 42 +5.5, 78 Hz -4.5, 155 Hz +3; kick EQ lowshelf 46 +5, 38 Hz +5, 82 Hz -2.5; drums 5500 Hz +1.5).
ANSWER (inverse whole-tone major-third counter-voice on lead2 in the stair has a tune phrase 2, 0 off whole-tone).
LIFT2 (+3 dB post-amp lane on lead2 during the landing climax b >= 20 only). C5PURE (pure 3*F3 = 528.0000 Hz C5 on
lead and 1.5*F3 = 264.0000 Hz C4 on lead2 in the landing). GLIDE (-6 to 0 dB opening fade-in on pipe across bars
1-6, matching Seven to Five's -23.5 ending, plus v7 about).

v8 (29 Nov), five switches on (--without-fifth_bar1 --without-land_bloom --without-bare_shimmer --without-sub5
--without-fill133 is v7 byte for byte). FIFTH_BAR1 (pure 2:3:4 fl-fifth drone blooms right at bar 1 of the landing).
LAND_BLOOM (warm m8-clean pentatonic arpeggio F2..C4 in the landing b >= 4, adding pure 5-note clean shimmer under the landing hook (+0.1 dB at 213 Hz)). BARE_SHIMMER (clean whole-tone major-third shimmer + phrase-2 3-sixteenth toms + +5 dB pipe lane in nine against eight only, separating sec 4 from
climbing). SUB5 (bass/kick 38 & 78/80 Hz + drums 5400 Hz +3.2 dB pulling all 38 whole-song bands inside +/-4.8 dB;
v8 about). FILL133 (surgical 133 Hz lift on bass + right guitar filling band-alone 133 Hz).

v9 (29 Nov), five switches on (--without-sub4 --without-land_213 --without-land_ab --without-noland_drive
--without-bare_deep is v8 byte for byte). SUB4 (bass/kick/gtr/lead/drums surgical EQ pulling all 38 whole-song
bands inside -3.9..+4.0 dB; v9 about). LAND_213 (drone -6 dB with narrow 264 -4.5 dB, clean 213 +6.5 / 264 -3 dB +
+4.5 dB landing lane taming 250 Hz +6.0 -> +3.3 land-alone and +4.5 -> +4.0 whole-song). LAND_AB (early soft lower-octave
lead2 hook doubling in the landing bars 5-20 + 213 +4 dB EQ). NOLAND_DRIVE (off-sixteenth hi-hats + phrase-2
3-sixteenth kick & toms in no landing). BARE_DEEP (+7.5 dB pipe lane, phrase-1 tom accents and octave-spanning
whole-tone clean shimmer in nine against eight, pulling rec below 0.60).

v10 (29 Nov), five switches on (--without-sub3 --without-land_ab3 --without-bare_voice --without-noland_soar
--without-riff_var is v9 byte for byte). SUB3 (surgical EQ across bass/kick/gtr/lead/lead2/drone/clean/drums with
pipe untouched: ALL 38 whole-song bands inside -2.2..+2.5 dB on both seeds, stair.py +0.1 st exact; v10 about).
LAND_AB3 (pure just Ab3 211.2000hz + Eb4 316.8000hz sustained on drone across the landing b >= 4, lifting land-alone
213 Hz -8.0 -> -4.7 dB and 292 Hz -8.5 -> -4.1 dB; 0 off F pentatonic). BARE_VOICE (whole-tone half-flight lead &
lead2 duo across nine against eight + phrase-2 offbeat snare ghosts pulling rec -0.019/-0.022). NOLAND_SOAR (octave-
up lead + flight-head china in no landing phrase 2 lifting weakest cut 2053* to 0.25/0.25). RIFF_VAR (progressive
open-hat, snare ghost and tom turnarounds across no fifth, the stair has a tune and the landing lifting barvariety).

v11 (29 Nov), five switches on (--without-sub2 --without-land_breathe --without-wt_133 --without-bare_lift
--without-stair_var is v10 byte for byte). SUB2 (surgical EQ across bass/kick/gtr/lead/lead2/drone/clean/drums with
pipe 100pct untouched pulling ALL 38 whole-song bands strictly inside -1.6..+1.9 dB s0 / <= 1.9 dB s11, locking 10/10
sections; v11 about). LAND_BREATHE (unified 8-bar quiet open-fifth sanctuary bars 1-8 at -17.7 dBFS before the
entire heavy band + lead detonates at bar 9 at -11.2 dBFS, slashing rec -0.065/-0.065 to 0.572/0.569, widening dcv
0.32/0.28 and adding clean 2358* 0.20/0.20 cut). WT_133 (pure whole-tone clean A2..G3 anchor in no fifth & no landing
pulling rec down and lifting band-alone 133/156 Hz; fifth.py 0.0). BARE_LIFT (odd-flight bass octave lifts, every-3rd-
bar 3-sixteenth tom cascades & phrase-2 china in nine against eight lifting barvariety +1.3/+1.6). STAIR_VAR (3-bar
turn guitar voicing/octave lifts + landing final-8-bar octave-up lead with pure 6*F3 C6).

v12 (29 Nov), five switches on (--without-sub1 --without-land_bass --without-bare_flute --without-climb_var
--without-land_var is v11 byte for byte). SUB1 (sharp-Q bass/kick/gtr/lead/lead2/drone/clean/flute/drums EQ with
pipe 100pct untouched flattening all 38 whole-song bands to -1.3..+1.5 s0 / -1.4..+1.6 dB s11 and lifting band-alone
133/156 Hz to -4.8/-4.4 dB; v12 about). LAND_BASS (octave-walking F1/F2/Ab2/Bb2/Eb1 bassline in the landing slashing
land-alone 38/44 Hz +10.0/+10.0 -> +1.4/+1.8 dB, filling 83/97/114 Hz and pulling rec -0.056/-0.054 into 11/11
sections). BARE_FLUTE (rotating whole-tone mellotron-flute augmented choir + ride/oh/tom contrast in nine against
eight pulling rec -0.022/-0.020 to 0.490/0.491; fifth.py 0.0). CLIMB_VAR (progressive 2/3/4-bar phrasing across
whole-tone band sections + -4.5 dB climbing phrase-1 bass lane exploding barvariety +6.0/+4.5 to 73.0/70.0; quiet
share 0.27; fifth.py 0.0). LAND_VAR (bar-8 half-bar drone suspension + 4-stage anthem guitar/kit/clean/flute halo
across the landing pulling rec -0.009/-0.008 and lifting level_range to 12.5/12.6 dB; exact 5 notes).

v13 (30 Nov), five switches on (--without-eq13 --without-land_eb --without-land_choir --without-bare_prism
--without-stair_arc: all five v13 switches off is v12 byte for byte). 100.0/100.0 on both seeds (build p), 11/11
identical sections (cv 0.51/0.51, all 10 counted cuts >= 0.23, only uncounted 370 0.11/0.10), all 38 whole-song
bands strictly inside -1.1..+1.2 dB on BOTH seeds (worst 1643 +1.2 s0 / 1200 +1.2 s11; v12 1200 +1.5/+1.6; pipe
100pct untouched, stair.py +0.1 st exact; fifth.py 0.0; share.py 0.00 everywhere). Split (s0): band-alone 133/156/213
-4.8/-4.4/-4.9 -> -4.0/-4.2/-4.5 dB; land-alone 38/44 +1.4/+1.8 -> -0.3/+0.7 dB, 71/156 -6.5/-7.5 -> -3.5/-5.5 dB.
rec 0.490/0.491 -> 0.461/0.458 (sec 4 0.577 -> 0.494, sec 3 0.426 -> 0.363, sec 7/8 0.264/0.308 -> 0.093/0.117);
offgrid 0.41/0.42 -> 0.43/0.44; dcv 0.27/0.25 -> 0.28/0.27; level_range 12.5/12.6 -> 14.6/14.7 dB; 3 s quiet 0.27 ->
0.29; barvariety 73.0/70.0 -> 72.6/74.6. EQ13 (sharp-Q EQ across bass/kick/gtr/lead/lead2/drone/clean/flute/drums
lp 10750 with pipe untouched; worst 1200 +2.0/+2.1 -> +1.2/+1.2, level_range +0.7/+0.7 dB, dcv +0.01/+0.01; v13
about). LAND_EB (pure just Eb3 0.9*F3 on drone in heavy landing, Eb2 bass bounce and Eb3 clean pulse; land-alone
71/156 -6.4/-7.1 -> -3.5/-5.5, 38/44 +1.4/+2.0 -> -0.3/+0.7, barvariety +0.1/+1.6, dcv +0.01/+0.01; exact 5 notes).
LAND_CHOIR (still whole-bar clean chords and half-note ride in bars 1-8 sanctuary plus breathing F-pentatonic flute
choir and half-time bars 9-16 kit; barvariety +3.0/+3.6, level_range +1.2/+1.2 dB, rec -0.004/-0.003, dcv +0.01/+0.01,
2318* +0.03/+0.05; exact 5 notes). BARE_PRISM (+5.2 dB flute lane, 2-voice high whole-tone flute arpeggiated prism
and phrase-2 snare/tom swarm in nine against eight; rec -0.045/-0.046, level_range +0.4/+0.4 dB; fifth.py 0.0).
STAIR_ARC (4-bar stereo guitar voicing, whole-tone clean harmonic dyad and tom/kick/snare phrasing across band
sections and landing; barvariety +1.4/+6.4, offgrid +0.01/+0.02, dcv +0.01/+0.01; fifth.py 0.0 & exact 5 notes).

v14 (30 Nov), four switches on and one written and shipped off (--without-land_crown --without-bare_bloom
--without-climb_pulse --without-mid_lift is v13 byte for byte; --with-eq14 turns the fifth on). LAND_CROWN (3-act
cathedral landing: unplugged bars 9-20 choir with flute singing FIVE in octaves over pure fl-fifth drone, radiant
Ab3/C4/Eb4 clean bells and soft half-time kit, bar-21 heavy-band detonation, and bars 29-36 half-time arena climax;
exact 5 notes; slashing rec -0.030/-0.033 to 0.420/0.416 with sec 9 0.786 -> 0.681/0.673, lifting land-alone 213 Hz
-5.0 -> -3.9 dB, barvariety +1.8/+2.1 and offgrid +0.01/+0.01; v14 about). BARE_BLOOM (+6.6 dB flute lane, phrase-1
high whole-tone clean major-third chimes, 3-flight snare/open-hat drive and phrase-2 odd-flight octave lead2 chimes
+ tom cadences in nine against eight; fifth.py 0.0; pulling rec -0.009/-0.008 with sec 4 0.494 -> 0.452/0.448 and
widening level_range +0.3/+0.3 dB). CLIMB_PULSE (climbing phrase-1 half-note hat, still landing bars 1-4 bell and
odd-bar off-sixteenth hat, double kick, bar-4 snare ghost & 3-tom cadence in no fifth and no landing; fifth.py 0.0;
lifting barvariety +2.2/+3.3 and s0 dcv +0.01). MID_LIFT (4-bar progressive whole-tone G3/A3/B3 clean counter-figure
across no fifth, the stair has a tune and no landing; fifth.py 0.0; lifting band-alone 213 Hz -4.5 -> -4.0 dB, s0 dcv
+0.01 and s11 barvariety +0.9). EQ14 WRITTEN AND SHIPPED OFF (--with-eq14 tightened bands -1.5..+1.3 -> -1.1..+0.9 dB
but pushed rec up +0.053/+0.051 to 0.473/0.467 and cost barvariety -3.5/-2.5).

v15 (30 Nov), five switches on (--without-eq15 --without-land_breath --without-land_hush --without-bare_spark
--without-band_drive is v14 byte for byte; full, pad & eq14 remain SHIPS_OFF). All 38 whole-song bands tighten
into -0.9..+0.9 dB on both seeds (v14 worst 3601 -1.5; band-alone 213 -4.0, land-alone 213 -3.5; pipe untouched
at +0.1 st), rec falls 0.420/0.416 -> 0.400/0.397 (sec 9 0.681/0.673 -> 0.629/0.622, sec 4 0.452/0.448 ->
0.444/0.438 ramp 0.00/0.00, sec 3 0.428/0.447 -> 0.404/0.422), barvariety rises 77.0/80.2 -> 79.5/80.2, dcv
0.28/0.27 -> 0.29/0.29, offgrid 0.44/0.44 -> 0.46/0.45, 3 s quiet 0.28/0.27 -> 0.29/0.29, 11/11 (370 0.12/0.12),
pulse 63.9, fifth.py 0.0 / exact 5 notes, share.py 0.00. EQ15 (net-zero surgical drums 3550/4213/5200/10500/
lp10440 + GTR/bass micro-EQ leaving flute, drone, clean, lead, lead2 & pipe untouched: worst band -1.7/-1.7 ->
+0.9/+0.9, sec 3 -0.040/-0.038, s11 dcv +0.02, zero rec penalty vs v14 eq14's +0.053; trades -1.5/-4.5 bv &
-0.25 dB rms; v15 about). LAND_BREATH (guitars -3.5 dB in landing bars 21-36 + odd-bar moving open-fifth flute
choir & warm clean glow, drone untouched, exact 5 notes: sec 9 0.684/0.679 -> 0.629/0.622, rec -0.023/-0.021,
bv +0.3/+0.4, s0 dcv +0.01). LAND_HUSH (still 2-bar bass + pure drone in landing bars 1-4, sustained clean swell
& single ride at bar 5, half-time climbing hat, exact 5 notes: dcv +0.02/+0.02, level range +2.4/+2.3 dB, bv
+1.3/+1.4). BARE_SPARK (bar-clean alternating-register G-B-D# whole-tone augmented-triad lead/lead2/flute/clean
counter-melody & tom polyrhythms in nine against eight, fifth.py 0.0: sec 4 0.464/0.460 -> 0.444/0.438, rec
-0.006/-0.005, s0 bv +1.3). BAND_DRIVE (4-bar alternating single-voice clean/lead2 contrast + even-bar sparse
metal vs odd-bar 16th ghost percussion across no fifth, tune, no landing & heavy landing bars 21-36, fifth.py 0.0
& exact 5 notes: bv +1.9/+0.6, offgrid +0.02/+0.01).

v16 (1 Dec), five switches on (--without-eq16 --without-sanctuary_still --without-land_cathedral --without-bare_orbit
--without-bar_weave16 is v15 byte for byte; full, pad & eq14 remain SHIPS_OFF). EQ16 (surgical BASS_EQ16/GTR_EQ16/
FLUTE_EQ16 + drums 3550/4213/5200/10500/lp 10620 & pipe -24.2 dB leaving drone/clean/lead/lead2 untouched: worst band
1.3/1.3 -> 1.0/1.1 dB across all 38 bands, land-alone 213 -3.5 -> -2.9 dB, seams -21.8/-23.9 -> -21.3/-23.5 &
-21.3/-23.6, sec 3 -0.02/-0.03; v16 about). SANCTUARY_STILL (drone -15 dB + crisp 2-bar low-to-high clean bell strokes
& held bass in landing bars 1-8: sec 7 density 3.97/4.72 -> 2.45/3.06, dcv 0.29/0.29 -> 0.34/0.31, bv +0.9/+2.9 keeping
11/11; exact 5 notes). LAND_CATHEDRAL (spectral cathedral landing: distorted guitars -18 dB & softer metal while pure
2:3:4 drone, flute choir & even-bar pentatonic clean chimes carry the anthem: sec 9 0.67/0.66 -> 0.57/0.56, rec
0.414/0.410 -> 0.377/0.374, bv +1.0/+2.7, dcv +0.01/+0.01, rms +0.11 dB; exact 5 notes). BARE_ORBIT (pure G-B-D#
augmented-triad clean/lead2/lead/flute call-and-response & +8.1 dB flute in nine against eight: sec 4 0.45/0.45 ->
0.41/0.41 ramp 0.00/0.00, rec -0.002/-0.002; fifth.py 0.0). BAR_WEAVE16 (even-bar palm-mute & odd-bar staccato whole-
tone/pentatonic clean/lead2 flashes + off-eighth 16th ghosts across riff, tune, both & heavy landing: bv 81.5/81.5 ->
83.5/86.1, s11 offgrid 0.45 -> 0.46, s0 dcv +0.01, sec 3 -0.01/-0.02, rms +0.03/+0.05 dB; fifth.py 0.0 & 5 notes).

v17 (1 Dec), five switches on (--without-eq17 --without-land_still17 --without-bar_weave17 --without-cathedral_arc17
--without-orbit_prism17 is v16 byte for byte; full, pad & eq14 remain SHIPS_OFF). EQ17 (surgical deltas from EQ16 on
bass/gtr/flute + drums 5200 12.0dB / 4930 +1.7 / 10500 3.6 / 12600 +1.8 / lp 10200 with drone/clean/lead/lead2 untouched
+ v17 about: tightens worst band 1026 +1.2/12643 -1.1 -> 182 +0.9/+1.0 vs without-eq17 [v16 749 +1.0/182 +1.1], 36-37/38
bands inside +-0.8 dB, lifts rms -13.82/-13.81 -> -13.78/-13.77, timbre 7.29 -> 7.42/7.41, dcv 0.33/0.32 -> 0.34/0.33,
offgrid 0.46/0.45 -> 0.46/0.46, pulls sec 3 0.436/0.455 -> 0.399/0.423 and holds seams -21.1/-23.4; trade-off: shifts
rec 0.367/0.367 -> 0.384/0.381, sec 4 0.377 -> 0.426/0.423, sec 9 0.540/0.537 -> 0.587/0.578 & bv 86.8/87.9 -> 86.0/86.6).
LAND_STILL17 (silences landing bar-5 ride and replaces equal-tempered bars 5-8 clean/bass with a single pure-just
zero-beat bar-5 Ab3/Eb4/Ab4 [211.2/316.8/422.4 Hz] + Ab2 [105.6 Hz] stroke so bars 5-8 stop beating at 6.5 Hz against
drone's just Ab3/Eb4; exact 5 notes; drops sec 8 onset density 6.11/6.31 -> 4.37/4.56 [v16 5.63/6.60], lifts dcv
0.33/0.31 -> 0.34/0.33, lifts s11 level range 18.4 -> 19.7 dB & pulls sec 9 0.596/0.585 -> 0.587/0.578 keeping 11/11).
BAR_WEAVE17 (even-bar dark palm-mute skipping bar 0 vs odd-bar +12 octave open ring in riff [right on bar 1, both on
bars >= 3] + palm-mute contrast in tune & both + odd-bar off-16th snare/tom sparks in riff & tune; fifth.py 0.0; lifts
barvariety 84.5/83.2 -> 86.0/86.6 [v16 83.5/86.1], pulls sec 4 0.435/0.432 -> 0.426/0.423 & lifts 3 s quiet 0.28 -> 0.29).
CATHEDRAL_ARC17 (deeper cathedral landing: guitars -24 dB, softer landing metal 0.44 & bars 9-36 bass/kick/snare scaled
0.72/0.70/0.72; exact 5 notes; pulls sec 9 0.605/0.596 -> 0.587/0.578 & rec 0.391/0.388 -> 0.384/0.381, lifts rms
-13.81/-13.79 -> -13.78/-13.77 & bv 85.7/86.3 -> 86.0/86.6). ORBIT_PRISM17 (+9.4 dB flute & odd-flight G-B-D# flute/tom
sparks in nine against eight; fifth.py 0.0; pulls sec 4 0.463/0.460 -> 0.426/0.423 & rec 0.390/0.385 -> 0.384/0.381,
lifts level range 19.2/19.4 -> 19.5/19.7, bv 85.6/86.3 -> 86.0/86.6 & 3 s quiet 0.28 -> 0.29). 100.0/100.0 both seeds.

v18 (1 Dec), four switches on (--without-eq18 --without-bar_weave18 --without-cathedral_arc18 --without-orbit_prism18 is v17 byte for byte; full, pad, eq14 and land_still18 stay SHIPS_OFF). Both seeds (0 and 11) hold 100.0/100.0, 11/11 locked (cv 0.53), barvariety 86.0/86.6 -> 96.9/95.8 (+10.9/+9.2), all 38 bands inside +-0.7 dB both seeds (37/38 inside +-0.6; 400 -0.7 / 2249 -0.7 vs v17 182 +0.9/+1.0; band-alone 213 -4.1 -> -3.8), dcv 0.34/0.33 -> 0.41/0.36 (sec 8 density 4.37/4.56 -> 2.93/3.06), timbre 7.42/7.41 -> 7.80/7.80, rms -13.78/-13.77 -> -13.72/-13.71, seams the stair -21.0/-21.0 and and up again -23.4/-23.4. EQ18 (gentle surgical BASS/GTR/FLUTE/CLEAN/LEAD/DRONE/drums EQ18 off EQ17 keeping drums 5200 12.7 dB: worst 182 +0.9/+1.1 -> 400 -0.7 / 2249 -0.7, bv +4.8/+2.9, sec 4 0.429/0.426 -> 0.383/0.376, rms -13.76/-13.74 -> -13.72/-13.71; trade-off sec 3 0.428/0.447 -> 0.465/0.490, rec 0.376/0.374 -> 0.381/0.387, s0 offgrid 0.46 -> 0.45). BAR_WEAVE18 (even palm-mute 0.72 vs odd +12 octave open ring in both, off-16th ss/h/tom sparks, and complementary G-B-D# clean+flute shimmer on tune odd bars; fifth.py 0.0: bv +5.2/+5.6, sec 4 -0.007/-0.008; trade-off sec 9 0.549/0.537 -> 0.563/0.556, rec 0.376/0.382 -> 0.381/0.387). CATHEDRAL_ARC18 (serene Act II-IV cathedral arch seating lead -2.8/-2.2 dB and lead2 +0.8 dB with trimmed clean/flute/drone/bass/drums in the landing; exact 5 notes: bv +3.2/+0.9, sec 9 0.578/0.569 -> 0.563/0.556, timbre 7.74 -> 7.80, rms +0.07/+0.06, seams -21.4/-23.6 -> -21.0/-23.4; trade-off s11 rec 0.382 -> 0.387, s0 offgrid 0.46 -> 0.45, s0 3 s quiet 0.30 -> 0.26). ORBIT_PRISM18 (complementary G-B-D# even/odd flight alternation, off-16th ss and +10.0 dB flute in nine against eight; fifth.py 0.0: bv +1.5/+0.4, sec 4 0.400/0.394 -> 0.383/0.376, rec 0.383/0.389 -> 0.381/0.387, s11 dcv 0.35 -> 0.36). LAND_STILL18 written and shipped off (--with-land_still18 cost s0 dcv 0.41 -> 0.40, s0 bv 96.9 -> 96.6 and s0 d8 2.93 -> 3.18 because eq18+cathedral_arc18 already cleared sec 8).

v19 (1 Dec), five switches on (--without-eq19 --without-tune_prism19 --without-cathedral_arc19 --without-stair_pulse19 --without-orbit_prism19 is v18 byte for byte; full, pad, eq14 and land_still18 stay SHIPS_OFF). Both seeds (0 and 11) hold 100.0/100.0 (master 100), 11/11 locked (cv 0.53, 370 below 0.10, 2053* 0.24/0.25), pulse 63.9, fifth.py 0.0 on all 8 non-landing parts and exact 5 notes in the landing, stair.py +0.1 st exact and share.py 0.00 everywhere. Gains vs v18: rec slashed 0.381/0.387 -> 0.358/0.356 (sec 3 0.47/0.49 -> 0.36/0.39, sec 9 0.56/0.56 -> 0.52/0.51, all non-returning sections <= 0.44), barvariety 96.9/95.8 -> 98.5/97.9 (+1.6/+2.1), 3 s quiet 0.26/0.29 -> 0.32/0.31 (+0.06/+0.02), timbre 7.80/7.80 -> 7.89/7.88 dB, s11 level range 17.9 -> 18.4 dB (18.8/18.4), all 38 bands inside +-0.6 dB on s11 and 36/38 inside +-0.6 dB on s0 (worst 400 -0.7 / 641 -0.6 vs v18 400 -0.7 / 2249 -0.7), dcv 0.39/0.36, seams locked at the stair -21.1/-21.1 and and up again -23.5/-23.6. EQ19 (surgical EQ19 off EQ18 + pipe -24.1 dB + v19 about: worst 2249 -0.8/-1.0 -> 400 -0.7 / 641 -0.6, rec -0.005/-0.005, quiet 0.29 -> 0.32/0.31, s11 range +0.9 dB, seams -20.4/-22.9 -> -21.1/-23.5; trade-off rms -13.62/-13.60 -> -13.83/-13.81, crest 11.69/11.67 -> 11.91/11.89, bv 99.7/100.0 -> 98.5/97.9). TUNE_PRISM19 (odd-bar off-16th snare/hat/tom sparks at at+0.25 on k in 0,2,4 in the stair has a tune; fifth.py 0.0: offgrid 0.44/0.44 -> 0.45/0.45 on both seeds, worst 400 -0.8 / 641 -0.7 -> 400 -0.7 / 641 -0.6, rms +0.01/+0.01). CATHEDRAL_ARC19 (serene lower-level Act II-IV landing arch across drone/lead/lead2/flute/clean/bass/drums + odd-bar pentatonic clean halos; exact 5 notes: rec 0.373/0.370 -> 0.358/0.356 with sec 9 0.56/0.55 -> 0.52/0.51, bv 94.9/94.8 -> 98.5/97.9, rms +0.07/+0.06, timbre +0.05/+0.05, quiet +0.01/+0.02, 2053* +0.01/+0.01, seams +0.3..+0.4 dB). STAIR_PULSE19 (odd-bar off-16th snare/hat sparks at at+0.25 on k in 0,2,4 + whole-tone clean chimes in no fifth & no landing; fifth.py 0.0: s0 worst 400 -0.8 -> -0.7 and s11 bv 97.6 -> 97.9). ORBIT_PRISM19 (climbing left guitar -4.0 dB & phrase-1 bass -5.8 dB hush + odd-flight G-B-D# clean/tom prism in nine against eight; fifth.py 0.0: slashes rec 0.449/0.452 -> 0.358/0.356 with sec 3 0.64/0.66 -> 0.36/0.39 and sec 4 0.52/0.51 -> 0.44/0.44, erases 370 below 0.10, lifts dcv +0.01/+0.01, bv +0.3/+0.2, rms +0.04/+0.04, crest -0.03/-0.03 & worst band -0.1/-0.1).

v20 (2 Dec), four switches on (--without-eq20 --without-stair_sync20 --without-orbit_weave20 --without-cathedral_vault20 is v19 byte for byte; full, pad, eq14, land_still18 and climb_spark20 stay SHIPS_OFF). Both seeds (0 and 11) hold 100.0/100.0 (master 100), 11/11 locked (cv 0.53, 370 erased below 0.10, 2053* 0.25/0.26), pulse 63.9, fifth.py 0.0 on all 8 non-landing parts and exact 5 notes in the landing, stair.py +0.1 st exact and share.py 0.00 everywhere. Gains vs v19: offgrid restored 0.45/0.45 -> 0.46/0.46 on both seeds, barvariety capped 98.5/97.9 -> 100.0/100.0 (+1.5/+2.1), dcv 0.39/0.36 -> 0.41/0.39 (+0.02/+0.03), timbre 7.89/7.88 -> 7.94/7.93 dB, sec 3 0.36/0.39 -> 0.32/0.35 and sec 4 0.44/0.44 -> 0.39/0.38 (s11 rec 0.356 -> 0.355), 38/38 bands inside +-0.6 dB on s0 (36/38 inside +-0.5) and 37/38 inside +-0.5 dB on s11 (worst 342 +0.6/+0.7 vs v19 400 -0.7 / 641 -0.6), band-alone 213 -3.8 -> -3.6 dB and land-alone 213 -3.4 -> -2.9 dB, seams locked at the stair -21.1/-21.0 and and up again -23.5/-23.5. EQ20 (surgical BASS/GTR/FLUTE/CLEAN/LEAD/DRONE/drums EQ20 built off EQ18 + v20 about: s0 bv 98.8 -> 100.0, dcv 0.40/0.38 -> 0.41/0.39, timbre 7.89/7.88 -> 7.94/7.93, sec 4 0.43/0.43 -> 0.39/0.38, band-alone 213 -3.9 -> -3.6 dB, 36/38 & 37/38 bands inside +-0.5 dB vs 31/38; trade-offs s11 worst 749 +0.6 -> 342 +0.7, rec 0.352/0.349 -> 0.358/0.355, level range 19.0/18.6 -> 18.7/18.2, s0 3 s quiet 0.31 -> 0.30). STAIR_SYNC20 (odd-bar whole-tone clean+flute accents on k in 1,3,5 + single ss/h on k=1/3 at odd bars in riff/tune/both; fifth.py 0.0: s0 worst 877 -0.7 -> 342 +0.6, s0 dcv 0.40 -> 0.41, s11 bv 99.8 -> 100.0, range +0.1/+0.1, sec 3 -0.01/-0.01, s0 rec 0.359 -> 0.358). ORBIT_WEAVE20 (deeper climbing phrase-1 bass -6.8 / guitar -4.8 dB hush + odd-flight G-B-D# clean/flute/ss prism on k in 1,5 in nine against eight; fifth.py 0.0: slashes sec 3 0.36/0.39 -> 0.32/0.35, lifts s11 dcv 0.38 -> 0.39, timbre +0.02/+0.02, s11 sec 4 0.39 -> 0.38 & s11 rms +0.01). CATHEDRAL_VAULT20 (quieter Act I drone -15.5 dB, softened 4/4 landing drums 0.12/0.20/0.22 + warmer sustained Act II-IV drone/lead/lead2/clean/flute and alternating Act III-IV pentatonic clean halos; exact 5 notes: drives offgrid 0.45/0.44 -> 0.46/0.46 on both seeds, slashes rec 0.364/0.361 -> 0.358/0.355 & sec 9 0.53/0.53 -> 0.52/0.51, lifts dcv +0.01/+0.02 & range +0.2/+0.2; trade-offs rms -13.83/-13.79 -> -13.87/-13.83, crest 11.91/11.88 -> 11.94/11.91). CLIMB_SPARK20 written and shipped off (--with-climb_spark20: odd-bar whole-tone flute/lead2 calls in no fifth cost s11 dcv 0.39 -> 0.38 & timbre 7.94/7.93 -> 7.93/7.92).

v21 (2 Dec), three switches on, one written and shipped off (--without-eq21 --without-cathedral_crest21 --without-climb_hush21 is v20 byte for byte and --form matches v20; flight_weave21 plus full, pad, eq14, land_still18 and climb_spark20 are SHIPS_OFF): eq21 tightens drum-bus glue (-23.5 dB ratio 2.5 12/110 ms), adds a missing 342 Hz cut (-6.5 dB) on CLEAN and surgical BASS/GTR/FLUTE/CLEAN/LEAD/DRONE/drums EQ21 + pipe -24.5 dB, lifting whole-song rms -13.87/-13.83 -> -13.72/-13.71 dBFS (crest 11.94/11.91 -> 11.88/11.88), cutting 342 Hz +0.6/+0.7 -> +0.2/+0.4 dB (38/38 <= +-0.5 s0, worst 133 +0.5; 36/38 <= +-0.5 & 38/38 <= +-0.6 s11, worst 133 +0.6), lifting band-alone 213 Hz -3.6 -> -3.0/-2.8 dB, lifting 3 s quiet 0.30/0.31 -> 0.33/0.32 and dcv 0.41/0.39 -> 0.43/0.42, cutting s7 0.36/0.45 -> 0.32/0.41, seams the stair -21.2/-21.1 and and up again -23.4/-23.5; cathedral_crest21 adds Act II odd-bar G#/C/A# flute and Act III-IV 4-bar pentatonic flute/clean calls with softened Act III-IV landing drums (exact 5 notes), rescuing s11 offgrid 0.45 -> 0.46, cutting s9 0.54/0.52 -> 0.53/0.51 and rec 0.367/0.360 -> 0.365/0.356; climb_hush21 deepens climbing phrase-1 bass -8.8 / guitar -7.0 dB hush, cutting s3 0.35/0.38 -> 0.27/0.30, s4 0.40/0.39 -> 0.38/0.38, worst band 133 +0.6/+0.7 -> +0.5/+0.6 and lifting timbre +0.04/+0.04; flight_weave21 cost s0 rms/crest/bv with zero gain, so shipped off. 100.0/100.0 both seeds (master 100/100, 11/11 cv 0.53, nov2 10 counted, pulse 63.9, offgrid 0.46/0.46, bv 100.0/100.0, fifth.py 0.0 / exact 5 notes, stair.py +0.1 st, share.py 0.00 both seeds).

v22 (2 Dec), four switches on (--without-eq22 --without-land_crest22 --without-climb_air22 --without-return_prism22 is v21 byte for byte and --form matches v21; full, pad, eq14, land_still18, climb_spark20 and flight_weave21 stay SHIPS_OFF): eq22 boosts the sustained guitar/bass core (+1.0 dB left/right/bass vs drums), applies surgical EQ22 + drums lp 9140 + pipe -23.8 dB + v22 about (ablation: cuts rec 0.360/0.348 -> 0.349/0.338 & s9 0.52/0.49 -> 0.49/0.46, pulls s0 to 38/38 <= +-0.4 dB worst 97 +0.4 & s11 38/38 <= +-0.5 dB worst 97 +0.5, lifts dcv 0.43/0.42 -> 0.44/0.43, lr 19.3/18.4 -> 19.6/18.8, 3 s quiet 0.33/0.33 -> 0.36/0.35 & bv variety 0.981/0.973 -> 0.992/0.979; trade-offs rms -13.77/-13.76 -> -13.86/-13.83, timbre 7.99/7.98 -> 7.97/7.96); land_crest22 shapes a serene -1.8 dB cathedral Act II-IV arch across bass/drone/lead/lead2/clean/flute with softer on-grid landing drums and odd-bar b >= 20 legato 3.2b pentatonic flute breath (exact 5 notes; ablation cuts rec 0.356/0.349 -> 0.349/0.338, s9 0.51/0.49 -> 0.49/0.46 & s7 0.36/0.43 -> 0.35/0.42, lifts timbre 7.93/7.93 -> 7.97/7.96 & 3 s quiet 0.35/0.33 -> 0.36/0.35; trade-offs rms -13.80/-13.78 -> -13.86/-13.83, lr -0.2/-0.2); climb_air22 deepens climbing phrase-1 bass (-10.8 dB) and guitar (-8.8 dB) hush (ablation slashes s3 0.30/0.33 -> 0.24/0.27 & s4 0.41 -> 0.40, lifts timbre 7.93/7.92 -> 7.97/7.96, pulls worst band 97 +0.5 / 133 +0.6 -> 97 +0.4/+0.5 & lifts s11 rms -13.84 -> -13.83); return_prism22 adds odd-bar whole-tone G-B-D# / A-C#-F flute & clean prism in no landing (fifth.py 0.0) and quieter landing Act I sanctuary clean (c_a1 -0.6 dB; ablation rockets lr 18.7/17.6 -> 19.6/18.8 & cuts s11 s7 0.43 -> 0.42). Both seeds (0 and 11) hold 100.0/100.0 (master 100/100, 11/11 cv 0.53, nov2 10 counted, pulse 63.9, offgrid 0.46/0.46, bv 100.0/100.0 v 0.992/0.979, fifth.py 0.0 / exact 5 notes, stair.py +0.1 st, share.py 0.00, band-alone 213 -2.8 dB, seams the stair -21.4/-21.3 & and up again -23.7/-23.6).

v23 (2 Dec), two switches on, two written and shipped off (--without-eq23 --without-land_prism23 is v22 byte for byte and --form matches v22; stair_spark23, noland_weave23, full, pad, eq14, land_still18, climb_spark20 and flight_weave21 are SHIPS_OFF): 100.0/100.0 both seeds (master 100/100, 11/11 cv 0.53, nov2 10 counted both seeds with 2053* 0.26/0.27, pulse 63.9, offgrid 0.46/0.46, bv 100.0/100.0 raw variety 0.990/0.975, fifth.py 0.0 on all 8 stair parts & exact 5 notes D# F G# A# C in the landing, stair.py +0.1 st, share.py 0.00 everywhere both seeds). eq23 applies four surgical micro-trims off EQ22 (narrow BASS 83 q=3.2 +1.2 dB, BASS 97 -17.3 / 133 9.9, GTR 133 8.6 / 342 -22.2, FLUTE/CLEAN/DRONE 342 -18.3/-7.3/-17.4, drums 10500 5.9 / 12600 4.8 / lp 9200, left/right -1.12 dB, bass +0.06 dB, pipe -23.9 dB + v23 about; ablation a -> final pulls BOTH seeds into 38/38 <= +-0.4 dB for the first time on Flight: s0 83 -0.5 -> 71 +0.4 with 37/38 <= +-0.3 & s11 342 +0.5 -> 342 +0.4 with 34/38 <= +-0.3, lifts timbre +0.03/+0.03 from 7.98/7.97 -> 8.01/8.00 crossing 8.00 dB on both seeds, lifts s11 bv variety +0.003 & cuts s11 s7 0.42 -> 0.41 with zero rms cost); land_prism23 separates s9 (the landing Act II-IV) spectrally and chromatically from the whole-tone band by trimming Act II-IV low-mid bass (-5.4/-4.2 dB), drone (-7.4/-3.4 dB), lead (-8.3/-5.7 dB) & Act III-IV drums while lifting crystalline non-whole-tone G#/C/A# flute (-0.4/-0.2 dB) & clean (-1.6/-0.9 dB) plus sparse 4-bar G#/C/A# chimes (exact 5 notes; ablation b -> final slashes rec 0.349/0.339 -> 0.343/0.333 hitting the 0.333 floor on s11, cuts s9 0.49/0.46 -> 0.48/0.45 on the 0.45 ramp floor on s11, cuts s3 0.25/0.28 -> 0.24/0.27, s7 0.35/0.42 -> 0.34/0.41 & s11 s4 0.40 -> 0.39, pulls 71/97 +0.6 -> +0.4 into 38/38 <= +-0.4, lifts timbre +0.01/+0.02 & cuts crest 12.05 -> 12.04/12.03). stair_spark23 (4-bar even whole-tone tune chimes; --with-stair_spark23 cost s11 dcv 0.43 -> 0.42, timbre -0.01/-0.01, s11 s7 0.41 -> 0.42 & s11 bv v -0.001) and noland_weave23 (4-bar off-16th no-landing chimes; --with-noland_weave23 cost bv v -0.001/-0.001 with zero gain on either seed) are shipped OFF. Gains vs v22: BOTH seeds 38/38 <= +-0.4 dB (vs s11 97/133/342 +0.5), timbre 7.97/7.96 -> 8.01/8.00, rec 0.349/0.338 -> 0.343/0.333, s9 0.49/0.46 -> 0.48/0.45, s4 0.40/0.40 -> 0.39/0.39, s7 0.35/0.42 -> 0.34/0.41, s0 dcv 0.440 -> 0.450 (s11 0.430), s11 crest 12.04 -> 12.03, land -14.4/-14.4, seams the stair -21.3/-21.2 (0.0/0.9 dB beside t7 v17 bar 100 -21.3/-22.1) & and up again -23.7/-23.6 (0.1/0.4 dB beside t9 v17 bar 1 -23.6/-23.2). Trade-offs vs v22: rms nudged -13.86/-13.83 -> -13.90/-13.88 (missed -13.70..-13.65; warmer builds f/g/j reached -13.76/-13.74 only at the cost of 83/12643 -0.8..-1.1 & timbre 7.88..7.90), lr 19.6/18.8 -> 19.4/18.6 (still >= 19.2/18.6), band-alone 213 -2.8/-2.7 -> -3.0/-2.8, bv v 0.992/0.979 -> 0.990/0.975.
"""
import argparse
import json
import math
from pathlib import Path

BPM, A4, BAR = 96, 443.49, 16                  # a bar is four beats: sixteen sixteenths
OUT = Path(__file__).resolve().parents[3] / 'songs/chirpers12-t8.yaml'
F1 = 29
STEP, FLIGHT, PHRASE = 3, 6, 9                 # sixteenths a step; steps a flight; bars a phrase (eight flights)
VOICES = 5                                     # the organ's octaves, F1 to F6
FALLS = {'left': (29, 6), 'right': (41, 3), 'bass': (17, 4)}   # (the window's bottom, the step at which it falls back an octave): never two together
PENT = (0, 3, 5, 7, 10)                        # the landing's five: F Ab Bb C Eb
HOOK = ((0, 3, 2, 1, 2, 3), (0, 4, 3, 2, 1, 2), (0, 3, 2, 1, 2, 3), (4, 5, 4, 3, 1, 0))   # the album's hook by degree of the five
BEAT = (1, 1, 0.5, 0.5, 0.5, 0.5)              # its six notes in a bar of four
LAND = (0, 0, 3, 5)                            # the landing's roots, a bar each: F F A flat B flat, every one with its fifth
TUNE = ((4, 1.5), (5, 1.5), (3, 1), (2, 2), (4, 2), (1, 1.5), (0, 1.5), (2, 1))   # the stair's own tune: (step of the six, beats): three bars; said three times a phrase, a step higher each time
FORM = [                                       # (name, bars, kind)
    ('the stair',            9, 'organ'),
    ('climbing',            18, 'climb'),
    ('no fifth',            18, 'riff'),
    ('the stair has a tune', 18, 'tune'),
    ('nine against eight',  18, 'bare'),
    ('no landing',          18, 'both'),
    ('the stair, alone',     9, 'organ'),
    ('the landing',         36, 'land'),
    ('and up again',         9, 'end'),
]
BARS = sum(f[1] for f in FORM)
NAMES = 'C C# D D# E F F# G G# A A# B'.split()
GAIN = {'left': '-2dB', 'right': '-2dB', 'bass': '-1dB', 'kick': '1dB', 'snare': '2dB', 'metal': '1dB', 'toms': '0dB', 'organ': '-8dB', 'lead': '-5dB'}
PATCHES = {'fl-stair': {'extends': 'hammond-b3', 'synth': {'layers': [{'type': 'additive', 'partials': [[0.5, 0.5], [1, 1], [2, 0.6], [4, 0.3]], 'damp': 0}]}}}   # an organ with only its octave drawbars out: no fifth in the stop


SWITCHES = {                                   # v2 on: every change behind a switch (--without-NAME turns one off; --with-NAME turns on one that ships off; all off is v1 byte for byte)
    'pipe': "v2: where the organ has the stair to itself (the opening, the middle, the end) it is a DRY PIPE of octaves, fl-pipe, in place of the Hammond: each note's own level comes out as written, so the stair gets nowhere (read: within 0.1 semitone a step; the Hammond's fell 6)",
    'low':  "v2: the bass's window is A1 to G2 (it falls back at the third step): it no longer drops to C sharp 1 and D sharp 1, where it all but vanished",
    'gaps': "v2: THE STAIR SHOWS THROUGH: in the last two bars of each of the band's five sections the band stops on a stroke and the stair is alone (the pipe; the lead goes on over it where there is a tune), then a fill and the next section",
    'through': "v3 wrote it and v4 diagnosed its cost (empty 6 to 8 kHz frames in climbing and nine against eight, plus 83 Hz excess); v5 turns it ON: with `ride` holding the 6 to 8 kHz floor across every section, the pipe plays F3 up only under the band (leaving F1/F2 to the bass) and the bass trims -3 dB on a lane during the stair (pulling 71 to 97 Hz back under +6 dB when the Hammond's upper mids leave): THE DRY PIPE HAS THE STAIR ALL THROUGH",
    'pad':   "v4, WRITTEN AND SHIPPED OFF (--with-through --with-pad: 95.388 / 95.308; it does nothing without through): where the whole band plays (not under nine against eight) the Hammond holds F4, A4 and C sharp 5 a phrase at a time. WRITTEN ON A WRONG REASON (that the Hammond's drive was the band's top: by energy the Hammond alone stands 10 dB and more under the kit from 5 to 11 kHz); it holds the floor in three sections that did not need it and not in the two that did, and four sections over one held chord read as one returning (recurrence 0.718 against a band of 0.70)",
    'tune':  "v4: the lead sounds its written pitch (synth.layers.0.tune_sounding=true on lead-tape: chirper-zero's finding, chirp-eco's fix). Read by chirper-zero's placeread.py on this song's lead alone (288 notes, F4 to G5, TWO seeds: seed 11 read in v5): +8.7 / +9.1 cents over in the mean without (to +20.3; 54 / 57 of 72 long notes beyond 6), -0.4 / -0.2 under with (1 / 1 beyond 6)",
    'top':   "v4: a 12 kHz low-pass on the kit's bus (lp cutoff=12000 q=0.8, as in Round): the cymbals' top octave read 4.6 to 5.0 dB over at 14.8 kHz",
    'ride':  "v4 wrote it and shipped it off only because it was rendered last (99.922 / 99.918); v5 turns it ON and extends it softly (vel 0.40) to climbing's first phrase (0.55 in climbing's second half and nine against eight): a ride on every step of the stair in climbing and nine against eight, holding the 6 to 8 kHz floor across every section so share.py reads 0.00 everywhere",
    'drone': "v3: in the landing the organ holds ONE open fifth, F3, C4 and F4, from the band's entrance to the last bar: the fifth the song withheld, held (v2's `full` changed the chord every bar and the scorer cut on it)",
    'bus':  "v3: the kit goes to its bus (out: drums on kick, snare, cymbals and toms): the room, the glue and the 7 dB cut at 340 Hz that the song file has had since v1 and that nothing was ever sent to",
    'full': "v2, WRITTEN AND SHIPPED OFF (--with-full: 99.877 / 99.871 from v4's build, 0.03 and 0.02 under it; from v2's build, before the drone, it read 95.576 / 94.129: the scorer then cut the landing every four bars): in the landing the organ comes back and holds the open fifth with the guitars (F and C in two octaves): the fifth is let in on the one instrument that had only octaves",
    'fifth': "v5: THE LANDING DRONE WITHOUT THE SUB-OCTAVE AND PURE 3 TO 2: in the landing the drone moves to a new song-local Hammond patch fl-fifth (partials 1, 1.5, 2, 3, 4: no 16-foot 0.5 sub-octave muddying 83 Hz, and the fifth drawbars restored where the fifth is finally let in), written in Hz as exact 2:3:4 of F3 (176.00, 264.00, 352.00 Hz): benched alone (drone-bench.txt), -4.5 dB at 83 Hz and one pure line at 264.00 Hz (tempered fl-fifth showed two lines 0.29 Hz apart, 5 dB apart)",
    'turn':  "v5: THE LANDING'S E FLAT 1 TURNAROUND (39.2 Hz): in the landing's four-bar cycle (F, F, A flat, B flat), beat 3 of bars 2 and 4 drops to E flat 1 (39.2 Hz: fifth into A flat, flat-VII turnaround back into F), keeping the stair's bass window untouched at A1 to G2 so the illusion stays smooth while lifting the song's 38 Hz floor (benched alone ct-bass D sharp 1 is -31.5 dBFS, +22.3 dB over F1 in the 38 Hz band)",
    'stops': "v5: THE FIVE STOPS NOT ALIKE: each of the band's five 2-bar stops into the stair alone gets its own fill (climbing soft t1/t2; no fifth snare+toms; tune half-time t2/ft; nine against eight a 3-sixteenth tom cascade matching the stair; no landing a full sixteenth roll into the stair alone)",
    'margin': "v6: SPECTRUM 100.0 ON BOTH SEEDS WITH MARGIN: track EQ on bass (lowshelf 44 Hz +3.5 dB, peak 78 Hz q=1.1 -2.5 dB, peak 165 Hz q=0.8 +2.5 dB) and kick (lowshelf 46 Hz +3.5 dB), lifting 38 Hz (-6.2) cleanly inside -5 dB, trimming 71/83 Hz (+5.9/+6.2), and filling 133-213 Hz",
    'cut':    "v6: CLEAR 1264 (0.15* / 0.17*, the stair has a tune into nine against eight) OFF THE 0.15 LINE: in the stair has a tune, lead stops at the 2-bar gap (bars 62-63) so the dry pipe stands alone before nine against eight enters with a bar-1 crash and phrase-1 side-stick (ss)",
    'crown':  "v6: WHOLE-TONE CLIMAX IN NO LANDING: a second lead voice (lead2, -8 dB, pan -0.25, tune_sounding=true) enters on the second phrase of no landing (bars 91 to 99) a major third (+4 semitones = two whole tones, strictly on F G A B C# D#, fifth.py 0) above TUNE",
    'bloom':  "v6: LOWER-OCTAVE HOOK DOUBLING IN THE LANDING'S FINAL 16 BARS (b >= 20, with the ride): lead2 doubles FIVE an octave below lead (F3, Ab3, Bb3, C4, Eb4 = 176 to 314 Hz), giving the climax anthem weight and filling h0-land's 213 Hz (Ab3) hole without touching the pure fl-fifth drone",
    'room':   "v6: REPLACE lead-tape's DEFAULT hall 2.8s (+12.7 / +12.0 dB comb peaks at 526 / 528 Hz, right on the landing's C5) WITH room 1.8s (fx.6.kind=room fx.6.decay=1.8s) on lead and lead2; also updates the stale v2 about text",
    'wide':   "v7: WIDEN 38 / 83 Hz SPECTRUM MARGINS (-5.9 / +5.9 -> -5.6 / +5.1 dB; -6.0 -> -5.6 vs --without-wide) AND CLEAN BAND/LAND SPLITS: bass EQ (lowshelf 42 +5.5 dB, 78 Hz -4.5 dB, 155 Hz +3 dB), kick EQ (lowshelf 46 +5 dB, 38 Hz +5 dB, 82 Hz -2.5 dB), and drums bus 5500 Hz +1.5 dB",
    'answer': "v7: WHOLE-TONE COUNTER-VOICE IN THE STAIR HAS A TUNE PHRASE 2 (0 OFF WHOLE-TONE): lead2 enters a whole-tone major third BELOW (-4 semitones, inverse of no landing's +4 crown) across phrase 2 of the stair has a tune (bars 55 to 61)",
    'lift2':  "v7: LIFT lead2 (+3 dB POST-AMP LANE) IN THE LANDING'S CLIMAX (b >= 20) ONLY: brings the lower-octave hook doubling (bloom) right beside lead (-5 dB effective) without touching crown or answer in the stair",
    'c5pure': "v7: PURE 3:2 FIFTH (528.0000 Hz C5 ON lead, 264.0000 Hz C4 ON lead2) IN THE LANDING: locks the climax hook's fifth degree zero-beat to fl-fifth's pure 264.0000 Hz drone",
    'glide':  "v7: GENTLE OPENING EMERGENCE OUT OF SEVEN TO FIVE (-23.5 dBFS) INTO THE STAIR (bar 1-2 -17.1 -> -22.0 dBFS, full section -18.6 dBFS): -6 dB to 0 dB auto.lev fade-in over bars 1-6 on pipe (bell ratios untouched; ending and up again unchanged at -21.4 into Seven to Four -21.1), plus v7 about string",
    'fifth_bar1':   "v8: PURE 2:3:4 fl-fifth DRONE BLOOMS AT BAR 1 OF THE LANDING (b == 0 instead of b == 4): the moment the stair stops at 4:30, F3/C4/F4 opens with the guitars, differentiating landing bars 1-4 from no fifth and pulling rec down",
    'land_bloom':   "v8: WARM CLEAN-GUITAR PENTATONIC ARPEGGIO IN THE LANDING (b >= 4; m8-clean tune_sounding=true, F2..C4 = 132..264 Hz, 0 off F pentatonic): adds clean pentatonic shimmer inside the landing (+0.1 dB at land-alone 213 Hz under the heavy wall; 133/156 Hz lift came from sub5 + fill133)",
    'bare_shimmer': "v8: DIFFERENTIATE NINE AGAINST EIGHT FROM CLIMBING (0 off whole-tone): adds crisp m8-clean whole-tone stair major-third shimmer across nine against eight, phrase-2 3-sixteenth tom accents on steps 0 and 3, and +5 dB pipe lane during nine against eight only, pulling rec from 0.663/0.663 down to 0.633/0.632 and lifting barvariety 63.5/66.0 -> 67.6/68.9",
    'sub5':         "v8: PULL ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE +/-4.8 dB ON BOTH SEEDS: bass lowshelf 42 +8.5 / 38 +9 / 74 -9.5 (q=1.5) / 155 +3.5 dB, kick 44 +6.5 / 38 +11 / 74 -5.5 (q=1.5) dB, left/right 78 Hz -3.5 dB, drums 5400 Hz +4.5 dB, firmer Eb1 landing turnaround, plus v8 about string",
    'fill133':      "v8: FILL band-alone 133/156 Hz HOLE (+2.1/+1.6 dB vs --without-fill133: -9.2/-6.3 -> -7.1/-4.7 dB): surgical 133 Hz +4.5 dB on bass and +2.5 dB on left/right guitars (barvariety 65.2/61.2 -> 67.6/68.9)",
    'sub4':         "v9: PULL ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE -3.9 TO +4.0 dB ON BOTH SEEDS (4930 -4.9 without -> 250 +4.0/+4.0, offgrid 0.38 -> 0.40): bass lowshelf 40 +11 / 38 +14 / 68 -6.5 / 80 -9 / 133 +5.5 / 155 +3.5, kick 44 +6.5 / 38 +15 / 74 -7.5, left/right 85 -5 / 133 +3.5 / 213 +4.5 / 260 -4.2 / 5500 +2.5, lead 750 -2.5, drums 5600 +7.5 / lp 12000; v9 about",
    'land_213':     "v9: TAME 250 Hz (+4.5 -> +4.0 whole-song, +6.0 -> +3.3 land-alone; honest note: land-alone 213 Hz stays -7.4 dB): drone gain -8 -> -6 dB with narrow 264 -4.5 (q=2.4), clean 213 +6.5 / 264 -3 dB EQ + +4.5 dB post-amp lane in the landing only + firmer Ab3/Bb3 arpeggio notes",
    'land_ab':      "v9: EARLY LOWER-OCTAVE HOOK WEIGHT IN THE LANDING (b=4..19, 0 off F pentatonic): soft lead2 lower-octave hook (F3..Eb4, vel 0.65, +4 dB at 213 Hz) enters at bar 5 before blooming full (+3 dB lift2) at bar 21, adding warm lower-octave hook weight across all 32 sung bars (rec 0.593/0.590 -> 0.591/0.589; land-alone 213 Hz stays -7.4 dB)",
    'noland_drive': "v9: HEAVY-PROG CLIMAX DRIVE IN no landing (0 fifths/fourths): crisp off-sixteenth hi-hat drive plus phrase-2 3-sixteenth kick and flight-head tom accents",
    'bare_deep':    "v9: PULL rec BELOW 0.60 BY DEEPENING nine against eight's CONTRAST FROM climbing (0 fifths/fourths): lifts pipe +7.5 dB (was +5) in nine against eight, adds phrase-1 flight-head tom accents and octave-spanning whole-tone clean shimmer",
    'sub3':        "v10: NEW ALL-TIME ALBUM FLATNESS RECORD — ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE -2.2 TO +2.5 dB ON BOTH SEEDS (61 +2.5/+2.5 vs 38 -3.9/-3.8 without; pipe 100pct untouched so stair.py stays +0.1 st exact!): bass 40/38/66/80/133/155/250, kick 42/38/68, left/right 85/133/182/213/250/468/547/749/1200/1404/4930, lead 250/468/547/749/1200/1404, lead2 213/250/1200, drone 176/213/255/535/720, clean 213/255/1404, drums 5200 +9 / lp 11800; v10 about",
    'land_ab3':    "v10: FILL land-alone 213 Hz (-8.0 -> -4.7 dB, +3.3 dB) AND 292 Hz (-8.5 -> -4.1 dB, +4.4 dB) WITH SUSTAINED PURE JUST Ab3 + Eb4 ON drone (0 off F pentatonic): 6/5 * F3 = 211.2000hz and 9/5 * F3 = 316.8000hz across the landing bars b >= 4 (also tightens whole-song worst 97 +2.8/+2.7 -> 61 +2.5/+2.5 dB and lifts offgrid 0.38 -> 0.39)",
    'bare_voice':  "v10: PULL rec DOWN -0.019 / -0.022 ON BOTH SEEDS (0.628/0.624 without -> 0.609/0.602; 0 fifths/fourths): hypnotic whole-tone half-flight lead & lead2 duo across all of nine against eight + offbeat snare ghosts in phrase 2 (also tightens worst 2.7/2.7 -> 2.5/2.5 and lifts barvariety 63.4/66.0 -> 63.5/67.1)",
    'noland_soar': "v10: TOWERING WHOLE-TONE CLIMAX IN no landing PHRASE 2 (0 fifths/fourths): lead rises an octave over crown's major-third lead2 + flight-head china accents, lifting weakest cut 2053* 0.24/0.23 -> 0.25/0.25, pulling rec -0.002/-0.001, and lifting barvariety 63.0/66.7 -> 63.5/67.1",
    'riff_var':    "v10: PROGRESSIVE BAR PHRASING LIFTING barvariety +0.7 / +1.8 ON BOTH SEEDS (62.8/65.3 -> 63.5/67.1; 0 fifths/fourths): phrase-2 flight-head open-hat + every-4th-bar snare ghost & bar-9 tom fill in no fifth, every-3rd-bar tom pickup & bar-9 tom fill in the stair has a tune, and every-4th-bar snare/china turnaround in the landing",
    'sub2':         "v11: NEW ALL-TIME CHIRPERS HISTORY FLATNESS RECORD — ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE -1.6 TO +1.9 dB (s0; 37/38 INSIDE -1.6..+1.7 dB!) AND <= 1.9 dB (s11; worst 749 +1.9/+1.9 vs 61 +2.9/+2.9 without; locks 10/10 sections vs 10/11 without; pipe 100pct untouched so stair.py stays +0.1 st exact!): bass 40/38/64/88/133/155/182/250, kick 42/38/64, gtr 90/133/155/182/213/250/468/547/749/877/1200/1404/1643/5200, lead/lead2/drone/clean 138/176/749/1200/1404/1643, drums 5400 +11 / lp 11000; v11 about",
    'land_breathe': "v11: SLASH rec -0.065 / -0.065 ON BOTH SEEDS (0.637/0.634 without -> 0.572/0.569!), WIDEN dcv 0.27 -> 0.32/0.28, AND TIGHTEN WORST 749 +2.0/+2.1 -> +1.9/+1.9 (0 off F pentatonic): unified 8-bar quiet open-fifth sanctuary (bars 1-8: -17.7 dBFS soft drone+clean+bass+whisper ride, zero mid-step) before the ENTIRE heavy band + lead detonates at bar 9 (-11.2 dBFS, +6.5 dB jump, 2358* 0.20/0.20!)",
    'wt_133':       "v11: PURE WHOLE-TONE CLEAN LOW-MID ANCHOR A2..G3 IN no fifth & no landing (fifth.py 0.0; keeps sec 3 tune separate from sec 1 climbing!): pulls rec down on both seeds (0.575/0.573 without -> 0.572/0.569), widens seed-0 dcv 0.31 -> 0.32, and joins sub2 in lifting band-alone 133 Hz (-8.3 -> -6.8 dB) and 156 Hz (-6.1 -> -5.4 dB)",
    'bare_lift':    "v11: LIFT barvariety +1.3 / +1.6 ON BOTH SEEDS (64.7/65.0 without -> 66.0/66.6; fifth.py 0.0!) AND WIDEN seed-0 dcv 0.31 -> 0.32: odd-flight bass k=0 octave lifts, every-3rd-bar 3-sixteenth tom cascades, and phrase-2 flight-head china accents in nine against eight",
    'stair_var':    "v11: PROGRESSIVE 3-BAR TURN PHRASING + SOARING OCTAVE-UP ANTHEM FINISH (barvariety 65.9/64.7 without -> 66.0/66.6, seed-0 dcv 0.31 -> 0.32; fifth.py 0.0!): turn-1 open pm=0.06 and turn-2 octave-up k=0,3 guitar lifts + open-hat/tom pickups in whole-tone band sections, plus octave-up lead (pure C6 6*F3) on the landing's final 8 bars",
    'sub1':         "v12: sharp-Q bass/kick/gtr/lead/lead2/drone/clean/flute/drums EQ (pipe 100pct untouched, stair.py +0.1 st exact) flattening all 38 whole-song bands to -1.3..+1.5 dB s0 / -1.4..+1.6 dB s11 (worst 1200 +1.5/+1.6 vs 38 -2.6/-2.5 without), lifting band-alone 133 Hz (-6.4 -> -4.8 dB) and 156 Hz (-5.1 -> -4.4 dB), barvariety +0.7/+0.9 and level_range +1.1/+1.1 dB; v12 about",
    'land_bass':    "v12: octave-walking F1/F2/Ab2/Bb2/Eb1 bassline in the landing (exact 5 notes), obliterating land-alone 38/44 Hz (+10.0/+10.0 without -> +1.4/+1.8 dB with), filling land-alone 83/97/114 Hz (-7.8/-6.4/-2.6 -> -5.6/-2.6/-0.6 dB), and slashing rec -0.056/-0.054 (0.546/0.545 -> 0.490/0.491, 11/11 sections)",
    'bare_flute':   "v12: sustained whole-tone mellotron-flute augmented choir (rotating F-A-C#, G-B-D#, A-C#-F) plus polyrhythmic ride/oh/tom contrast in nine against eight (fifth.py 0.0), slashing rec -0.022/-0.020 on both seeds (0.512/0.511 without -> 0.490/0.491) and lifting level_range +0.1/+0.2 dB",
    'climb_var':    "v12: progressive 2/3/4-bar phrasing across climbing, no fifth, the stair has a tune and no landing plus -4.5 dB climbing phrase-1 bass lane (fifth.py 0.0), exploding barvariety +6.0/+4.5 on both seeds (67.0/65.5 without -> 73.0/70.0), tightening worst +1.6/+1.7 -> +1.5/+1.6 and lifting s11 offgrid 0.41 -> 0.42",
    'land_var':     "v12: bar-8 half-bar drone suspension plus 4-stage anthem guitar/kit/clean/mellotron-flute climax halo across the landing (exact 5 notes, pure 6*F3 C6), pulling rec -0.009/-0.008 (0.499/0.499 -> 0.490/0.491), lifting level_range +0.2/+0.3 dB, s11 barvariety +0.8 and s11 offgrid 0.41 -> 0.42",
    'eq13':         "v13: sharp-Q bass/kick/gtr/lead/lead2/drone/clean/flute/drums lp 10750 EQ (pipe 100pct untouched, stair.py +0.1 st exact), flattening all 38 bands -1.1..+1.2 dB on both seeds (+2.0/+2.1 -> +1.2/+1.2), level_range +0.7/+0.7 dB, dcv +0.01/+0.01; v13 about",
    'land_eb':      "v13: pure just Eb3 (0.9*F3) on drone in heavy landing plus Eb2 bass bounce and Eb3 clean pulse (exact 5 notes), lifting land-alone 71/156 -6.4/-7.1 -> -3.5/-5.5 and 38/44 +1.4/+2.0 -> -0.3/+0.7, barvariety +0.1/+1.6, dcv +0.01/+0.01",
    'land_choir':   "v13: whole-bar clean chords and half-note ride in bars 1-8 sanctuary plus breathing F-pentatonic flute choir and half-time bars 9-16 kit (exact 5 notes), lifting barvariety +3.0/+3.6, level_range +1.2/+1.2 dB, rec -0.004/-0.003, dcv +0.01/+0.01",
    'bare_prism':   "v13: +5.2 dB flute lane, 2-voice high whole-tone flute arpeggiated prism and phrase-2 polyrhythmic snare/tom swarm in nine against eight (fifth.py 0.0), slashing rec -0.045/-0.046 (0.506/0.504 -> 0.461/0.458) and lifting level_range +0.4/+0.4 dB",
    'stair_arc':    "v13: progressive 4-bar stereo guitar voicing/palm-mute, whole-tone clean harmonic dyad and tom/kick/snare phrasing across band sections and landing (fifth.py 0.0, exact 5 notes), lifting barvariety +1.4/+6.4, offgrid +0.01/+0.02, dcv +0.01/+0.01",
    'eq14':         "v14, WRITTEN AND SHIPPED OFF (--with-eq14: 100.0 / 100.0; pipe untouched): sharp-Q bass/kick/gtr/lead/lead2/drone/clean/flute/drums lp 10580 EQ tightened bands -1.5..+1.3 -> -1.1..+0.9 dB and level_range +1.1/+1.1 dB, but pushed rec up +0.053/+0.051 (0.420/0.416 -> 0.473/0.467) and cost barvariety -3.5/-2.5 (77.0/80.2 -> 73.5/77.7)",
    'land_crown':   "v14: 3-act cathedral landing (unplugged bars 9-20 flute choir singing FIVE in octaves over pure fl-fifth drone, Ab3/C4/Eb4 clean bells & soft half-time kit, bar-21 heavy detonation, bars 29-36 half-time arena climax; exact 5 notes), slashing rec -0.030/-0.033 (0.450/0.449 -> 0.420/0.416; sec 9 0.786 -> 0.681/0.673), lifting land-alone 213 Hz -5.0 -> -3.9 dB, barvariety +1.8/+2.1 & offgrid +0.01/+0.01; v14 about",
    'bare_bloom':   "v14: +6.6 dB flute lane, phrase-1 high whole-tone clean major-third chimes, 3-flight snare/oh drive & phrase-2 odd-flight octave lead2 chimes + tom cadences in nine against eight (fifth.py 0.0), pulling rec -0.009/-0.008 (0.429/0.424 -> 0.420/0.416; sec 4 0.494 -> 0.452/0.448) & widening level_range +0.3/+0.3 dB",
    'climb_pulse':  "v14: climbing phrase-1 half-note hat, still landing bars 1-4 bell & odd-bar off-sixteenth hat, double kick, bar-4 snare ghost & 3-tom cadence in no fifth and no landing (fifth.py 0.0), lifting barvariety +2.2/+3.3 (74.8/76.9 -> 77.0/80.2) & s0 dcv +0.01",
    'mid_lift':     "v14: 4-bar progressive whole-tone G3/A3/B3 clean counter-figure across no fifth, the stair has a tune and no landing (fifth.py 0.0), lifting band-alone 213 Hz -4.5 -> -4.0 dB, s0 dcv +0.01 & s11 barvariety +0.9 (79.3 -> 80.2)",
    'eq15':         "v15: net-zero drums 3550/4213/5200/10500/lp10440 + GTR/bass micro-EQ leaving flute/drone/clean/lead/lead2/pipe untouched; worst band -1.7/-1.7 -> +0.9/+0.9 (all 38 in -0.9..+0.9), sec 3 -0.040/-0.038, s11 dcv +0.02, zero rec penalty (trades -1.5/-4.5 bv & -0.25 dB rms); v15 about",
    'land_breath':  "v15: guitars -3.5 dB in landing bars 21-36 + odd-bar moving open-fifth flute choir & warm clean glow with drone untouched (exact 5 notes); sec 9 0.684/0.679 -> 0.629/0.622, rec -0.023/-0.021, bv +0.3/+0.4, s0 dcv +0.01",
    'land_hush':    "v15: still 2-bar bass + pure drone sanctuary in landing bars 1-4, sustained clean swell & single ride at bar 5, and half-time climbing hat (exact 5 notes); dcv +0.02/+0.02, level range +2.4/+2.3 dB, bv +1.3/+1.4",
    'bare_spark':   "v15: bar-clean alternating-register G-B-D# whole-tone augmented-triad lead/lead2/flute/clean counter-melody & tom polyrhythms in nine against eight (fifth.py 0.0); sec 4 0.464/0.460 -> 0.444/0.438, rec -0.006/-0.005, s0 bv +1.3",
    'band_drive':   "v15: 4-bar alternating single-voice clean/lead2 contrast & even-bar sparse metal vs odd-bar 16th ghost percussion across no fifth, tune, no landing & heavy landing bars 21-36 (fifth.py 0.0 & 5 notes); bv +1.9/+0.6, offgrid +0.02/+0.01",
    'eq16':            "v16: surgical bass/gtr/flute & drums 3550/4213/5200/10500/lp 10620 + pipe -24.2 dB (drone/clean/lead/lead2 untouched), worst band 1.3 -> 1.0/1.1 dB, land 213 -2.9 dB, seams -21.3/-23.5 & -21.3/-23.6; v16 about",
    'sanctuary_still': "v16: drone -15 dB & crisp 2-bar low-to-high clean bell strokes + held bass in landing bars 1-8 (exact 5 notes), dcv 0.29/0.29 -> 0.34/0.31 & bv +0.9/+2.9 keeping 11/11",
    'land_cathedral':  "v16: -18 dB landing guitars & softer metal under pure-fifth organ, flute choir & even-bar pentatonic clean chimes (exact 5 notes), sec 9 0.67/0.66 -> 0.57/0.56, rec -0.037/-0.036, bv +1.0/+2.7, rms +0.11 dB",
    'bare_orbit':      "v16: pure G-B-D# augmented-triad clean/lead2/lead/flute call-and-response & +8.1 dB flute in nine against eight (fifth.py 0.0), sec 4 0.45/0.45 -> 0.41/0.41 ramp 0.00/0.00",
    'bar_weave16':     "v16: even-bar palm-mute & odd-bar staccato clean/lead2 flashes + off-eighth 16th ghosts across riff, tune, both & heavy landing (fifth.py 0.0 & 5 notes), bv 81.5/81.5 -> 83.5/86.1, s11 offgrid 0.45 -> 0.46",
    'eq17':            "v17: surgical EQ17 from EQ16 on bass/gtr/flute + drums 5200 12.0dB / 4930 +1.7 / 12600 +1.8 / lp 10200 + v17 about (tightens worst 1026 +1.2/12643 -1.1 -> 182 +0.9/+1.0, lifts rms -13.82 -> -13.78, timbre 7.29 -> 7.42/7.41, pulls sec 3 0.436/0.455 -> 0.399/0.423 & holds seams -21.1/-23.4)",
    'land_still17':    "v17: silences landing bar-5 ride & plays pure-just zero-beat bar-5 Ab3/Eb4/Ab4 clean + Ab2 bass (0 Hz beating vs drone; exact 5 notes; drops sec 8 density 6.11/6.31 -> 4.37/4.56, lifts dcv 0.33/0.31 -> 0.34/0.33 & s11 range 18.4 -> 19.7 dB keeping 11/11)",
    'bar_weave17':     "v17: even-bar palm-mute (skipping bar 0) vs odd-bar +12 octave open ring in riff (right bar 1, both bars >= 3) + palm-mute contrast & odd-bar off-16th snare/tom sparks (fifth.py 0.0; lifts barvariety 84.5/83.2 -> 86.0/86.6 & 3 s quiet 0.28 -> 0.29)",
    'cathedral_arc17': "v17: deeper cathedral landing (-24 dB gtr, metal 0.44 & bars 9-36 bass/kick/snare 0.72/0.70/0.72; exact 5 notes; pulls sec 9 0.605/0.596 -> 0.587/0.578, rec 0.391/0.388 -> 0.384/0.381, lifts rms -13.81/-13.79 -> -13.78/-13.77 & bv +0.3)",
    'orbit_prism17':   "v17: +9.4 dB flute & odd-flight G-B-D# flute/tom sparks in nine against eight (fifth.py 0.0; pulls sec 4 0.463/0.460 -> 0.426/0.423, rec 0.390/0.385 -> 0.384/0.381, lifts range 19.2/19.4 -> 19.5/19.7 & bv +0.4/+0.3)",
    'eq18':            "v18: surgical BASS/GTR/FLUTE/CLEAN/LEAD/DRONE/drums EQ18 off EQ17 (drums 5200 12.7 dB) + v18 about (worst 182 +0.9/+1.1 -> 400 -0.7 / 2249 -0.7, 38/38 within +-0.7, bv +4.8/+2.9, sec 4 -0.046/-0.050, rms +0.04/+0.03; trade-off sec 3 +0.037/+0.043, rec 0.376/0.374 -> 0.381/0.387)",
    'land_still18':    "v18: WRITTEN AND SHIPPED OFF (--with-land_still18: bar-5 pure Ab3/Ab4 clean chime + clean_lane -2.0 dB bars 7-8; cost s0 dcv 0.41 -> 0.40, s0 bv 96.9 -> 96.6 and s0 d8 2.93 -> 3.18)",
    'bar_weave18':     "v18: even palm-mute 0.72 vs odd +12 octave open ring in both, off-16th ss/h/tom sparks & G-B-D# clean+flute shimmer on tune odd bars (fifth.py 0.0; bv 91.7/90.2 -> 96.9/95.8, sec 4 -0.007/-0.008; trade-off sec 9 +0.014/+0.019, rec 0.376/0.382 -> 0.381/0.387)",
    'cathedral_arc18': "v18: serene Act II-IV cathedral arch (lead -2.8/-2.2 dB, lead2 +0.8 dB, trimmed landing bass/drums/clean/flute/drone; exact 5 notes; bv +3.2/+0.9, sec 9 0.578/0.569 -> 0.563/0.556, timbre +0.06, rms +0.07/+0.06, seams -21.4/-23.6 -> -21.0/-23.4; trade-off s11 rec +0.005, s0 quiet 0.30 -> 0.26)",
    'orbit_prism18':   "v18: complementary G-B-D# augmented-triad even/odd flight alternation, off-16th ss & +10.0 dB flute in nine against eight (fifth.py 0.0; bv 95.4/95.4 -> 96.9/95.8, sec 4 0.400/0.394 -> 0.383/0.376, rec 0.383/0.389 -> 0.381/0.387, s11 dcv 0.35 -> 0.36)",
    'eq19':            "v19: surgical EQ19 off EQ18 (BASS/GTR/FLUTE/CLEAN/LEAD/DRONE/drums lp 9820) & pipe -24.1 dB seam lock + v19 about (worst 2249 -0.8/-1.0 -> 400 -0.7 / 641 -0.6, rec -0.005, quiet 0.32/0.31, seams -21.1/-23.5)",
    'tune_prism19':    "v19: odd-bar off-16th snare/hat/tom sparks at at+0.25 (k in 0,2,4) in the stair has a tune (fifth.py 0.0; holds offgrid 0.45/0.45 vs 0.44/0.44, tightens worst -0.8/-0.7 -> -0.7/-0.6 & rms +0.01)",
    'cathedral_arc19': "v19: serene Act II-IV cathedral arch (drone -5.5/-3.7, lead -6.1/-5.7, lead2 -3.1, flute -1.5/-0.7, clean -2.7/-1.3, bass 0.35, soft kit + odd-bar pentatonic clean halos; exact 5 notes; rec -0.015/-0.014, sec 9 0.52/0.51, bv +3.6/+3.1, rms +0.07/+0.06, timbre +0.05)",
    'stair_pulse19':   "v19: odd-bar off-16th snare/hat sparks at at+0.25 (k in 0,2,4) & whole-tone clean chimes in no fifth & no landing (fifth.py 0.0; s0 worst 400 -0.8 -> -0.7, s11 bv 97.6 -> 97.9)",
    'orbit_prism19':   "v19: climbing left guitar -4.0 dB & phrase-1 bass -5.8 dB hush + odd-flight G-B-D# clean/tom prism in nine against eight (fifth.py 0.0; rec 0.449/0.452 -> 0.358/0.356, sec 3 0.36/0.39, sec 4 0.44/0.44, erases 370, dcv +0.01, rms +0.04)",
    'eq20':            "v20: surgical BASS/GTR/FLUTE/CLEAN/LEAD/DRONE/drums EQ20 built off EQ18 + v20 about (s0 bv 98.8 -> 100.0, dcv +0.01/+0.01, timbre +0.05/+0.05, sec 4 0.43 -> 0.39/0.38, band-alone 213 -3.9 -> -3.6 dB, 36/38 & 37/38 bands <= +-0.5 dB; trade-offs s11 342 +0.7, rec +0.006, range -0.3/-0.4)",
    'stair_sync20':    "v20: odd-bar whole-tone clean+flute on k in 1,3,5 + single ss/h on k=1/3 in riff/tune/both (fifth.py 0.0; s0 worst 877 -0.7 -> 342 +0.6, s0 dcv 0.40 -> 0.41, s11 bv 99.8 -> 100.0, range +0.1/+0.1, sec 3 -0.01/-0.01)",
    'orbit_weave20':   "v20: deeper climbing phrase-1 bass -6.8 / guitar -4.8 dB hush + odd-flight G-B-D# clean/flute/ss prism in nine against eight (fifth.py 0.0; sec 3 0.36/0.39 -> 0.32/0.35, s11 dcv 0.38 -> 0.39, timbre +0.02/+0.02, s11 sec 4 0.39 -> 0.38)",
    'cathedral_vault20': "v20: quieter Act I drone -15.5 dB, softened 4/4 landing drums + warmer sustained Act II-IV voices & alternating Act III-IV pentatonic clean halos (exact 5 notes; offgrid 0.45/0.44 -> 0.46/0.46, rec 0.364/0.361 -> 0.358/0.355, dcv +0.01/+0.02, range +0.2/+0.2; trade-off rms -0.04)",
    'climb_spark20':   "v20 WRITTEN AND SHIPPED OFF (--with-climb_spark20): odd-bar whole-tone flute/lead2 answering calls in no fifth (fifth.py 0.0; cost s11 dcv 0.39 -> 0.38 & timbre 7.94/7.93 -> 7.93/7.92 for only s0 sec 4 -0.01)",
    'eq21':            "v21: drum-bus glue (-23.5 dB ratio 2.5 12/110 ms), CLEAN 342 notch (-6.5 dB) & surgical EQ21 + pipe -24.5 dB + v21 about (ablation: rms -13.88/-13.85 -> -13.72/-13.71, crest 11.95/11.92 -> 11.88/11.88, 342 +0.6/+0.7 -> +0.2/+0.4, 38/38 <= +-0.5 s0 & 38/38 <= +-0.6 s11, band-alone 213 -3.0/-2.8 dB, quiet 0.30/0.30 -> 0.33/0.32, dcv +0.02/+0.03, s7 0.35/0.45 -> 0.32/0.41; trade-offs timbre 7.99/7.98 -> 7.92/7.91, rec +0.008/+0.004, s9 +0.02/+0.01)",
    'cathedral_crest21': "v21: Act II odd-bar G#/C/A# flute + Act III-IV (b >= 20) 4-bar pentatonic flute/clean calls, softened Act III-IV landing drums & gentle Act III-IV level trim (exact 5 notes; ablation rescued s11 offgrid 0.45 -> 0.46, cut rec 0.367/0.360 -> 0.365/0.356, cut s9 0.54/0.52 -> 0.53/0.51, lifted timbre +0.01/+0.01; trade-off rms -0.02/-0.03)",
    'climb_hush21':    "v21: deepens climbing phrase-1 bass (-8.8 dB) and guitar (-7.0 dB) hush (ablation cut s3 0.35/0.38 -> 0.27/0.30, s4 0.40/0.39 -> 0.38/0.38, worst 133 +0.6/+0.7 -> +0.5/+0.6, lifted timbre +0.04/+0.04 & s0 dcv 0.42 -> 0.43; trade-off rec +0.003/+0.003)",
    'flight_weave21':  "v21 WRITTEN AND SHIPPED OFF (--with-flight_weave21): even-flight whole-tone clean/flute/t1 prism in nine against eight + b mod 4 == 3 whole-tone bell in the stair has a tune (fifth.py 0.0; ablation cost s0 rms -13.72 -> -13.73, s0 crest 11.88 -> 11.89 & s0 bv variety 0.977 -> 0.975 with zero measured gain)",
    'eq22':            "v22: sustained guitar/bass core (+1.0 dB left/right/bass vs drums), surgical EQ22 + drums lp 9140 + pipe -23.8 dB + v22 about (ablation: cuts rec 0.360/0.348 -> 0.349/0.338 & s9 0.52/0.49 -> 0.49/0.46, s0 38/38 <= +-0.4 dB & s11 38/38 <= +-0.5 dB, lifts dcv +0.01/+0.01, lr +0.3/+0.4, 3 s quiet 0.33/0.33 -> 0.36/0.35 & bv variety 0.981/0.973 -> 0.992/0.979; trade-offs rms -13.77/-13.76 -> -13.86/-13.83, timbre -0.02/-0.02)",
    'land_crest22':    "v22: serene -1.8 dB Act II-IV cathedral arch (bass/drone/lead/lead2/clean/flute) + softened on-grid landing drums + odd-bar b >= 20 legato 3.2b pentatonic flute breath (exact 5 notes; ablation cuts rec 0.356/0.349 -> 0.349/0.338, s9 0.51/0.49 -> 0.49/0.46 & s7 -0.01/-0.01, lifts timbre 7.93/7.93 -> 7.97/7.96 & 3 s quiet 0.35/0.33 -> 0.36/0.35; trade-offs rms -0.06/-0.05, lr -0.2/-0.2)",
    'climb_air22':     "v22: deeper climbing phrase-1 bass (-10.8 dB) & guitar (-8.8 dB) hush (ablation slashes s3 0.30/0.33 -> 0.24/0.27 & s4 0.41 -> 0.40, lifts timbre 7.93/7.92 -> 7.97/7.96, pulls worst band 97 +0.5 / 133 +0.6 -> 97 +0.4/+0.5 & lifts s11 rms -13.84 -> -13.83)",
    'return_prism22':  "v22: odd-bar whole-tone G-B-D# / A-C#-F flute & clean prism in no landing (fifth.py 0.0) + quieter landing Act I sanctuary clean c_a1 -0.6 dB (ablation rockets lr 18.7/17.6 -> 19.6/18.8 & cuts s11 s7 0.43 -> 0.42)",
    'eq23':           "v23: four surgical micro-trims off EQ22 (narrow BASS 83 q=3.2 +1.2 dB, 97/133/342, drums 10500/12600/lp 9200, left/right -1.12, bass +0.06, pipe -23.9 + v23 about); pulls BOTH seeds to 38/38 <= +-0.4 dB (71 +0.4 / 342 +0.4 vs -eq23 83 -0.5 / 342 +0.5), lifts timbre 7.98/7.97 -> 8.01/8.00, lifts s11 bv v +0.003 & cuts s11 s7 0.42 -> 0.41 with zero rms cost",
    'land_prism23':   "v23: spectral/chroma separation in landing Act II-IV (-1.2 dB low-mid bass, -0.3 dB drone, -0.6 dB lead & softer Act III-IV drums + brighter non-whole-tone G#/C/A# flute/clean + sparse 4-bar G#/C/A# chimes; exact 5 notes); slashes rec 0.349/0.339 -> 0.343/0.333, cuts s9 0.49/0.46 -> 0.48/0.45, s3 -0.01, s7 -0.01 & s11 s4 -0.01, pulls 71/97 +0.6 -> +0.4, lifts timbre +0.01/+0.02 & cuts crest -0.01/-0.02",
    'stair_spark23':  "v23 WRITTEN AND SHIPPED OFF (--with-stair_spark23): 4-bar even whole-tone flute+clean stereo chimes in the stair has a tune (fifth.py 0.0); ablation cost s11 dcv 0.43 -> 0.42, timbre -0.01/-0.01, s11 s7 0.41 -> 0.42 & s11 bv v -0.001",
    'noland_weave23': "v23 WRITTEN AND SHIPPED OFF (--with-noland_weave23): 4-bar off-16th whole-tone flute+clean+ss prism in no landing (fifth.py 0.0); ablation cost bv v -0.001/-0.001 with zero gain on either seed"
}
ON = dict.fromkeys(SWITCHES, True)
SHIPS_OFF = ('full', 'pad', 'eq14', 'land_still18', 'climb_spark20', 'flight_weave21', 'stair_spark23', 'noland_weave23')
for _k in SHIPS_OFF:
    ON[_k] = False
PIPE = {'fl-pipe': {'synth': {'layers': [{'type': 'additive', 'partials': [[1, 1], [2, 0.5], [4, 0.25]], 'damp': 0}], 'amp': {'a': '8ms', 'd': '0ms', 's': 1, 'r': '90ms'}}}}   # a pipe with only its octaves and NOTHING after it: no drive, no Leslie, no hall (a hall moves the cluster: chirper-zero)
GAP, BAND = 2, ('climb', 'riff', 'tune', 'bare', 'both')   # bars of the stair alone at the end of each of the band's sections
V23 = ('eq23', 'land_prism23', 'stair_spark23', 'noland_weave23')
BASS_EQ23 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=19.8dB', 'peak cutoff=38 q=1.6 gain=26.4dB', 'peak cutoff=61 q=1.8 gain=-13.6dB', 'peak cutoff=71 q=2.4 gain=-7.1dB', 'peak cutoff=83 q=3.2 gain=1.2dB', 'peak cutoff=88 q=1.0 gain=-2.8dB', 'peak cutoff=97 q=2.4 gain=-17.3dB', 'peak cutoff=114 q=2.4 gain=-2.1dB', 'peak cutoff=133 q=1.3 gain=9.9dB', 'peak cutoff=156 q=1.1 gain=26.3dB', 'peak cutoff=182 q=2.2 gain=-40.4dB', 'peak cutoff=213 q=2.2 gain=29.7dB', 'peak cutoff=250 q=1.8 gain=-26.1dB', 'peak cutoff=292 q=2.2 gain=16.5dB']}]
GTR_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=90 q=0.9 gain=-2.0dB', 'peak cutoff=133 q=1.2 gain=8.6dB', 'peak cutoff=156 q=1.5 gain=23.0dB', 'peak cutoff=182 q=2.2 gain=-39.1dB', 'peak cutoff=213 q=2.2 gain=30.6dB', 'peak cutoff=250 q=1.8 gain=-28.0dB', 'peak cutoff=292 q=2.2 gain=16.6dB', 'peak cutoff=342 q=2.0 gain=-22.2dB', 'peak cutoff=400 q=1.6 gain=31.5dB', 'peak cutoff=468 q=1.3 gain=-19.6dB', 'peak cutoff=547 q=1.3 gain=-8.5dB', 'peak cutoff=641 q=2.0 gain=11.1dB', 'peak cutoff=749 q=2.2 gain=-32.1dB', 'peak cutoff=877 q=2.0 gain=26.4dB', 'peak cutoff=1026 q=2.8 gain=-9.3dB', 'peak cutoff=1200 q=2.8 gain=-23.3dB', 'peak cutoff=1404 q=1.6 gain=30.2dB', 'peak cutoff=1643 q=2.0 gain=-11.0dB', 'peak cutoff=1922 q=2.2 gain=-7.4dB', 'peak cutoff=2249 q=1.6 gain=15.9dB', 'peak cutoff=2631 q=2.2 gain=-13.7dB', 'peak cutoff=3601 q=1.6 gain=8.2dB', 'peak cutoff=4213 q=2.0 gain=-11.6dB', 'peak cutoff=4930 q=1.6 gain=13.2dB', 'peak cutoff=5200 q=0.8 gain=5.2dB']}]
FLUTE_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.0 gain=-18.3dB', 'peak cutoff=400 q=2.2 gain=11.8dB', 'peak cutoff=468 q=2.0 gain=-10.1dB', 'peak cutoff=641 q=2.2 gain=6.2dB', 'peak cutoff=749 q=2.2 gain=-21.9dB', 'peak cutoff=877 q=2.0 gain=16.7dB', 'peak cutoff=1026 q=2.4 gain=-7.8dB', 'peak cutoff=1200 q=2.4 gain=-13.0dB', 'peak cutoff=1404 q=1.6 gain=15.8dB', 'peak cutoff=1643 q=2.2 gain=-5.0dB', 'peak cutoff=1922 q=2.2 gain=-5.2dB', 'peak cutoff=2631 q=2.2 gain=-9.6dB']}]
CLEAN_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=138 q=1.2 gain=4.9dB', 'peak cutoff=156 q=2.2 gain=9.9dB', 'peak cutoff=182 q=2.4 gain=-9.8dB', 'peak cutoff=213 q=2.0 gain=16.3dB', 'peak cutoff=255 q=2.0 gain=-13.8dB', 'peak cutoff=292 q=2.0 gain=8.4dB', 'peak cutoff=342 q=2.2 gain=-7.3dB', 'peak cutoff=400 q=2.4 gain=12.0dB', 'peak cutoff=468 q=2.2 gain=-5.1dB', 'peak cutoff=641 q=2.2 gain=6.3dB', 'peak cutoff=749 q=2.2 gain=-11.7dB', 'peak cutoff=877 q=2.4 gain=7.8dB', 'peak cutoff=1200 q=2.0 gain=-8.8dB', 'peak cutoff=1404 q=1.4 gain=13.6dB']}]
LEAD_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=182 q=2.4 gain=-5.4dB', 'peak cutoff=213 q=2.2 gain=7.0dB', 'peak cutoff=250 q=1.5 gain=-8.4dB', 'peak cutoff=400 q=2.4 gain=11.2dB', 'peak cutoff=468 q=1.3 gain=-7.7dB', 'peak cutoff=547 q=1.3 gain=-4.4dB', 'peak cutoff=641 q=2.2 gain=6.3dB', 'peak cutoff=749 q=2.0 gain=-19.1dB', 'peak cutoff=877 q=2.0 gain=13.2dB', 'peak cutoff=1026 q=2.6 gain=-3.0dB', 'peak cutoff=1200 q=2.8 gain=-14.1dB', 'peak cutoff=1404 q=1.5 gain=17.4dB', 'peak cutoff=1643 q=2.0 gain=-6.0dB', 'peak cutoff=2249 q=1.8 gain=7.5dB']}]
DRONE_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=156 q=2.4 gain=10.0dB', 'peak cutoff=176 q=2.6 gain=-21.4dB', 'peak cutoff=213 q=2.4 gain=11.0dB', 'peak cutoff=255 q=2.6 gain=-17.2dB', 'peak cutoff=342 q=2.2 gain=-17.4dB', 'peak cutoff=400 q=2.4 gain=10.3dB', 'peak cutoff=535 q=1.4 gain=-8.5dB', 'peak cutoff=641 q=2.4 gain=5.5dB', 'peak cutoff=749 q=2.2 gain=-15.9dB', 'peak cutoff=1026 q=2.4 gain=-3.8dB']}]
V22 = ('eq22', 'land_crest22', 'climb_air22', 'return_prism22')
BASS_EQ22 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=19.6dB', 'peak cutoff=38 q=1.6 gain=26.3dB', 'peak cutoff=61 q=1.8 gain=-13.8dB', 'peak cutoff=71 q=2.4 gain=-6.9dB', 'peak cutoff=88 q=1.0 gain=-2.8dB', 'peak cutoff=97 q=2.4 gain=-17.0dB', 'peak cutoff=114 q=2.4 gain=-2.1dB', 'peak cutoff=133 q=1.3 gain=10.1dB', 'peak cutoff=156 q=1.1 gain=26.3dB', 'peak cutoff=182 q=2.2 gain=-40.4dB', 'peak cutoff=213 q=2.2 gain=29.7dB', 'peak cutoff=250 q=1.8 gain=-26.1dB', 'peak cutoff=292 q=2.2 gain=16.5dB']}]
GTR_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=90 q=0.9 gain=-2.0dB', 'peak cutoff=133 q=1.2 gain=8.8dB', 'peak cutoff=156 q=1.5 gain=23.0dB', 'peak cutoff=182 q=2.2 gain=-39.1dB', 'peak cutoff=213 q=2.2 gain=30.6dB', 'peak cutoff=250 q=1.8 gain=-28.0dB', 'peak cutoff=292 q=2.2 gain=16.6dB', 'peak cutoff=342 q=2.0 gain=-21.7dB', 'peak cutoff=400 q=1.6 gain=31.4dB', 'peak cutoff=468 q=1.3 gain=-19.5dB', 'peak cutoff=547 q=1.3 gain=-8.5dB', 'peak cutoff=641 q=2.0 gain=11.1dB', 'peak cutoff=749 q=2.2 gain=-32.0dB', 'peak cutoff=877 q=2.0 gain=26.5dB', 'peak cutoff=1026 q=2.8 gain=-9.3dB', 'peak cutoff=1200 q=2.8 gain=-23.3dB', 'peak cutoff=1404 q=1.6 gain=30.2dB', 'peak cutoff=1643 q=2.0 gain=-11.0dB', 'peak cutoff=1922 q=2.2 gain=-7.4dB', 'peak cutoff=2249 q=1.6 gain=15.8dB', 'peak cutoff=2631 q=2.2 gain=-13.7dB', 'peak cutoff=3601 q=1.6 gain=8.2dB', 'peak cutoff=4213 q=2.0 gain=-11.6dB', 'peak cutoff=4930 q=1.6 gain=13.2dB', 'peak cutoff=5200 q=0.8 gain=5.2dB']}]
FLUTE_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.0 gain=-17.9dB', 'peak cutoff=400 q=2.2 gain=11.8dB', 'peak cutoff=468 q=2.0 gain=-10.1dB', 'peak cutoff=641 q=2.2 gain=6.2dB', 'peak cutoff=749 q=2.2 gain=-21.9dB', 'peak cutoff=877 q=2.0 gain=16.7dB', 'peak cutoff=1026 q=2.4 gain=-7.8dB', 'peak cutoff=1200 q=2.4 gain=-13.0dB', 'peak cutoff=1404 q=1.6 gain=15.8dB', 'peak cutoff=1643 q=2.2 gain=-5.0dB', 'peak cutoff=1922 q=2.2 gain=-5.2dB', 'peak cutoff=2631 q=2.2 gain=-9.6dB']}]
CLEAN_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=138 q=1.2 gain=5.1dB', 'peak cutoff=156 q=2.2 gain=9.9dB', 'peak cutoff=182 q=2.4 gain=-9.8dB', 'peak cutoff=213 q=2.0 gain=16.3dB', 'peak cutoff=255 q=2.0 gain=-13.8dB', 'peak cutoff=292 q=2.0 gain=8.4dB', 'peak cutoff=342 q=2.2 gain=-6.9dB', 'peak cutoff=400 q=2.4 gain=12.0dB', 'peak cutoff=468 q=2.2 gain=-5.1dB', 'peak cutoff=641 q=2.2 gain=6.3dB', 'peak cutoff=749 q=2.2 gain=-11.7dB', 'peak cutoff=877 q=2.4 gain=7.8dB', 'peak cutoff=1200 q=2.0 gain=-8.8dB', 'peak cutoff=1404 q=1.4 gain=13.6dB']}]
LEAD_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=182 q=2.4 gain=-5.4dB', 'peak cutoff=213 q=2.2 gain=7.0dB', 'peak cutoff=250 q=1.5 gain=-8.4dB', 'peak cutoff=400 q=2.4 gain=11.2dB', 'peak cutoff=468 q=1.3 gain=-7.7dB', 'peak cutoff=547 q=1.3 gain=-4.4dB', 'peak cutoff=641 q=2.2 gain=6.3dB', 'peak cutoff=749 q=2.0 gain=-19.1dB', 'peak cutoff=877 q=2.0 gain=13.2dB', 'peak cutoff=1026 q=2.6 gain=-3.0dB', 'peak cutoff=1200 q=2.8 gain=-14.1dB', 'peak cutoff=1404 q=1.5 gain=17.4dB', 'peak cutoff=1643 q=2.0 gain=-6.0dB', 'peak cutoff=2249 q=1.8 gain=7.5dB']}]
DRONE_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=156 q=2.4 gain=10.0dB', 'peak cutoff=176 q=2.6 gain=-21.4dB', 'peak cutoff=213 q=2.4 gain=11.0dB', 'peak cutoff=255 q=2.6 gain=-17.2dB', 'peak cutoff=342 q=2.2 gain=-17.0dB', 'peak cutoff=400 q=2.4 gain=10.3dB', 'peak cutoff=535 q=1.4 gain=-8.5dB', 'peak cutoff=641 q=2.4 gain=5.5dB', 'peak cutoff=749 q=2.2 gain=-15.9dB', 'peak cutoff=1026 q=2.4 gain=-3.8dB']}]
V21 = ('eq21', 'cathedral_crest21', 'climb_hush21', 'flight_weave21')
BASS_EQ21 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=18.9dB', 'peak cutoff=38 q=1.6 gain=25.9dB', 'peak cutoff=61 q=1.8 gain=-14.3dB', 'peak cutoff=71 q=2.4 gain=-5.3dB', 'peak cutoff=88 q=1.0 gain=-4.7dB', 'peak cutoff=97 q=2.4 gain=-15.1dB', 'peak cutoff=114 q=2.4 gain=-2.3dB', 'peak cutoff=133 q=1.3 gain=11.0dB', 'peak cutoff=156 q=1.1 gain=25.4dB', 'peak cutoff=182 q=2.2 gain=-40.4dB', 'peak cutoff=213 q=2.2 gain=29.5dB', 'peak cutoff=250 q=1.8 gain=-25.9dB', 'peak cutoff=292 q=2.2 gain=15.7dB']}]
GTR_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=90 q=0.9 gain=-1.9dB', 'peak cutoff=133 q=1.2 gain=9.7dB', 'peak cutoff=156 q=1.5 gain=22.1dB', 'peak cutoff=182 q=2.2 gain=-39.1dB', 'peak cutoff=213 q=2.2 gain=30.4dB', 'peak cutoff=250 q=1.8 gain=-27.8dB', 'peak cutoff=292 q=2.2 gain=15.8dB', 'peak cutoff=342 q=2.0 gain=-21.3dB', 'peak cutoff=400 q=1.6 gain=29.9dB', 'peak cutoff=468 q=1.3 gain=-19.0dB', 'peak cutoff=547 q=1.3 gain=-8.3dB', 'peak cutoff=641 q=2.0 gain=9.7dB', 'peak cutoff=749 q=2.2 gain=-31.5dB', 'peak cutoff=877 q=2.0 gain=26.3dB', 'peak cutoff=1026 q=2.8 gain=-9.5dB', 'peak cutoff=1200 q=2.8 gain=-23.3dB', 'peak cutoff=1404 q=1.6 gain=29.7dB', 'peak cutoff=1643 q=2.0 gain=-11.0dB', 'peak cutoff=1922 q=2.2 gain=-7.4dB', 'peak cutoff=2249 q=1.6 gain=15.2dB', 'peak cutoff=2631 q=2.2 gain=-13.4dB', 'peak cutoff=3601 q=1.6 gain=7.9dB', 'peak cutoff=4213 q=2.0 gain=-11.4dB', 'peak cutoff=4930 q=1.6 gain=12.7dB', 'peak cutoff=5200 q=0.8 gain=5.4dB']}]
FLUTE_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.0 gain=-17.5dB', 'peak cutoff=400 q=2.2 gain=10.6dB', 'peak cutoff=468 q=2.0 gain=-9.7dB', 'peak cutoff=641 q=2.2 gain=5.1dB', 'peak cutoff=749 q=2.2 gain=-21.4dB', 'peak cutoff=877 q=2.0 gain=16.5dB', 'peak cutoff=1026 q=2.4 gain=-8.0dB', 'peak cutoff=1200 q=2.4 gain=-13.0dB', 'peak cutoff=1404 q=1.6 gain=15.3dB', 'peak cutoff=1643 q=2.2 gain=-5.0dB', 'peak cutoff=1922 q=2.2 gain=-5.2dB', 'peak cutoff=2631 q=2.2 gain=-9.3dB']}]
CLEAN_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=138 q=1.2 gain=6.0dB', 'peak cutoff=156 q=2.2 gain=9.0dB', 'peak cutoff=182 q=2.4 gain=-9.8dB', 'peak cutoff=213 q=2.0 gain=16.1dB', 'peak cutoff=255 q=2.0 gain=-13.6dB', 'peak cutoff=292 q=2.0 gain=7.7dB', 'peak cutoff=342 q=2.2 gain=-6.5dB', 'peak cutoff=400 q=2.4 gain=10.8dB', 'peak cutoff=468 q=2.2 gain=-4.6dB', 'peak cutoff=641 q=2.2 gain=5.2dB', 'peak cutoff=749 q=2.2 gain=-11.2dB', 'peak cutoff=877 q=2.4 gain=7.6dB', 'peak cutoff=1200 q=2.0 gain=-8.8dB', 'peak cutoff=1404 q=1.4 gain=13.1dB']}]
LEAD_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=182 q=2.4 gain=-5.4dB', 'peak cutoff=213 q=2.2 gain=7.0dB', 'peak cutoff=250 q=1.5 gain=-8.2dB', 'peak cutoff=400 q=2.4 gain=10.0dB', 'peak cutoff=468 q=1.3 gain=-7.3dB', 'peak cutoff=547 q=1.3 gain=-4.2dB', 'peak cutoff=641 q=2.2 gain=5.2dB', 'peak cutoff=749 q=2.0 gain=-18.6dB', 'peak cutoff=877 q=2.0 gain=13.0dB', 'peak cutoff=1026 q=2.6 gain=-3.2dB', 'peak cutoff=1200 q=2.8 gain=-14.1dB', 'peak cutoff=1404 q=1.5 gain=16.9dB', 'peak cutoff=1643 q=2.0 gain=-6.0dB', 'peak cutoff=2249 q=1.8 gain=6.9dB']}]
DRONE_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=156 q=2.4 gain=9.1dB', 'peak cutoff=176 q=2.6 gain=-21.4dB', 'peak cutoff=213 q=2.4 gain=11.0dB', 'peak cutoff=255 q=2.6 gain=-17.0dB', 'peak cutoff=342 q=2.2 gain=-16.6dB', 'peak cutoff=400 q=2.4 gain=9.1dB', 'peak cutoff=535 q=1.4 gain=-8.3dB', 'peak cutoff=641 q=2.4 gain=4.4dB', 'peak cutoff=749 q=2.2 gain=-15.4dB', 'peak cutoff=1026 q=2.4 gain=-4.0dB']}]
V20 = ('eq20', 'stair_sync20', 'orbit_weave20', 'cathedral_vault20', 'climb_spark20')
BASS_EQ20 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=17.9dB', 'peak cutoff=38 q=1.6 gain=25.4dB', 'peak cutoff=61 q=1.8 gain=-15.1dB', 'peak cutoff=71 q=2.4 gain=-3.4dB', 'peak cutoff=88 q=1.0 gain=-7.6dB', 'peak cutoff=97 q=2.4 gain=-12.0dB', 'peak cutoff=114 q=2.4 gain=-1.8dB', 'peak cutoff=133 q=1.3 gain=12.5dB', 'peak cutoff=156 q=1.1 gain=23.2dB', 'peak cutoff=182 q=2.2 gain=-39.0dB', 'peak cutoff=213 q=2.2 gain=28.4dB', 'peak cutoff=250 q=1.8 gain=-24.8dB', 'peak cutoff=292 q=2.2 gain=12.9dB']}]
GTR_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=90 q=0.9 gain=-4.0dB', 'peak cutoff=133 q=1.2 gain=10.5dB', 'peak cutoff=156 q=1.5 gain=19.8dB', 'peak cutoff=182 q=2.2 gain=-37.6dB', 'peak cutoff=213 q=2.2 gain=29.2dB', 'peak cutoff=250 q=1.8 gain=-26.6dB', 'peak cutoff=292 q=2.2 gain=13.0dB', 'peak cutoff=342 q=2.0 gain=-18.4dB', 'peak cutoff=400 q=1.6 gain=24.3dB', 'peak cutoff=468 q=1.3 gain=-18.0dB', 'peak cutoff=547 q=1.3 gain=-8.4dB', 'peak cutoff=641 q=2.0 gain=7.1dB', 'peak cutoff=749 q=2.2 gain=-28.5dB', 'peak cutoff=877 q=2.0 gain=24.8dB', 'peak cutoff=1026 q=2.8 gain=-9.2dB', 'peak cutoff=1200 q=2.8 gain=-23.0dB', 'peak cutoff=1404 q=1.6 gain=28.5dB', 'peak cutoff=1643 q=2.0 gain=-10.3dB', 'peak cutoff=1922 q=2.2 gain=-6.2dB', 'peak cutoff=2249 q=1.6 gain=14.1dB', 'peak cutoff=2631 q=2.2 gain=-11.5dB', 'peak cutoff=3601 q=1.6 gain=7.1dB', 'peak cutoff=4213 q=2.0 gain=-10.0dB', 'peak cutoff=4930 q=1.6 gain=11.4dB', 'peak cutoff=5200 q=0.8 gain=6.3dB']}]
FLUTE_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.0 gain=-13.8dB', 'peak cutoff=400 q=2.2 gain=7.0dB', 'peak cutoff=468 q=2.0 gain=-8.8dB', 'peak cutoff=641 q=2.2 gain=3.1dB', 'peak cutoff=749 q=2.2 gain=-18.7dB', 'peak cutoff=877 q=2.0 gain=15.3dB', 'peak cutoff=1026 q=2.4 gain=-7.5dB', 'peak cutoff=1200 q=2.4 gain=-12.0dB', 'peak cutoff=1404 q=1.6 gain=14.3dB', 'peak cutoff=1643 q=2.2 gain=-4.3dB', 'peak cutoff=1922 q=2.2 gain=-4.4dB', 'peak cutoff=2631 q=2.2 gain=-8.0dB']}]
CLEAN_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=138 q=1.2 gain=6.5dB', 'peak cutoff=156 q=2.2 gain=7.4dB', 'peak cutoff=182 q=2.4 gain=-8.8dB', 'peak cutoff=213 q=2.0 gain=15.5dB', 'peak cutoff=255 q=2.0 gain=-12.6dB', 'peak cutoff=292 q=2.0 gain=5.4dB', 'peak cutoff=400 q=2.4 gain=6.4dB', 'peak cutoff=468 q=2.2 gain=-3.8dB', 'peak cutoff=641 q=2.2 gain=3.3dB', 'peak cutoff=749 q=2.2 gain=-8.7dB', 'peak cutoff=877 q=2.4 gain=6.5dB', 'peak cutoff=1200 q=2.0 gain=-8.0dB', 'peak cutoff=1404 q=1.4 gain=12.2dB']}]
LEAD_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=182 q=2.4 gain=-4.6dB', 'peak cutoff=213 q=2.2 gain=6.8dB', 'peak cutoff=250 q=1.5 gain=-7.4dB', 'peak cutoff=400 q=2.4 gain=6.4dB', 'peak cutoff=468 q=1.3 gain=-6.5dB', 'peak cutoff=547 q=1.3 gain=-4.4dB', 'peak cutoff=641 q=2.2 gain=3.3dB', 'peak cutoff=749 q=2.0 gain=-15.9dB', 'peak cutoff=877 q=2.0 gain=11.9dB', 'peak cutoff=1026 q=2.6 gain=-2.7dB', 'peak cutoff=1200 q=2.8 gain=-13.2dB', 'peak cutoff=1404 q=1.5 gain=16.0dB', 'peak cutoff=1643 q=2.0 gain=-5.3dB', 'peak cutoff=2249 q=1.8 gain=6.3dB']}]
DRONE_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=156 q=2.4 gain=8.0dB', 'peak cutoff=176 q=2.6 gain=-20.4dB', 'peak cutoff=213 q=2.4 gain=14.0dB', 'peak cutoff=255 q=2.6 gain=-15.9dB', 'peak cutoff=342 q=2.2 gain=-12.0dB', 'peak cutoff=400 q=2.4 gain=5.5dB', 'peak cutoff=535 q=1.4 gain=-8.5dB', 'peak cutoff=641 q=2.4 gain=2.7dB', 'peak cutoff=749 q=2.2 gain=-12.7dB', 'peak cutoff=1026 q=2.4 gain=-3.5dB']}]
V19 = ('eq19', 'tune_prism19', 'cathedral_arc19', 'stair_pulse19', 'orbit_prism19')
BASS_EQ19 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=17.6dB', 'peak cutoff=38 q=1.6 gain=25.2dB', 'peak cutoff=61 q=1.8 gain=-15.2dB', 'peak cutoff=71 q=2.4 gain=-3.3dB', 'peak cutoff=88 q=1.0 gain=-7.8dB', 'peak cutoff=97 q=2.4 gain=-10.8dB', 'peak cutoff=114 q=2.4 gain=-2.3dB', 'peak cutoff=133 q=1.3 gain=12.1dB', 'peak cutoff=156 q=1.1 gain=22.2dB', 'peak cutoff=182 q=2.2 gain=-37.2dB', 'peak cutoff=213 q=2.2 gain=24.8dB', 'peak cutoff=250 q=1.8 gain=-23.5dB', 'peak cutoff=292 q=2.2 gain=11.8dB']}]
GTR_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=90 q=0.9 gain=-5.2dB', 'peak cutoff=133 q=1.2 gain=10.3dB', 'peak cutoff=156 q=1.5 gain=19.3dB', 'peak cutoff=182 q=2.2 gain=-35.8dB', 'peak cutoff=213 q=2.2 gain=29.5dB', 'peak cutoff=250 q=1.8 gain=-25.5dB', 'peak cutoff=292 q=2.2 gain=12.2dB', 'peak cutoff=342 q=2.0 gain=-15.0dB', 'peak cutoff=400 q=1.6 gain=24.4dB', 'peak cutoff=468 q=1.3 gain=-16.3dB', 'peak cutoff=547 q=1.3 gain=-7.4dB', 'peak cutoff=641 q=2.0 gain=6.9dB', 'peak cutoff=749 q=2.2 gain=-25.6dB', 'peak cutoff=877 q=2.0 gain=24.6dB', 'peak cutoff=1026 q=2.8 gain=-9.4dB', 'peak cutoff=1200 q=2.8 gain=-23.1dB', 'peak cutoff=1404 q=1.6 gain=29.2dB', 'peak cutoff=1643 q=2.0 gain=-10.8dB', 'peak cutoff=1922 q=2.2 gain=-6.3dB', 'peak cutoff=2249 q=1.6 gain=14.4dB', 'peak cutoff=2631 q=2.2 gain=-11.3dB', 'peak cutoff=3601 q=1.6 gain=6.5dB', 'peak cutoff=4213 q=2.0 gain=-9.7dB', 'peak cutoff=4930 q=1.6 gain=8.6dB', 'peak cutoff=5200 q=0.8 gain=7.0dB']}]
FLUTE_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.0 gain=-10.5dB', 'peak cutoff=400 q=2.2 gain=5.0dB', 'peak cutoff=468 q=2.0 gain=-7.5dB', 'peak cutoff=749 q=2.2 gain=-16.0dB', 'peak cutoff=877 q=2.0 gain=14.5dB', 'peak cutoff=1026 q=2.4 gain=-8.2dB', 'peak cutoff=1200 q=2.4 gain=-12.4dB', 'peak cutoff=1404 q=1.6 gain=14.2dB', 'peak cutoff=1643 q=2.2 gain=-4.8dB', 'peak cutoff=1922 q=2.2 gain=-4.4dB', 'peak cutoff=2631 q=2.2 gain=-8.0dB']}]
CLEAN_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=138 q=1.2 gain=7.2dB', 'peak cutoff=156 q=2.2 gain=5.4dB', 'peak cutoff=182 q=2.4 gain=-6.6dB', 'peak cutoff=213 q=2.0 gain=14.0dB', 'peak cutoff=255 q=2.0 gain=-11.4dB', 'peak cutoff=292 q=2.0 gain=3.9dB', 'peak cutoff=400 q=2.4 gain=3.8dB', 'peak cutoff=468 q=2.2 gain=-2.6dB', 'peak cutoff=749 q=2.2 gain=-6.5dB', 'peak cutoff=877 q=2.4 gain=5.8dB', 'peak cutoff=1200 q=2.0 gain=-7.1dB', 'peak cutoff=1404 q=1.4 gain=11.8dB']}]
LEAD_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=182 q=2.4 gain=-3.4dB', 'peak cutoff=213 q=2.2 gain=5.8dB', 'peak cutoff=250 q=1.5 gain=-6.4dB', 'peak cutoff=400 q=2.4 gain=3.8dB', 'peak cutoff=468 q=1.3 gain=-5.0dB', 'peak cutoff=547 q=1.3 gain=-3.8dB', 'peak cutoff=749 q=2.0 gain=-12.8dB', 'peak cutoff=877 q=2.0 gain=11.2dB', 'peak cutoff=1026 q=2.6 gain=-2.4dB', 'peak cutoff=1200 q=2.8 gain=-12.0dB', 'peak cutoff=1404 q=1.5 gain=15.2dB', 'peak cutoff=1643 q=2.0 gain=-5.4dB', 'peak cutoff=2249 q=1.8 gain=5.0dB']}]
DRONE_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=156 q=2.4 gain=6.0dB', 'peak cutoff=176 q=2.6 gain=-17.8dB', 'peak cutoff=213 q=2.4 gain=12.4dB', 'peak cutoff=255 q=2.6 gain=-14.4dB', 'peak cutoff=342 q=2.2 gain=-7.0dB', 'peak cutoff=400 q=2.4 gain=2.9dB', 'peak cutoff=535 q=1.4 gain=-7.4dB', 'peak cutoff=749 q=2.2 gain=-9.6dB', 'peak cutoff=1026 q=2.4 gain=-3.3dB']}]
V18 = ('eq18', 'land_still18', 'bar_weave18', 'cathedral_arc18', 'orbit_prism18')
BASS_EQ18 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=16.6dB', 'peak cutoff=38 q=1.6 gain=25.2dB', 'peak cutoff=61 q=1.8 gain=-15.4dB', 'peak cutoff=71 q=2.4 gain=-1.9dB', 'peak cutoff=88 q=1.0 gain=-11.6dB', 'peak cutoff=97 q=2.4 gain=-7.8dB', 'peak cutoff=114 q=2.4 gain=-1.2dB', 'peak cutoff=133 q=1.3 gain=14.4dB', 'peak cutoff=156 q=1.1 gain=19.0dB', 'peak cutoff=182 q=2.2 gain=-33.6dB', 'peak cutoff=213 q=2.2 gain=23.2dB', 'peak cutoff=250 q=1.8 gain=-21.8dB', 'peak cutoff=292 q=2.2 gain=9.6dB']}]
GTR_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=90 q=0.9 gain=-7.0dB', 'peak cutoff=133 q=1.2 gain=12.2dB', 'peak cutoff=156 q=1.5 gain=16.4dB', 'peak cutoff=182 q=2.2 gain=-32.2dB', 'peak cutoff=213 q=2.2 gain=27.8dB', 'peak cutoff=250 q=1.8 gain=-23.8dB', 'peak cutoff=292 q=2.2 gain=10.0dB', 'peak cutoff=342 q=2.0 gain=-11.9dB', 'peak cutoff=400 q=1.6 gain=19.6dB', 'peak cutoff=468 q=1.3 gain=-15.0dB', 'peak cutoff=547 q=1.3 gain=-7.6dB', 'peak cutoff=641 q=2.0 gain=2.6dB', 'peak cutoff=749 q=2.2 gain=-23.8dB', 'peak cutoff=877 q=2.0 gain=21.2dB', 'peak cutoff=1026 q=2.8 gain=-8.2dB', 'peak cutoff=1200 q=2.8 gain=-21.0dB', 'peak cutoff=1404 q=1.6 gain=25.3dB', 'peak cutoff=1643 q=2.0 gain=-9.4dB', 'peak cutoff=1922 q=2.2 gain=-4.2dB', 'peak cutoff=2249 q=1.6 gain=10.4dB', 'peak cutoff=2631 q=2.2 gain=-8.4dB', 'peak cutoff=3601 q=1.6 gain=4.8dB', 'peak cutoff=4213 q=2.0 gain=-8.2dB', 'peak cutoff=4930 q=1.6 gain=7.3dB', 'peak cutoff=5200 q=0.8 gain=7.6dB']}]
FLUTE_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.0 gain=-7.8dB', 'peak cutoff=400 q=2.2 gain=3.6dB', 'peak cutoff=468 q=2.0 gain=-6.6dB', 'peak cutoff=749 q=2.2 gain=-14.6dB', 'peak cutoff=877 q=2.0 gain=12.8dB', 'peak cutoff=1026 q=2.4 gain=-6.6dB', 'peak cutoff=1200 q=2.4 gain=-10.2dB', 'peak cutoff=1404 q=1.6 gain=12.0dB', 'peak cutoff=1643 q=2.2 gain=-3.6dB', 'peak cutoff=1922 q=2.2 gain=-3.0dB', 'peak cutoff=2631 q=2.2 gain=-5.4dB']}]
CLEAN_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=138 q=1.2 gain=7.2dB', 'peak cutoff=156 q=2.2 gain=5.0dB', 'peak cutoff=182 q=2.4 gain=-6.2dB', 'peak cutoff=213 q=2.0 gain=13.4dB', 'peak cutoff=255 q=2.0 gain=-11.0dB', 'peak cutoff=292 q=2.0 gain=3.5dB', 'peak cutoff=400 q=2.4 gain=3.2dB', 'peak cutoff=468 q=2.2 gain=-2.2dB', 'peak cutoff=749 q=2.2 gain=-6.0dB', 'peak cutoff=877 q=2.4 gain=4.5dB', 'peak cutoff=1200 q=2.0 gain=-7.0dB', 'peak cutoff=1404 q=1.4 gain=10.0dB']}]
LEAD_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=182 q=2.4 gain=-3.0dB', 'peak cutoff=213 q=2.2 gain=5.4dB', 'peak cutoff=250 q=1.5 gain=-6.0dB', 'peak cutoff=400 q=2.4 gain=3.2dB', 'peak cutoff=468 q=1.3 gain=-4.6dB', 'peak cutoff=547 q=1.3 gain=-3.8dB', 'peak cutoff=749 q=2.0 gain=-12.2dB', 'peak cutoff=877 q=2.0 gain=9.5dB', 'peak cutoff=1026 q=2.6 gain=-2.2dB', 'peak cutoff=1200 q=2.8 gain=-12.0dB', 'peak cutoff=1404 q=1.5 gain=13.8dB', 'peak cutoff=1643 q=2.0 gain=-4.4dB', 'peak cutoff=2249 q=1.8 gain=2.8dB']}]
DRONE_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=156 q=2.4 gain=5.6dB', 'peak cutoff=176 q=2.6 gain=-17.4dB', 'peak cutoff=213 q=2.4 gain=12.0dB', 'peak cutoff=255 q=2.6 gain=-14.0dB', 'peak cutoff=342 q=2.2 gain=-5.7dB', 'peak cutoff=400 q=2.4 gain=2.4dB', 'peak cutoff=535 q=1.4 gain=-7.4dB', 'peak cutoff=749 q=2.2 gain=-9.2dB', 'peak cutoff=1026 q=2.4 gain=-3.0dB']}]
V17 = ('eq17', 'land_still17', 'bar_weave17', 'cathedral_arc17', 'orbit_prism17')   # this round's switches: all five off is v16 byte for byte
BASS_EQ17 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=16.6dB', 'peak cutoff=38 q=1.6 gain=25.2dB', 'peak cutoff=61 q=1.8 gain=-15.4dB', 'peak cutoff=71 q=2.4 gain=-1.4dB', 'peak cutoff=88 q=1.0 gain=-12.6dB', 'peak cutoff=97 q=2.4 gain=-7.6dB', 'peak cutoff=114 q=2.4 gain=-2.0dB', 'peak cutoff=133 q=1.3 gain=14.2dB', 'peak cutoff=156 q=1.1 gain=16.0dB', 'peak cutoff=182 q=2.2 gain=-30.2dB', 'peak cutoff=213 q=2.2 gain=20.0dB', 'peak cutoff=250 q=1.8 gain=-19.6dB', 'peak cutoff=292 q=2.2 gain=7.6dB']}]
GTR_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=90 q=0.9 gain=-7.6dB', 'peak cutoff=133 q=1.2 gain=12.2dB', 'peak cutoff=156 q=1.5 gain=13.8dB', 'peak cutoff=182 q=2.2 gain=-29.4dB', 'peak cutoff=213 q=2.2 gain=25.0dB', 'peak cutoff=250 q=1.8 gain=-21.8dB', 'peak cutoff=292 q=2.2 gain=8.0dB', 'peak cutoff=342 q=2.0 gain=-9.6dB', 'peak cutoff=400 q=1.6 gain=17.4dB', 'peak cutoff=468 q=1.3 gain=-12.4dB', 'peak cutoff=547 q=1.3 gain=-6.8dB', 'peak cutoff=641 q=2.0 gain=2.4dB', 'peak cutoff=749 q=2.2 gain=-21.4dB', 'peak cutoff=877 q=2.0 gain=19.0dB', 'peak cutoff=1026 q=2.8 gain=-7.0dB', 'peak cutoff=1200 q=2.8 gain=-19.8dB', 'peak cutoff=1404 q=1.6 gain=23.6dB', 'peak cutoff=1643 q=2.0 gain=-8.8dB', 'peak cutoff=1922 q=2.2 gain=-3.6dB', 'peak cutoff=2249 q=1.6 gain=9.2dB', 'peak cutoff=2631 q=2.2 gain=-6.8dB', 'peak cutoff=3601 q=1.6 gain=4.4dB', 'peak cutoff=4213 q=2.0 gain=-6.8dB', 'peak cutoff=4930 q=1.6 gain=6.6dB', 'peak cutoff=5200 q=0.8 gain=7.2dB']}]
FLUTE_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.0 gain=-5.8dB', 'peak cutoff=468 q=2.0 gain=-4.6dB', 'peak cutoff=749 q=2.2 gain=-12.6dB', 'peak cutoff=877 q=2.0 gain=9.6dB', 'peak cutoff=1026 q=2.4 gain=-5.4dB', 'peak cutoff=1200 q=2.4 gain=-9.2dB', 'peak cutoff=1404 q=1.6 gain=10.0dB', 'peak cutoff=1643 q=2.2 gain=-3.2dB', 'peak cutoff=1922 q=2.2 gain=-2.6dB', 'peak cutoff=2631 q=2.2 gain=-4.0dB']}]
V16 = ('eq16', 'sanctuary_still', 'land_cathedral', 'bare_orbit', 'bar_weave16')   # v16's switches
BASS_EQ16 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=16.5dB', 'peak cutoff=38 q=1.6 gain=25.2dB', 'peak cutoff=61 q=1.8 gain=-15.4dB', 'peak cutoff=88 q=1.0 gain=-13.5dB', 'peak cutoff=97 q=2.4 gain=-7.2dB', 'peak cutoff=114 q=2.4 gain=-2.2dB', 'peak cutoff=133 q=1.3 gain=14.4dB', 'peak cutoff=156 q=1.1 gain=14.6dB', 'peak cutoff=182 q=2.2 gain=-24.8dB', 'peak cutoff=213 q=2.2 gain=17.4dB', 'peak cutoff=250 q=1.8 gain=-16.2dB', 'peak cutoff=292 q=2.2 gain=6.0dB']}]
GTR_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=90 q=0.9 gain=-8.2dB', 'peak cutoff=133 q=1.2 gain=12.4dB', 'peak cutoff=156 q=1.5 gain=12.4dB', 'peak cutoff=182 q=2.2 gain=-28.4dB', 'peak cutoff=213 q=2.2 gain=24.2dB', 'peak cutoff=250 q=1.8 gain=-20.8dB', 'peak cutoff=292 q=2.2 gain=6.4dB', 'peak cutoff=342 q=2.0 gain=-7.0dB', 'peak cutoff=400 q=1.6 gain=12.0dB', 'peak cutoff=468 q=1.3 gain=-10.4dB', 'peak cutoff=547 q=1.3 gain=-5.4dB', 'peak cutoff=641 q=2.0 gain=1.6dB', 'peak cutoff=749 q=2.2 gain=-19.2dB', 'peak cutoff=877 q=2.0 gain=15.4dB', 'peak cutoff=1026 q=2.8 gain=-4.2dB', 'peak cutoff=1200 q=2.8 gain=-18.4dB', 'peak cutoff=1404 q=1.6 gain=22.8dB', 'peak cutoff=1643 q=2.0 gain=-8.2dB', 'peak cutoff=1922 q=2.2 gain=-2.6dB', 'peak cutoff=2249 q=1.6 gain=7.4dB', 'peak cutoff=2631 q=2.2 gain=-4.8dB', 'peak cutoff=3601 q=1.6 gain=3.4dB', 'peak cutoff=4213 q=2.0 gain=-5.6dB', 'peak cutoff=4930 q=1.6 gain=4.8dB', 'peak cutoff=5200 q=0.8 gain=7.1dB']}]
FLUTE_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.0 gain=-3.2dB', 'peak cutoff=468 q=2.0 gain=-2.8dB', 'peak cutoff=749 q=2.2 gain=-9.8dB', 'peak cutoff=877 q=2.0 gain=6.6dB', 'peak cutoff=1026 q=2.4 gain=-2.0dB', 'peak cutoff=1200 q=2.4 gain=-6.8dB', 'peak cutoff=1404 q=1.6 gain=7.2dB', 'peak cutoff=1643 q=2.2 gain=-2.8dB', 'peak cutoff=1922 q=2.2 gain=-2.0dB', 'peak cutoff=2631 q=2.2 gain=-3.0dB']}]
V15 = ('eq15', 'land_breath', 'land_hush', 'bare_spark', 'band_drive')   # v15's switches
BASS_EQ15 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=16.4dB', 'peak cutoff=38 q=1.6 gain=25.0dB', 'peak cutoff=61 q=1.8 gain=-15.4dB', 'peak cutoff=88 q=1.0 gain=-13.6dB', 'peak cutoff=97 q=2.4 gain=-7.0dB', 'peak cutoff=114 q=2.4 gain=-2.2dB', 'peak cutoff=133 q=1.3 gain=14.6dB', 'peak cutoff=156 q=1.1 gain=13.4dB', 'peak cutoff=182 q=2.2 gain=-21.2dB', 'peak cutoff=213 q=2.2 gain=13.0dB', 'peak cutoff=250 q=1.8 gain=-13.0dB', 'peak cutoff=292 q=2.2 gain=5.6dB']}]
GTR_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=90 q=0.9 gain=-8.2dB', 'peak cutoff=133 q=1.2 gain=12.6dB', 'peak cutoff=156 q=1.5 gain=11.0dB', 'peak cutoff=182 q=2.2 gain=-25.4dB', 'peak cutoff=213 q=2.2 gain=20.8dB', 'peak cutoff=250 q=1.8 gain=-17.6dB', 'peak cutoff=292 q=2.2 gain=6.0dB', 'peak cutoff=342 q=2.0 gain=-5.4dB', 'peak cutoff=400 q=1.6 gain=10.2dB', 'peak cutoff=468 q=1.3 gain=-8.0dB', 'peak cutoff=547 q=1.3 gain=-4.0dB', 'peak cutoff=641 q=2.0 gain=1.6dB', 'peak cutoff=749 q=2.2 gain=-15.4dB', 'peak cutoff=877 q=2.0 gain=12.4dB', 'peak cutoff=1026 q=2.8 gain=-3.2dB', 'peak cutoff=1200 q=2.8 gain=-16.8dB', 'peak cutoff=1404 q=1.6 gain=22.0dB', 'peak cutoff=1643 q=2.0 gain=-8.2dB', 'peak cutoff=1922 q=2.2 gain=-2.2dB', 'peak cutoff=2249 q=1.6 gain=5.5dB', 'peak cutoff=2631 q=2.2 gain=-3.6dB', 'peak cutoff=3601 q=1.6 gain=2.6dB', 'peak cutoff=4213 q=2.0 gain=-4.8dB', 'peak cutoff=4930 q=1.6 gain=3.4dB', 'peak cutoff=5200 q=0.8 gain=6.8dB']}]
V14 = ('eq14', 'land_crown', 'bare_bloom', 'climb_pulse', 'mid_lift')   # v14's switches
BASS_EQ14 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=15.0dB', 'peak cutoff=38 q=1.6 gain=25.4dB', 'peak cutoff=61 q=1.8 gain=-15.5dB', 'peak cutoff=88 q=1.0 gain=-12.6dB', 'peak cutoff=97 q=2.4 gain=-8.2dB', 'peak cutoff=114 q=2.4 gain=-3.8dB', 'peak cutoff=133 q=1.3 gain=13.8dB', 'peak cutoff=156 q=1.1 gain=12.2dB', 'peak cutoff=182 q=2.2 gain=-19.0dB', 'peak cutoff=213 q=2.2 gain=11.2dB', 'peak cutoff=250 q=1.8 gain=-13.2dB', 'peak cutoff=292 q=2.2 gain=6.4dB']}]
KICK_EQ14 = [{'type': 'eq', 'bands': ['lowshelf cutoff=42 gain=8.3dB', 'peak cutoff=38 q=1.5 gain=24.8dB', 'peak cutoff=61 q=1.6 gain=-14.5dB']}]
GTR_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=90 q=0.9 gain=-7.4dB', 'peak cutoff=133 q=1.2 gain=12.2dB', 'peak cutoff=156 q=1.5 gain=9.8dB', 'peak cutoff=182 q=2.2 gain=-19.6dB', 'peak cutoff=213 q=2.2 gain=18.2dB', 'peak cutoff=250 q=1.8 gain=-17.4dB', 'peak cutoff=292 q=2.2 gain=7.2dB', 'peak cutoff=342 q=2.0 gain=-6.0dB', 'peak cutoff=400 q=1.6 gain=12.2dB', 'peak cutoff=468 q=1.3 gain=-8.0dB', 'peak cutoff=547 q=1.3 gain=-4.0dB', 'peak cutoff=641 q=2.0 gain=4.2dB', 'peak cutoff=749 q=2.2 gain=-14.2dB', 'peak cutoff=877 q=2.0 gain=12.4dB', 'peak cutoff=1026 q=2.8 gain=-3.2dB', 'peak cutoff=1200 q=2.8 gain=-15.6dB', 'peak cutoff=1404 q=1.6 gain=19.8dB', 'peak cutoff=1643 q=2.0 gain=-8.4dB', 'peak cutoff=1922 q=2.0 gain=-2.4dB', 'peak cutoff=2249 q=1.6 gain=6.8dB', 'peak cutoff=2631 q=2.2 gain=-4.4dB', 'peak cutoff=3601 q=1.8 gain=3.4dB', 'peak cutoff=4213 q=1.8 gain=-7.6dB', 'peak cutoff=4930 q=1.6 gain=4.2dB', 'peak cutoff=5200 q=0.8 gain=5.8dB']}]
LEAD_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=1.5 gain=-7.0dB', 'peak cutoff=468 q=1.3 gain=-5.0dB', 'peak cutoff=547 q=1.3 gain=-4.0dB', 'peak cutoff=749 q=2.0 gain=-13.4dB', 'peak cutoff=877 q=2.0 gain=8.8dB', 'peak cutoff=1026 q=2.6 gain=-3.2dB', 'peak cutoff=1200 q=2.8 gain=-13.6dB', 'peak cutoff=1404 q=1.5 gain=16.4dB', 'peak cutoff=1643 q=2.0 gain=-6.2dB', 'peak cutoff=1922 q=2.0 gain=-2.2dB', 'peak cutoff=2249 q=1.8 gain=4.4dB']}]
LEAD2_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.0 gain=10.8dB', 'peak cutoff=250 q=1.8 gain=-8.8dB', 'peak cutoff=749 q=2.0 gain=-6.8dB', 'peak cutoff=1200 q=2.8 gain=-11.0dB']}]
DRONE_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=156 q=2.4 gain=7.4dB', 'peak cutoff=176 q=2.6 gain=-18.8dB', 'peak cutoff=213 q=2.4 gain=17.2dB', 'peak cutoff=255 q=2.6 gain=-17.8dB', 'peak cutoff=342 q=2.2 gain=-7.0dB', 'peak cutoff=535 q=1.4 gain=-7.8dB', 'peak cutoff=749 q=2.2 gain=-10.4dB', 'peak cutoff=1026 q=2.4 gain=-3.8dB']}]
CLEAN_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=138 q=1.2 gain=6.8dB', 'peak cutoff=156 q=2.2 gain=6.2dB', 'peak cutoff=182 q=2.4 gain=-6.4dB', 'peak cutoff=213 q=2.0 gain=15.8dB', 'peak cutoff=255 q=2.0 gain=-14.2dB', 'peak cutoff=292 q=2.0 gain=6.4dB', 'peak cutoff=749 q=2.2 gain=-6.6dB', 'peak cutoff=1200 q=2.0 gain=-8.4dB', 'peak cutoff=1404 q=1.4 gain=12.8dB']}]
FLUTE_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.0 gain=-6.0dB', 'peak cutoff=468 q=2.0 gain=-5.8dB', 'peak cutoff=749 q=2.2 gain=-10.2dB', 'peak cutoff=877 q=2.0 gain=7.4dB', 'peak cutoff=1026 q=2.4 gain=-3.6dB', 'peak cutoff=1200 q=2.4 gain=-9.2dB', 'peak cutoff=1404 q=1.6 gain=11.4dB', 'peak cutoff=1643 q=2.2 gain=-5.0dB', 'peak cutoff=1922 q=2.2 gain=-3.8dB', 'peak cutoff=2631 q=2.2 gain=-5.2dB']}]
V13 = ('eq13', 'land_eb', 'land_choir', 'bare_prism', 'stair_arc')   # v13's switches
BASS_EQ13 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=14.8dB', 'peak cutoff=38 q=1.6 gain=25.0dB', 'peak cutoff=61 q=1.8 gain=-15.0dB', 'peak cutoff=88 q=1.0 gain=-13.0dB', 'peak cutoff=97 q=2.4 gain=-6.0dB', 'peak cutoff=114 q=2.4 gain=-1.6dB', 'peak cutoff=133 q=1.3 gain=15.0dB', 'peak cutoff=156 q=1.1 gain=9.8dB', 'peak cutoff=182 q=2.2 gain=-13.0dB', 'peak cutoff=213 q=2.2 gain=6.8dB', 'peak cutoff=250 q=1.8 gain=-8.0dB', 'peak cutoff=292 q=2.2 gain=2.4dB']}]
KICK_EQ13 = [{'type': 'eq', 'bands': ['lowshelf cutoff=42 gain=8.0dB', 'peak cutoff=38 q=1.5 gain=24.4dB', 'peak cutoff=61 q=1.6 gain=-14.0dB']}]
GTR_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=90 q=0.9 gain=-7.8dB', 'peak cutoff=133 q=1.2 gain=13.2dB', 'peak cutoff=156 q=1.5 gain=7.2dB', 'peak cutoff=182 q=2.2 gain=-18.4dB', 'peak cutoff=213 q=2.2 gain=14.4dB', 'peak cutoff=250 q=1.8 gain=-12.6dB', 'peak cutoff=292 q=2.2 gain=3.0dB', 'peak cutoff=342 q=2.0 gain=-3.2dB', 'peak cutoff=400 q=1.6 gain=6.0dB', 'peak cutoff=468 q=1.3 gain=-4.4dB', 'peak cutoff=547 q=1.3 gain=-2.6dB', 'peak cutoff=641 q=2.0 gain=1.4dB', 'peak cutoff=749 q=2.2 gain=-11.0dB', 'peak cutoff=877 q=2.0 gain=9.6dB', 'peak cutoff=1026 q=2.8 gain=-1.6dB', 'peak cutoff=1200 q=2.8 gain=-13.2dB', 'peak cutoff=1404 q=1.6 gain=16.8dB', 'peak cutoff=1643 q=2.0 gain=-6.2dB', 'peak cutoff=2249 q=1.6 gain=3.6dB', 'peak cutoff=2631 q=2.2 gain=-1.6dB', 'peak cutoff=4213 q=1.8 gain=-2.0dB', 'peak cutoff=5200 q=0.8 gain=6.4dB']}]
LEAD_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=1.5 gain=-4.8dB', 'peak cutoff=468 q=1.3 gain=-3.2dB', 'peak cutoff=547 q=1.3 gain=-3.2dB', 'peak cutoff=749 q=2.0 gain=-10.8dB', 'peak cutoff=877 q=2.0 gain=6.4dB', 'peak cutoff=1026 q=2.6 gain=-1.6dB', 'peak cutoff=1200 q=2.8 gain=-11.2dB', 'peak cutoff=1404 q=1.5 gain=12.2dB', 'peak cutoff=1643 q=2.0 gain=-4.0dB', 'peak cutoff=2249 q=1.8 gain=1.8dB']}]
LEAD2_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.0 gain=7.8dB', 'peak cutoff=250 q=1.8 gain=-6.4dB', 'peak cutoff=749 q=2.0 gain=-5.2dB', 'peak cutoff=1200 q=2.8 gain=-9.0dB']}]
DRONE_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=156 q=2.4 gain=4.0dB', 'peak cutoff=176 q=2.6 gain=-13.8dB', 'peak cutoff=213 q=2.4 gain=13.0dB', 'peak cutoff=255 q=2.6 gain=-12.8dB', 'peak cutoff=342 q=2.2 gain=-4.0dB', 'peak cutoff=535 q=1.4 gain=-7.0dB', 'peak cutoff=749 q=2.2 gain=-8.0dB', 'peak cutoff=1026 q=2.4 gain=-2.2dB']}]
CLEAN_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=138 q=1.2 gain=7.4dB', 'peak cutoff=156 q=2.2 gain=3.4dB', 'peak cutoff=182 q=2.4 gain=-1.8dB', 'peak cutoff=213 q=2.0 gain=11.8dB', 'peak cutoff=255 q=2.0 gain=-9.6dB', 'peak cutoff=292 q=2.0 gain=2.6dB', 'peak cutoff=749 q=2.2 gain=-4.6dB', 'peak cutoff=1200 q=2.0 gain=-6.2dB', 'peak cutoff=1404 q=1.4 gain=8.4dB']}]
FLUTE_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.0 gain=-3.2dB', 'peak cutoff=468 q=2.0 gain=-2.8dB', 'peak cutoff=749 q=2.2 gain=-7.8dB', 'peak cutoff=877 q=2.0 gain=5.0dB', 'peak cutoff=1026 q=2.4 gain=-2.0dB', 'peak cutoff=1200 q=2.4 gain=-6.8dB', 'peak cutoff=1404 q=1.6 gain=7.2dB', 'peak cutoff=1643 q=2.2 gain=-2.8dB', 'peak cutoff=1922 q=2.2 gain=-2.0dB', 'peak cutoff=2631 q=2.2 gain=-3.0dB']}]
V12 = ('sub1', 'land_bass', 'bare_flute', 'climb_var', 'land_var')   # v12's switches
BASS_EQ12 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=14.5dB', 'peak cutoff=38 q=1.6 gain=24.2dB', 'peak cutoff=61 q=1.8 gain=-14.8dB', 'peak cutoff=88 q=1.0 gain=-13.0dB', 'peak cutoff=97 q=2.4 gain=-4.8dB', 'peak cutoff=133 q=1.3 gain=15.0dB', 'peak cutoff=156 q=1.0 gain=7.8dB', 'peak cutoff=182 q=2.2 gain=-8.4dB', 'peak cutoff=213 q=2.4 gain=3.4dB', 'peak cutoff=250 q=1.8 gain=-7.0dB']}]
KICK_EQ12 = [{'type': 'eq', 'bands': ['lowshelf cutoff=42 gain=8.0dB', 'peak cutoff=38 q=1.5 gain=23.8dB', 'peak cutoff=61 q=1.6 gain=-14.0dB']}]
GTR_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=90 q=0.9 gain=-7.8dB', 'peak cutoff=133 q=1.2 gain=13.0dB', 'peak cutoff=156 q=1.5 gain=4.8dB', 'peak cutoff=182 q=2.2 gain=-13.8dB', 'peak cutoff=213 q=2.4 gain=10.8dB', 'peak cutoff=250 q=1.8 gain=-11.5dB', 'peak cutoff=342 q=2.0 gain=-2.4dB', 'peak cutoff=400 q=1.6 gain=2.2dB', 'peak cutoff=468 q=1.3 gain=-3.4dB', 'peak cutoff=547 q=1.3 gain=-2.2dB', 'peak cutoff=749 q=2.2 gain=-9.2dB', 'peak cutoff=877 q=2.0 gain=8.2dB', 'peak cutoff=1200 q=2.8 gain=-11.0dB', 'peak cutoff=1404 q=1.6 gain=14.8dB', 'peak cutoff=1643 q=2.0 gain=-4.8dB', 'peak cutoff=2249 q=1.6 gain=2.2dB', 'peak cutoff=4213 q=1.8 gain=-1.8dB', 'peak cutoff=5200 q=0.8 gain=6.0dB']}]
LEAD_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=1.5 gain=-4.5dB', 'peak cutoff=468 q=1.3 gain=-2.8dB', 'peak cutoff=547 q=1.3 gain=-3.0dB', 'peak cutoff=749 q=2.0 gain=-9.6dB', 'peak cutoff=877 q=2.0 gain=5.2dB', 'peak cutoff=1200 q=2.8 gain=-9.2dB', 'peak cutoff=1404 q=1.5 gain=9.6dB', 'peak cutoff=1643 q=2.0 gain=-3.6dB']}]
LEAD2_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.0 gain=6.8dB', 'peak cutoff=250 q=1.8 gain=-6.0dB', 'peak cutoff=749 q=2.0 gain=-4.5dB', 'peak cutoff=1200 q=2.8 gain=-7.6dB']}]
DRONE_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=176 q=2.6 gain=-9.8dB', 'peak cutoff=213 q=2.4 gain=12.2dB', 'peak cutoff=255 q=2.6 gain=-12.2dB', 'peak cutoff=342 q=2.2 gain=-3.2dB', 'peak cutoff=535 q=1.4 gain=-6.5dB', 'peak cutoff=749 q=2.2 gain=-7.5dB']}]
CLEAN_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=138 q=1.2 gain=7.4dB', 'peak cutoff=213 q=2.0 gain=10.2dB', 'peak cutoff=255 q=2.0 gain=-9.0dB', 'peak cutoff=749 q=2.2 gain=-3.8dB', 'peak cutoff=1200 q=2.0 gain=-4.8dB', 'peak cutoff=1404 q=1.4 gain=6.2dB']}]
FLUTE_GAIN = '-5.8dB'
FLUTE_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=749 q=2.2 gain=-6.5dB', 'peak cutoff=877 q=2.0 gain=3.0dB', 'peak cutoff=1200 q=2.2 gain=-4.5dB', 'peak cutoff=1404 q=1.5 gain=3.8dB']}]
V11 = ('sub2', 'land_breathe', 'wt_133', 'bare_lift', 'stair_var')   # v11's switches
BASS_EQ11 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=13dB', 'peak cutoff=38 q=1.5 gain=21.5dB', 'peak cutoff=64 q=1.5 gain=-13.5dB', 'peak cutoff=88 q=0.9 gain=-13.2dB', 'peak cutoff=133 q=1.3 gain=13.5dB', 'peak cutoff=155 q=0.9 gain=6.2dB', 'peak cutoff=182 q=1.8 gain=-3.2dB', 'peak cutoff=250 q=1.5 gain=-5.5dB']}]
KICK_EQ11 = [{'type': 'eq', 'bands': ['lowshelf cutoff=42 gain=7dB', 'peak cutoff=38 q=1.4 gain=21.5dB', 'peak cutoff=64 q=1.2 gain=-13.2dB']}]
GTR_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=90 q=0.9 gain=-7.8dB', 'peak cutoff=133 q=1.2 gain=10.5dB', 'peak cutoff=155 q=1.5 gain=2.2dB', 'peak cutoff=182 q=1.6 gain=-7.6dB', 'peak cutoff=213 q=1.6 gain=5dB', 'peak cutoff=250 q=1.5 gain=-10dB', 'peak cutoff=468 q=1.3 gain=-2.8dB', 'peak cutoff=547 q=1.3 gain=-2.2dB', 'peak cutoff=749 q=1.4 gain=-5.4dB', 'peak cutoff=877 q=1.8 gain=3.8dB', 'peak cutoff=1200 q=2.8 gain=-8.2dB', 'peak cutoff=1404 q=1.6 gain=12.0dB', 'peak cutoff=1643 q=2.0 gain=-3.2dB', 'peak cutoff=5200 q=0.8 gain=5.4dB']}]
LEAD_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=1.5 gain=-4dB', 'peak cutoff=468 q=1.3 gain=-2.5dB', 'peak cutoff=547 q=1.3 gain=-3dB', 'peak cutoff=749 q=1.2 gain=-6.0dB', 'peak cutoff=1200 q=2.8 gain=-7.2dB', 'peak cutoff=1404 q=1.5 gain=7.6dB', 'peak cutoff=1643 q=2.0 gain=-2.2dB']}]
LEAD2_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=1.4 gain=4.5dB', 'peak cutoff=250 q=1.6 gain=-5dB', 'peak cutoff=1200 q=2.8 gain=-6.4dB']}]
DRONE_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=176 q=2.4 gain=-8.0dB', 'peak cutoff=213 q=1.8 gain=9.5dB', 'peak cutoff=255 q=2.6 gain=-11.5dB', 'peak cutoff=535 q=1.4 gain=-6.5dB', 'peak cutoff=720 q=1.4 gain=-5.5dB']}]
CLEAN_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=138 q=1.2 gain=5.5dB', 'peak cutoff=213 q=1.2 gain=7dB', 'peak cutoff=255 q=1.8 gain=-8.5dB', 'peak cutoff=1200 q=2.0 gain=-3.5dB', 'peak cutoff=1404 q=1.4 gain=4.5dB']}]
V10 = ('sub3', 'land_ab3', 'bare_voice', 'noland_soar', 'riff_var')   # v10's switches
BASS_EQ10 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=13dB', 'peak cutoff=38 q=1.5 gain=18dB', 'peak cutoff=66 q=1.5 gain=-9.5dB', 'peak cutoff=80 q=0.9 gain=-10.5dB', 'peak cutoff=133 q=1.1 gain=9dB', 'peak cutoff=155 q=0.75 gain=4.5dB', 'peak cutoff=250 q=1.5 gain=-5.5dB']}]
KICK_EQ10 = [{'type': 'eq', 'bands': ['lowshelf cutoff=42 gain=7dB', 'peak cutoff=38 q=1.4 gain=18dB', 'peak cutoff=68 q=1.2 gain=-9.5dB']}]
GTR_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=85 q=0.8 gain=-5.5dB', 'peak cutoff=133 q=1.0 gain=6.8dB', 'peak cutoff=182 q=1.6 gain=-5.5dB', 'peak cutoff=213 q=1.6 gain=5dB', 'peak cutoff=250 q=1.5 gain=-10dB', 'peak cutoff=468 q=1.3 gain=-2.8dB', 'peak cutoff=547 q=1.3 gain=-2.2dB', 'peak cutoff=749 q=1.3 gain=-3.2dB', 'peak cutoff=1200 q=2.0 gain=-3.2dB', 'peak cutoff=1404 q=1.3 gain=6.8dB', 'peak cutoff=4930 q=0.9 gain=4.2dB']}]
LEAD_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=1.5 gain=-4dB', 'peak cutoff=468 q=1.3 gain=-2.5dB', 'peak cutoff=547 q=1.3 gain=-3dB', 'peak cutoff=749 q=1.2 gain=-4.5dB', 'peak cutoff=1200 q=2.0 gain=-3dB', 'peak cutoff=1404 q=1.4 gain=3.2dB']}]
LEAD2_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=1.4 gain=4.5dB', 'peak cutoff=250 q=1.6 gain=-5dB', 'peak cutoff=1200 q=2.0 gain=-2.5dB']}]
DRONE_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=176 q=2.8 gain=-6dB', 'peak cutoff=213 q=1.8 gain=9.5dB', 'peak cutoff=255 q=2.6 gain=-11.5dB', 'peak cutoff=535 q=1.4 gain=-6.5dB', 'peak cutoff=720 q=1.4 gain=-5.5dB']}]
CLEAN_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=1.2 gain=7dB', 'peak cutoff=255 q=1.8 gain=-8.5dB', 'peak cutoff=1404 q=1.4 gain=4dB']}]
V9 = ('sub4', 'land_213', 'land_ab', 'noland_drive', 'bare_deep')   # v9's switches
BASS_EQ9 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=11dB', 'peak cutoff=38 q=1.1 gain=14dB', 'peak cutoff=68 q=1.5 gain=-6.5dB', 'peak cutoff=80 q=0.9 gain=-9dB', 'peak cutoff=133 q=1.2 gain=5.5dB', 'peak cutoff=155 q=0.75 gain=3.5dB']}]
KICK_EQ9 = [{'type': 'eq', 'bands': ['lowshelf cutoff=44 gain=6.5dB', 'peak cutoff=38 q=1.1 gain=15dB', 'peak cutoff=74 q=1.1 gain=-7.5dB']}]
GTR_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=85 q=0.8 gain=-5dB', 'peak cutoff=133 q=1.0 gain=3.5dB', 'peak cutoff=213 q=1.6 gain=4.5dB', 'peak cutoff=260 q=1.8 gain=-4.2dB', 'peak cutoff=5500 q=0.8 gain=2.5dB']}]
LEAD_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=750 q=1.3 gain=-2.5dB']}]
LEAD2_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=1.4 gain=4dB']}]
DRONE_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=264 q=2.4 gain=-4.5dB']}]
CLEAN_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=1.2 gain=6.5dB', 'peak cutoff=264 q=2.0 gain=-3dB']}]
CLEAN_LAND_UP, BARE_PIPE_DB9 = 4.5, 7.5
V8 = ('fifth_bar1', 'land_bloom', 'bare_shimmer', 'sub5', 'fill133')   # v8's switches
BASS_EQ8 = [{'type': 'eq', 'bands': ['lowshelf cutoff=42 gain=8.5dB', 'peak cutoff=38 q=1.2 gain=9dB', 'peak cutoff=74 q=1.5 gain=-9.5dB', 'peak cutoff=155 q=0.75 gain=3.5dB']}]
KICK_EQ8 = [{'type': 'eq', 'bands': ['lowshelf cutoff=44 gain=6.5dB', 'peak cutoff=38 q=1.1 gain=11dB', 'peak cutoff=74 q=1.5 gain=-5.5dB']}]
CLEAN_LAND_GAIN = '-7dB'
BARE_PIPE_DB = 5.0                             # dB pipe lifts on its lane during nine against eight only (bare_shimmer)
V7 = ('wide', 'answer', 'lift2', 'c5pure', 'glide')   # v7's switches
BASS_EQ7 = [{'type': 'eq', 'bands': ['lowshelf cutoff=42 gain=5.5dB', 'peak cutoff=78 q=1.1 gain=-4.5dB', 'peak cutoff=155 q=0.75 gain=3dB']}]
KICK_EQ7 = [{'type': 'eq', 'bands': ['lowshelf cutoff=46 gain=5dB', 'peak cutoff=38 q=0.9 gain=5dB', 'peak cutoff=82 q=1.2 gain=-2.5dB']}]
LIFT2_DB, GLIDE_DB = 3.0, 6.0                  # dB lead2 lifts in landing bloom; dB pipe fades up from over bars 1-6
V6 = ('margin', 'cut', 'crown', 'bloom', 'room')   # v6's switches
BASS_EQ = [{'type': 'eq', 'bands': ['lowshelf cutoff=44 gain=3.5dB', 'peak cutoff=78 q=1.1 gain=-2.5dB', 'peak cutoff=165 q=0.8 gain=2.5dB']}]
KICK_EQ = [{'type': 'eq', 'bands': ['lowshelf cutoff=46 gain=3.5dB']}]
LEAD2_GAIN = '-8dB'
V5 = ('ride', 'through', 'fifth', 'turn', 'stops')   # v5's switches
FIFTH_PATCH = {'fl-fifth': {'extends': 'hammond-b3', 'synth': {'layers': [{'type': 'additive', 'partials': [[1, 1], [1.5, 0.5], [2, 0.6], [3, 0.25], [4, 0.3]], 'damp': 0}]}}}   # Hammond for the landing: no 0.5 sub-octave, fifth drawbars 1.5 & 3 restored
STAIR_TRIM = 3.0                               # dB bass trims on a lane during the stair when through is on (keeps 71 to 97 Hz under +6 dB)
V4 = ('pad', 'tune', 'top', 'ride')            # this round's switches (pad and ride ship off; pad needs through): --without-tune --without-top is v3 byte for byte
V3 = ('through', 'drone', 'bus')                   # this round's switches: all three off is v2 byte for byte
LIFT = 0                                       # dB the pipe's stair comes up where the band plays over it under --with-through (v3: 5)
KIT = ('kick', 'snare', 'metal', 'toms')
PIPE_GAIN, FADE = '-25dB', 12                  # the pipe's level (at -20 it read -14.3 dBFS alone, 2.7 under the band: the aim is 8); dB the last section falls away by


def name(midi):
    return f'{NAMES[midi % 12]}{midi // 12 - 1}'


def bell(midi):
    """The illusion's loudness by height: nothing at F1 and F6, full in the middle (dB)."""
    w = math.sin(math.pi * (midi - F1) / (12 * VOICES)) ** 2
    return max(-30.0, 20 * math.log10(max(w, 1e-6)))


def build():
    T = {k: [] for k in list(GAIN) + (['pipe'] if ON['pipe'] else []) + (['drone'] if ON['fifth'] and ON['drone'] else []) + (['lead2'] if ON['crown'] or ON['bloom'] or ON['answer'] or ON['land_ab'] else []) + (['clean'] if ON['land_bloom'] or ON['bare_shimmer'] or ON['bare_deep'] or ON['wt_133'] else []) + (['flute'] if ON['bare_flute'] or ON['land_var'] or ON['bare_prism'] or ON['land_choir'] else [])}
    def note(tr, at, length, pitch, vel=0.9, **more):               # at and length in beats
        T[tr].append({'at': round(at, 4), 'len': round(length, 4), 'pitch': pitch if isinstance(pitch, str) else name(pitch), 'vel': vel, **more})
    bar0 = 0
    for title, bars, kind in FORM:
        s0 = bar0 * 4
        steps = bars * BAR // STEP                                  # a phrase of nine bars is 48 steps: eight flights
        # ---- the stair
        if kind != 'land':
            for n in range(steps):
                at, k = s0 + n * STEP / 4, n % FLIGHT
                fade = 1 - n / steps if kind == 'end' else 1
                gap = ON['gaps'] and kind in BAND and n * STEP / 4 >= (bars - GAP) * 4   # the band has stopped: the stair is alone
                for v in range(VOICES):                             # the organ: every octave at once
                    p = F1 + 12 * v + 2 * k
                    if bell(p) > -29 and ON['pipe'] and (kind in ('organ', 'end') or gap):   # alone, the stair is the pipe's: the bell as written
                        note('pipe', at, 0.7, p, 0.8, gain=f"{bell(p) - (FADE * n / steps if kind == 'end' else 0):.1f}dB")
                    elif bell(p) > -29 and ON['pipe'] and ON['through'] and kind in BAND:   # with the band it is the pipe's too, F3 up only (leave F1/F2 to the bass)
                        if v >= 2:
                            note('pipe', at, 0.7, p, 0.8, gain=f'{bell(p) + LIFT:.1f}dB')
                    elif bell(p) > -29:
                        note('organ', at, 0.7, p, round(0.8 * (0.35 + 0.65 * fade), 3), gain=f'{bell(p):.1f}dB')
                def window(tr):
                    low, fall = (29, 2) if tr == 'bass' and ON['low'] else FALLS[tr]
                    return low + 2 * k + (12 if k < fall else 0)
                if gap:
                    continue
                if ON['ride'] and kind in ('bare', 'climb'):        # the ride says the steps where the kit had only a hat on the beat (soft in climbing's first half)
                    note('metal', at, 0.7, 'rd', 0.4 if kind == 'climb' and n < steps // 2 else 0.55)
                if kind in ('climb', 'riff', 'tune', 'bare', 'both'):
                    bp_w = window('bass') + (12 if (ON['bare_lift'] and kind == 'bare' and k == 0 and (n // FLIGHT) % 2 == 1) or (ON['climb_var'] and kind == 'tune' and k == 0 and (n // FLIGHT) % 4 == 2) or (ON['climb_var'] and kind in ('riff', 'both') and n >= steps // 2 and k == 3 and (n // FLIGHT) % 2 == 1) else 0)
                    b_vel_bw = (0.72 if int(n * STEP // BAR) % 2 == 0 else 0.96) if (ON['bar_weave16'] and kind == 'climb') else (0.9 if k == 0 else 0.82)
                    note('bass', at, 0.7, bp_w, b_vel_bw)
                    if ON['wt_133'] and kind in ('riff', 'both'):   # clean whole-tone low-mid anchor A2..G3 in heavy band sections only (keeps sec 3 tune separate from sec 1 climb!; 0 fifths!)
                        note('clean', at, 0.68, window('bass') + 12, 0.84 if k == 0 else 0.72)
                    if ON['stair_arc'] and kind in ('riff', 'tune', 'both') and k in (0, 3) and (int(n * STEP // BAR) % 4 == 1):
                        cp_s = 65 + 2 * k                           # high whole-tone major-third clean harmonic dyad on bar 2 of 4 (fifth.py 0.0!)
                        note('clean', at, 0.65, f'{name(cp_s)},{name(cp_s + 4)}', 0.64)
                    if ON['mid_lift'] and kind in ('riff', 'tune', 'both'):   # 4-bar progressive whole-tone G3/A3/B3 (196-247 Hz) clean counter-figure filling band-alone 213 Hz & lifting barvariety (fifth.py 0.0!)
                        b_ml = int(n * STEP // BAR) % 4
                        if b_ml in (0, 2) and k in (1, 4):
                            note('clean', at, 0.68, 57 if (b_ml == 0 and k == 1) or (b_ml == 2 and k == 4) else 55, 0.78)
                        elif b_ml == 3 and k in (1, 2, 4, 5):
                            note('clean', at, 0.65, (55, 57, 59, 57)[(1, 2, 4, 5).index(k)], 0.76)
                    if ON['band_drive'] and kind in ('riff', 'both'):         # 4-bar alternating single-voice orchestration contrast (bar 1 high lead2 stab, bar 3 bright clean upper fifth-free dyad; zero chord smear -> lifts orchestration & harmony barvariety! fifth.py 0.0!)
                        b_bd = int(n * STEP // BAR) % 4
                        if b_bd == 1 and k in (1, 4):
                            note('lead2', at, 0.55, 77 + 2 * k, 0.64)
                        elif b_bd == 3 and k in (2, 5):
                            note('clean', at, 0.55, f'{name(67 + 2 * (k - 2))},{name(71 + 2 * (k - 2))}', 0.66)
                    if ON['bar_weave16'] and kind in ('riff', 'tune', 'both'):   # odd-bar-only staccato whole-tone clean/lead2 flashes on 3-sixteenth grid (lifts harmony, orch & bv >= 85 & pulls sec 3 < 0.40! fifth.py 0.0!)
                        b_bw = int(n * STEP // BAR)
                        if b_bw % 2 == 1:
                            if b_bw % 4 == 1 and k in (0, 3):
                                note('clean', at, 0.38, 'G4,B4,D#5', 0.80)
                                if kind == 'tune' and k == 3:
                                    note('lead2', at, 0.50, 75, 0.68)
                            elif b_bw % 4 == 3 and k in (1, 4):
                                note('clean', at, 0.38, 'A4,C#5,F5', 0.80)
                                if kind == 'tune' and k == 4:
                                    note('lead2', at, 0.50, 77, 0.68)
                            if ON['bar_weave17'] and kind in ('riff', 'tune') and k == 2:
                                note('snare', at + 0.25, 0.16, 'ss', 0.58)
                                note('toms', at + 0.50, 0.20, 't1' if b_bw % 4 == 1 else 't2', 0.62)
                            if ON['bar_weave18'] and kind in ('riff', 'tune', 'both') and k in (1, 4):
                                note('snare', at + 0.25, 0.15, 'ss', 0.56 if kind == 'tune' else 0.74)
                                note('metal', at + 0.25, 0.15, 'h', 0.48 if kind == 'tune' else 0.66)
                                if kind == 'both':
                                    note('toms', at + 0.50, 0.20, 't1' if b_bw % 4 == 1 else 't2', 0.66)
                            if ON['bar_weave18'] and kind in ('riff', 'both') and k == 2:
                                note('snare', at + 0.25, 0.15, 'ss', 0.72)
                                note('metal', at + 0.25, 0.15, 'h', 0.64)
                            if ON['bar_weave18'] and kind == 'tune' and k == 2:
                                note('clean', at, 0.42, 'G4,B4,D#5', 0.84)
                                note('flute', at, 0.48, 'G5,B5,D#6', 0.74)
                        if ON['tune_prism19'] and kind == 'tune':
                            if b_bw % 2 == 1 and k in (0, 2, 4):
                                note('snare', at + 0.25, 0.15, 'ss', 0.72)
                                note('metal', at + 0.25, 0.15, 'h', 0.62)
                                if k in (0, 4):
                                    note('toms', at + 0.25, 0.18, 't1' if k == 0 else 't2', 0.64)
                        if ON['stair_pulse19'] and kind in ('riff', 'both') and b_bw % 2 == 1:
                            if k in (0, 2, 4):
                                note('snare', at + 0.25, 0.15, 'ss', 0.72)
                                note('metal', at + 0.25, 0.15, 'h', 0.62)
                            if k == 0 and b_bw % 4 == 1:
                                note('clean', at, 0.45, 'F4,A4,C#5', 0.78)
                            elif k == 3 and b_bw % 4 == 3:
                                note('clean', at, 0.45, 'G4,B4,D#5', 0.78)
                        if ON['stair_sync20'] and kind in ('riff', 'tune', 'both') and b_bw % 2 == 1 and k in (1, 3, 5):
                            note('clean', at, 0.34, 'G4,B4,D#5' if (b_bw % 4 == 1) else 'A4,C#5,F5', 0.84)
                            note('flute', at, 0.32, 'G5,B5,D#6' if (b_bw % 4 == 1) else 'A5,C#6,F6', 0.70)
                            if (b_bw % 4 == 1 and k == 1) or (b_bw % 4 == 3 and k == 3):
                                note('snare', at, 0.14, 'ss', 0.68)
                                note('metal', at, 0.14, 'h', 0.58)
                        if ON['climb_spark20'] and kind == 'riff' and b_bw % 2 == 1 and k in (1, 3, 5):
                            if b_bw % 4 == 1 and k in (1, 5):
                                note('flute', at, 0.42, 'G5,B5,D#6' if k == 1 else 'B5,D#6', 0.76)
                                if k == 1:
                                    note('lead2', at, 0.42, 75, 0.70)
                            elif b_bw % 4 == 3 and k in (3, 5):
                                note('flute', at, 0.42, 'A5,C#6,F6' if k == 3 else 'C#6,F6', 0.76)
                                if k == 3:
                                    note('lead2', at, 0.42, 77, 0.70)
                        if ON['flight_weave21'] and kind == 'tune' and b_bw % 4 == 3 and k in (2, 4):
                            note('clean', at, 0.36, 'A4,C#5,F5' if k == 2 else 'G4,B4,D#5', 0.76)
                            note('flute', at, 0.36, 'F5,A5,C#6' if k == 2 else 'G5,B5,D#6', 0.72)
                        if ON['return_prism22'] and kind == 'both' and b_bw % 2 == 1 and k in (0, 4):
                            if b_bw % 4 == 1:
                                note('flute', at, 0.44, 'G5,B5,D#6', 0.72)
                            else:
                                note('clean', at, 0.44, 'A4,C#5,F5', 0.76)
                        if ON['stair_spark23'] and kind == 'tune' and b_bw % 4 == 2 and k in (1, 5):
                            note('flute', at, 0.44, 'G5,B5,D#6' if k == 1 else 'A5,C#6,F6', 0.68)
                            note('clean', at, 0.40, 'G4,B4,D#5' if k == 1 else 'A4,C#5,F5', 0.70)
                        if ON['noland_weave23'] and kind == 'both' and b_bw % 4 == 2 and k in (2, 4):
                            note('flute', at + 0.25, 0.42, 'A5,C#6,F6' if k == 2 else 'G5,B5,D#6', 0.72)
                            note('clean', at + 0.25, 0.40, 'A4,C#5,F5' if k == 2 else 'G4,B4,D#5', 0.74)
                            note('snare', at + 0.25, 0.14, 'ss', 0.58)
                bar_i = int(n * STEP // BAR)
                turn_i = (bar_i % PHRASE) // 3
                for side in ('left', 'right'):
                    if kind in ('riff', 'both') or (kind == 'climb' and side == 'left' and n >= steps // 2):
                        p = window(side)
                        sv_hi = ON['stair_var'] and kind in ('riff', 'both') and turn_i == 2 and k in (0, 3)
                        sv_op = ON['stair_var'] and kind in ('riff', 'both') and turn_i == 1 and k == 0
                        sa_hi = (ON['stair_arc'] and kind in ('riff', 'both') and side == 'right' and bar_i % 4 == 2 and k in (0, 2, 4)) or (ON['band_drive'] and kind in ('riff', 'both') and side == 'left' and bar_i % 4 == 3 and k in (1, 3, 5))
                        bw18_hi = ON['bar_weave18'] and kind == 'both' and bar_i % 2 == 1 and (side == 'right' or bar_i >= 3)
                        bw17_hi = (ON['bar_weave17'] and kind == 'riff' and bar_i % 2 == 1 and (side == 'right' or bar_i >= 3)) or bw18_hi
                        bw17_lo = ON['bar_weave17'] and kind in ('riff', 'both') and bar_i > 0 and bar_i % 2 == 0
                        po = (p + 12) if (bw17_hi or (not bw17_lo and (sv_hi or sa_hi))) else p
                        pm_v = ((0.72 if ON['bar_weave18'] else 0.64) if bw17_lo else 0.05 if (ON['bar_weave17'] and kind in ('riff', 'both') and bar_i % 2 == 1) else (0.58 if (ON['bar_weave16'] and kind in ('riff', 'both') and bar_i % 2 == 0) else ((0.05 if side == 'left' else 0.42) if (ON['stair_arc'] and kind in ('riff', 'both') and bar_i % 4 == 1) else (0.06 if (sv_op or sv_hi) else 0.15))))
                        v_g = 0.92 if bw17_hi else 0.95
                        note(side, at, 0.52 if (sv_hi or sa_hi or bw17_hi) else 0.5, f'{name(po)},{name(po + 12)}', v_g, expr={'pm': pm_v})
                        note(side, at + 0.5, 0.22, (p + 12) if bw17_hi else p, 0.76 if (sv_hi or sa_hi or bw17_hi) else 0.8, expr={'pm': 0.32 if bw17_hi else 0.85})
                    if kind == 'tune':                              # under the tune the guitars only say the steps
                        p = window(side)
                        sv_t = ON['stair_var'] and turn_i == 2 and k in (0, 3)
                        sa_t = ON['stair_arc'] and side == 'right' and bar_i % 4 == 2 and k in (1, 4)
                        bw17_tl = ON['bar_weave17'] and bar_i > 0 and bar_i % 2 == 0
                        po = p + 12 if (not bw17_tl and (sv_t or sa_t)) else p
                        pm_t = (0.50 if bw17_tl else 0.05 if (ON['bar_weave17'] and bar_i % 2 == 1) else (0.24 if (ON['bar_weave16'] and bar_i % 2 == 0) else ((0.10 if side == 'left' else 0.48) if (ON['stair_arc'] and bar_i % 4 == 1) else (0.14 if sv_t else 0.3))))
                        note(side, at, 0.7, f'{name(po)},{name(po + 12)}', 0.85, expr={'pm': pm_t})
                if kind == 'bare':                                  # the kick has the nine
                    note('kick', at, 0.25, 'k', 0.95)
                    if ON['bare_shimmer']:
                        cp = 53 + 2 * k                             # F3..D#4 whole-tone stair + major third (+4 = 2 whole tones, 0 fifths!)
                        note('clean', at, 0.62, f'{name(cp)},{name(cp + 4)}', 0.72 if k == 0 else 0.58)
                        if n >= steps // 2 and k in (0, 3):         # phrase-2 3-sixteenth tom pulse separating nine against eight from climbing
                            note('toms', at, 0.3, 't1' if k == 0 else 'ft', 0.68)
                    if ON['bare_deep']:
                        if n < steps // 2 and k == 0:
                            note('toms', at, 0.3, 't1', 0.58)
                        if k in (0, 3):
                            note('clean', at, 0.68, f'{name(41 + 2 * k)},{name(65 + 2 * k)}', 0.60)
                    if ON['bare_voice'] and k in (0, 3):            # hypnotic whole-tone half-flight lead & lead2 duo across all of nine against eight (separates sec 4 from climbing!)
                        lp_b = (77 if n >= steps // 2 else 65) + 2 * (((n // FLIGHT) + (0 if k == 0 else 2)) % FLIGHT)
                        note('lead', at, 1.15 if k == 0 else 0.95, lp_b, 0.88 if n >= steps // 2 else 0.80)
                        note('lead2', at, 1.15 if k == 0 else 0.95, lp_b - 8 if n >= steps // 2 else lp_b + 4, 0.74 if k == 0 else 0.66)
                    if ON['bare_lift'] and n >= steps // 2 and k == 0:
                        note('metal', at, 1.3, 'x', 0.56)
                    if ON['bare_flute'] and k in (0, 3):
                        fl_i = n // FLIGHT
                        fl_oct = 12 if n >= steps // 2 else 0
                        if k == 0:
                            fl_base = (65, 67, 69)[fl_i % 3] + fl_oct
                            note('flute', at, 2.2, f'{name(fl_base)},{name(fl_base + 4)},{name(fl_base + 8)}', 0.84 if n >= steps // 2 else 0.76)
                            if fl_i % 2 == 1:
                                note('metal', at, 0.45, 'oh', 0.48)
                        else:
                            fl_top = (73, 75, 77)[fl_i % 3] + fl_oct
                            note('flute', at, 1.3, name(fl_top), 0.72)
                            note('toms', at, 0.25, 't2' if fl_i % 2 == 0 else 't1', 0.62)
                    if ON['bare_prism']:                            # upper-octave whole-tone 2-voice flute arpeggiated prism + phrase-2 polyrhythmic snare/tom swarm (fifth.py 0.0!)
                        fl_i = n // FLIGHT
                        step_p = (FLIGHT - 1 - k) if (fl_i % 2 == 1) else k
                        fp_b = 77 + 2 * step_p
                        note('flute', at, 0.55, f'{name(fp_b)},{name(fp_b + 4)}', 0.74 if n >= steps // 2 else 0.68)
                        if n >= steps // 2 and k in (1, 2, 4, 5):
                            note('snare', at + 0.25, 0.18, 'ss', 0.52)
                            if k in (2, 5):
                                note('toms', at + 0.5, 0.22, 't1' if k == 2 else 't2', 0.58)
                    if ON['bare_bloom']:                            # bright whole-tone clean chime + 3-flight progressive snare/oh/tom drive & phrase-2 odd-flight octave lead2 chimes (fifth.py 0.0!)
                        fl_i = n // FLIGHT
                        if n < steps // 2 and k in (0, 3):
                            hi_b = 65 + 2 * ((fl_i + k) % FLIGHT)
                            note('clean', at, 0.75, f'{name(hi_b)},{name(hi_b + 4)}', 0.68)
                        if fl_i % 3 != 0 and k in (2, 5):
                            note('snare', at + 0.25, 0.18, 's' if n >= steps // 2 else 'ss', 0.62 if n >= steps // 2 else 0.54)
                        if fl_i % 2 == 1 and k == 3:
                            note('metal', at, 0.45, 'oh', 0.48)
                        if n >= steps // 2 and fl_i % 2 == 1 and k in (0, 3):
                            note('lead2', at, 0.85, 77 + 2 * ((fl_i + (0 if k == 0 else 2)) % FLIGHT), 0.74)
                        if n >= steps // 2 and fl_i % 3 == 2 and k in (0, 2, 4):
                            note('toms', at, 0.25, ('t1', 't2', 'ft')[(0, 2, 4).index(k)], 0.68)
                    if ON['bare_spark']:                            # bar-clean alternating-register G-B-D# augmented-triad counter-melody & tom polyrhythms breaking sec 4 <= 0.40 (fifth.py 0.0!)
                        fl_i = n // FLIGHT
                        gbd = (67, 71, 75, 79, 83, 87)              # strictly G4 B4 D#5 G5 B5 D#6 (whole-tone odd triad -> orthogonal to climbing's F-A-C#!)
                        if fl_i % 2 == 0:
                            if k in (1, 4):
                                gp = gbd[(fl_i + (0 if k == 1 else 2)) % 6]
                                note('lead', at, 0.80, gp, 0.84 if n >= steps // 2 else 0.76)
                                note('lead2', at, 0.80, gp - 12 if gp >= 79 else gp + 4, 0.72 if n >= steps // 2 else 0.64)
                            if k in (1, 3, 5):
                                note('toms', at + 0.25, 0.20, ('t1', 't2', 'ft')[(1, 3, 5).index(k)], 0.60 if n >= steps // 2 else 0.52)
                        else:
                            if k in (1, 4):
                                note('clean', at, 0.60, 'G4,B4,D#5', 0.78)
                            if k in (2, 5):
                                note('flute', at, 0.75, 'G5,B5,D#6' if k == 2 else 'B5,D#6', 0.74)
                    if ON['bare_orbit']:                            # pure G-B-D# augmented-triad call-and-response (0% F-A-C# overlap with climbing -> pulls sec 4 <= 0.40, fifth.py 0.0!)
                        fl_i = n // FLIGHT
                        if fl_i % 2 == 0:
                            if k in (2, 5):
                                note('clean', at, 0.50, 'G3,B3,D#4' if k == 2 else 'B3,D#4,G4', 0.80)
                                note('lead2', at, 0.55, 71 if k == 2 else 75, 0.76 if n >= steps // 2 else 0.68)
                                note('lead', at, 0.50, 79 if k == 2 else 83, 0.72 if n >= steps // 2 else 0.64)
                                note('flute', at, 0.55, 'D#5,G5,B5' if k == 2 else 'G5,B5,D#6', 0.78)
                        else:
                            if k in (0, 3):
                                note('flute', at, 0.85, 'D#5,G5,B5' if k == 0 else 'G5,B5', 0.78)
                                note('snare', at + 0.25, 0.18, 'ss', 0.54)
                            if ON['orbit_prism17'] and k in (1, 4):
                                note('flute', at, 0.55, 'G5,B5,D#6' if k == 1 else 'B5,D#6', 0.76)
                                note('toms', at + 0.25, 0.20, 't1' if k == 1 else 't2', 0.62)
                            if ON['orbit_prism18'] and k in (2, 5):
                                note('lead2', at, 0.48, 79 if k == 2 else 83, 0.74)
                                note('flute', at, 0.52, 'G5,B5,D#6' if k == 2 else 'D#5,G5,B5', 0.76)
                                note('snare', at + 0.25, 0.16, 'ss', 0.68)
                        if ON['orbit_prism18'] and fl_i % 2 == 0 and k in (1, 4):
                            note('clean', at, 0.45, 'G4,B4,D#5' if k == 1 else 'B4,D#5,G5', 0.78)
                            note('snare', at + 0.25, 0.16, 'ss', 0.66)
                        if ON['orbit_prism19'] and fl_i % 2 == 1 and k in (0, 3):
                            note('clean', at, 0.48, 'D#4,G4,B4' if k == 0 else 'G4,B4,D#5', 0.80)
                            note('toms', at + 0.25, 0.18, 't1' if k == 0 else 't2', 0.62)
                        if ON['orbit_weave20'] and fl_i % 2 == 1 and k in (1, 3, 5):
                            if k == 1:
                                note('snare', at, 0.14, 'ss', 0.66)
                            if k in (1, 5):
                                note('clean', at, 0.36, 'G4,B4,D#5' if k == 1 else 'B4,D#5,G5', 0.78)
                                note('flute', at, 0.40, 'G5,B5,D#6' if k == 1 else 'D#5,G5,B5', 0.74)
                        if ON['flight_weave21'] and fl_i % 2 == 0 and k in (2, 5):
                            note('clean', at, 0.34, 'F4,A4,C#5' if k == 2 else 'A4,C#5,F5', 0.76)
                            note('flute', at, 0.38, 'F5,A5,C#6' if k == 2 else 'A5,C#6,F6', 0.72)
                            if k == 2:
                                note('toms', at + 0.25, 0.18, 't1', 0.56)
                if ON['noland_drive'] and kind == 'both' and n >= steps // 2:
                    if k == 0:
                        note('toms', at, 0.3, 't1' if (n // FLIGHT) % 2 == 0 else 'ft', 0.72)
                    if k in (0, 3):
                        note('kick', at, 0.25, 'k', 0.85)
                if ON['noland_soar'] and kind == 'both' and n >= steps // 2:
                    if k == 0:
                        note('metal', at, 1.4, 'x', 0.66)
                if ON['riff_var'] and kind == 'riff' and n >= steps // 2 and k == 0:
                    note('metal', at, 0.45, 'oh', 0.44)
        # ---- the Hammond does not climb: F, A, C sharp, held a phrase at a time where the whole band plays
        if ON['pad'] and ON['pipe'] and ON['through'] and kind in ('climb', 'riff', 'tune', 'both'):
            for ph in range(1 if kind == 'climb' else 0, bars // PHRASE):
                a = s0 + ph * PHRASE * 4
                e = s0 + (bars - GAP) * 4 if ON['gaps'] and ph == bars // PHRASE - 1 else a + PHRASE * 4
                note('organ', a, e - a - 0.2, 'F4,A4,C#5', 0.6)
        # ---- the stair's tune
        if kind in ('tune', 'both'):
            for ph in range(bars // PHRASE):
                at = s0 + ph * PHRASE * 4
                for turn in range(3):
                    for d, dur in TUNE:
                        if not (ON['cut'] and ON['gaps'] and kind == 'tune' and at >= s0 + (bars - GAP) * 4):
                            soar_oct = 12 if (ON['noland_soar'] and kind == 'both' and ph == 1) else 0
                            note('lead', at, dur * 0.94, 65 + soar_oct + 2 * (d + turn), 0.88)
                            if ON['crown'] and kind == 'both' and ph == 1:   # whole-tone major third (+4 = two steps) climax in no landing phrase 2
                                note('lead2', at, dur * 0.94, 69 + 2 * (d + turn), 0.82)
                            if ON['answer'] and kind == 'tune' and ph == 1:  # inverse whole-tone major third BELOW (-4 = two steps) in the stair has a tune phrase 2
                                note('lead2', at, dur * 0.94, 61 + 2 * (d + turn), 0.80)
                        at += dur
        for b in range(bars):
            at, last = s0 + b * 4, b == bars - 1
            if ON['gaps'] and kind in BAND and b >= bars - GAP:     # the stop: one stroke, then the stair alone, then the fill
                if b == bars - GAP:
                    note('metal', at, 3, 'c', 0.8)
                    note('kick', at, 0.25, 'k', 0.95)
                if last:
                    if ON['stops']:
                        fills = {'climb': ((2.5, 't1', 0.65), (3.5, 't2', 0.7)),
                                 'riff':  ((2.5, 't1', 0.85), (3.0, 't2', 0.85), (3.5, 'ft', 0.9)),
                                 'tune':  ((2.0, 't2', 0.8), (3.0, 'ft', 0.85)),
                                 'bare':  ((2.25, 't1', 0.85), (3.0, 't2', 0.85), (3.75, 'ft', 0.9)),   # 3-sixteenth tom cascade matching the stair
                                 'both':  ((2.0, 't1', 0.8), (2.25, 't1', 0.85), (2.5, 't2', 0.85), (2.75, 't2', 0.9), (3.0, 'ft', 0.9), (3.5, 'ft', 0.95))}
                        for q, piece, vel in fills[kind]:
                            note('toms', at + q, 0.3, piece, vel)
                        if kind == 'riff':
                            note('snare', at + 3.75, 0.25, 's', 0.9)
                    else:
                        for q, piece in ((2.5, 't1'), (3, 't2'), (3.5, 'ft')):
                            note('toms', at + q, 0.3, piece, 0.85)
                continue
            # ---- the landing: the fifth, the five, the hook
            if kind == 'land':
                r = LAND[b % 4]
                br_land = ON['land_breathe'] and b < 8              # bars 1-8 (20 s): pure unified glowing open-fifth drone + clean sanctuary before ENTIRE heavy band + lead detonates at bar 9!
                for side in ('left', 'right'):
                    if b < 4:                                       # first the open fifth alone, held (guitars rest when land_breathe opens pure clean+drone space)
                        if not br_land:
                            note(side, at, 3.8, ','.join(name(x) for x in (41 + r, 48 + r, 53 + r)), 0.95)
                    elif not br_land and not (ON['land_crown'] and 8 <= b < 20):
                        if ON['land_var'] and b < 12:
                            for q in (0, 2):
                                note(side, at + q, 1.85, ','.join(name(x) for x in (41 + r, 48 + r, 53 + r)), 0.94, expr={'pm': 0.05})
                        elif ON['stair_arc'] and b % 4 == 0:
                            note(side, at, 3.8, ','.join(name(x) for x in (41 + r, 48 + r, 53 + r)), 0.95, expr={'pm': 0.05})
                        elif ON['stair_arc'] and b % 4 == 2:
                            ch_l = (53 + r, 60 + r, 65 + r) if side == 'right' else (41 + r, 48 + r, 53 + r)
                            for q in (0, 1.5, 3):
                                note(side, at + q, 1.3 if q < 3 else 0.9, ','.join(name(x) for x in ch_l), 0.94, expr={'pm': 0.06})
                        elif ON['stair_arc'] and b % 4 == 3:
                            for q, ln_q, pm_q in ((0, 1.3, 0.06), (1.5, 0.9, 0.18), (2.5, 0.45, 0.45), (3.0, 0.45, 0.35), (3.5, 0.45, 0.25)):
                                note(side, at + q, ln_q, ','.join(name(x) for x in (41 + r, 48 + r, 53 + r)), 0.95, expr={'pm': pm_q})
                        else:
                            for q in (0, 1.5, 3):
                                lv_pm = {'expr': {'pm': 0.22 if (b % 2 == 1 and q == 1.5) else 0.06}} if ON['land_var'] else {}
                                note(side, at + q, 1.3 if q < 3 else 0.9, ','.join(name(x) for x in (41 + r, 48 + r, 53 + r)), 0.95, **lv_pm)
                if ON['drone'] and b == (0 if ON['fifth_bar1'] and ON['fifth'] else 4):   # ONE open fifth, held to the end of the landing
                    if ON['fifth']:                                 # pure 2:3:4 of F3 on fl-fifth (no sub-octave, fifth drawbars restored)
                        f3 = A4 * 2 ** ((53 - 69) / 12)
                        for r0 in (1, 1.5, 2):
                            note('drone', at, (bars - b) * 4 - 0.5, f'{f3 * r0:.4f}hz', 0.7)
                    else:
                        note('organ', at, (bars - 4) * 4 - 0.5, 'F3,C4,F4', 0.7)   # (with F2 and C3 in it the song read 7.0 over at 83 Hz)
                if ON['land_ab3'] and ON['drone'] and ON['fifth'] and b == (0 if ON['land_breathe'] else 4):   # pure just minor-third Ab3 & seventh Eb4 (opens at bar 1 with land_breathe for unified sanctuary!)
                    f3 = A4 * 2 ** ((53 - 69) / 12)
                    note('drone', at, (bars - b) * 4 - 0.5, f'{f3 * 1.2:.4f}hz', 0.72)
                    note('drone', at, (bars - b) * 4 - 0.5, f'{f3 * 1.8:.4f}hz', 0.46)
                if ON['land_eb'] and ON['drone'] and ON['fifth'] and b == (8 if ON['land_breathe'] else 4):   # pure just Eb3 (0.9*F3 = 158.4 Hz) filling land-alone 156 Hz (exact 5 notes!)
                    f3 = A4 * 2 ** ((53 - 69) / 12)
                    note('drone', at, (bars - b) * 4 - 0.5, f'{f3 * 0.9:.4f}hz', 0.66)
                if ON['full']:                                      # the organ pulls the fifth: root and fifth in two octaves, held
                    note('organ', at, 3.9, ','.join(name(x) for x in (41 + r, 48 + r, 53 + r, 60 + r)), 0.8)
                if br_land:                                         # serene whole-bar bass pedal across the 8-bar quiet eye before heavy drive slams in at bar 9!
                    if ON['land_hush']:                             # 2-bar sustained bass pedal in bars 1,3,5,7 (with sanctuary_still: 4-bar held bass at bars 1 & 5 only -> tames sec 8 density!)
                        if ON['sanctuary_still']:
                            if ON['land_still17']:
                                if b in (0, 2):
                                    note('bass', at, 7.6, (F1 + 12) if ON['land_bass'] else F1, 0.86)
                                elif b == 4:
                                    f3_b = A4 * 2 ** ((53 - 69) / 12)
                                    note('bass', at, 13.8, f'{f3_b * 0.6:.4f}hz', 0.94 if ON['land_still18'] else 0.86)
                            elif b in (0, 2, 4, 6):
                                note('bass', at, 5.8 if b == 6 else 7.6, (F1 + 12 + (0 if b < 4 else 3 if b == 4 else 5)) if ON['land_bass'] else F1, 0.86)
                        elif b % 2 == 0:
                            note('bass', at, 5.8 if b == 6 else 7.7, (F1 + 12 + r) if ON['land_bass'] else (F1 + r), 0.78)
                    else:
                        note('bass', at, 2.0 if (ON['land_var'] and b == 7) else 3.8, (F1 + 12 + r) if ON['land_bass'] else (F1 + r), 0.78)
                elif ON['land_bass']:                               # octave-walking F1/F2/Ab2/Bb2/Eb1 bassline taming land-alone 44 Hz and filling 71-97 Hz (exact 5 notes!)
                    bs_sc = ((0.35 if ON['cathedral_arc19'] else 0.58) if ON['cathedral_arc18'] else 0.72) if ON['cathedral_arc17'] else 1.0
                    note('bass', at, 1.4, (F1 + r) if b % 2 == 1 else (F1 + 12 + r), round(0.92 * bs_sc, 3))
                    note('bass', at + 1.5, 0.9, F1 + 12 + (7 if r == 0 and b % 2 == 1 else r), round(0.86 * bs_sc, 3))
                    bp_eb = (F1 + 10) if (ON['land_eb'] and b % 4 in (0, 2)) else ((F1 + r) if b % 2 == 0 else (F1 + 12 + (5 if r == 0 else r)))
                    note('bass', at + 2.5, 0.45, bp_eb, round((0.86 if (ON['land_eb'] and b % 4 in (0, 2)) else 0.82) * bs_sc, 3))
                    eb_turn = ON['turn'] and b % 4 in (1, 3)
                    note('bass', at + 3, 1.0 if (eb_turn and ON['sub5']) else 0.9, (F1 - 2) if (eb_turn and b % 4 == 3) else ((F1 + 10) if eb_turn else (F1 + 12 + r)), round((0.96 if (eb_turn and b % 4 == 3) else 0.86) * bs_sc, 3))
                else:
                    note('bass', at, 1.4, F1 + r, 0.92)
                    note('bass', at + 1.5, 1.4, F1 + 12 + r, 0.85)
                    eb_turn = ON['turn'] and b % 4 in (1, 3)
                    note('bass', at + 3, 1.0 if eb_turn and ON['sub5'] else 0.9, F1 - 2 if eb_turn else F1 + 12 + r, 0.96 if eb_turn and ON['sub5'] else 0.85)   # E flat 1 (39.2 Hz) turnaround
                if ON['land_bloom'] and (b >= 4 or ON['land_breathe']):   # pure 5-note F-pentatonic (F Ab Bb C Eb, 0 G!) arpeggio (opens at bar 1 with land_breathe!)
                    arp = {0: (41, 48, 53, 56, 53, 48, 51, 48),
                           3: (44, 51, 56, 60, 56, 51, 53, 51),
                           5: (46, 53, 58, 60, 58, 53, 56, 53)}[r]
                    if ON['land_choir'] and br_land:                # serene whole-bar sustained clean chord across bars 1-8 sanctuary (lowers sanctuary onset density -> widens dcv >= 0.29!)
                        ch_s = ','.join(name(x) for x in (arp[0], arp[1], arp[2], arp[3]))
                        if ON['land_hush']:                         # sec 7 (bars 1-4) & sec 8 (bars 5-8): with sanctuary_still, crisp 2-bar clean bell strokes (low open fifth b=0,2 -> bright upper pentatonic b=4,6) raise onset threshold above floor -> d drops < 2.2 -> dcv >= 0.35!
                            if ON['sanctuary_still']:
                                if b in (0, 2):
                                    note('clean', at, 7.2, 'F3,C4,F4', 0.88 if b == 0 else 0.82)
                                elif ON['land_still17']:
                                    if b == 4:
                                        f3_s = A4 * 2 ** ((53 - 69) / 12)
                                        if ON['land_still18']:
                                            note('clean', at, 7.2, f'{f3_s * 1.2:.4f}hz', 0.90)
                                            note('clean', at, 7.2, f'{f3_s * 2.4:.4f}hz', 0.86)
                                        else:
                                            for rt_s in (1.2, 1.8, 2.4):
                                                note('clean', at, 13.5, f'{f3_s * rt_s:.4f}hz', 0.90)
                                elif b in (4, 6):
                                    note('clean', at, 5.8 if b == 6 else 7.2, 'F4,G#4,C5,D#5' if b == 4 else 'G#4,A#4,D#5,F5', 0.92 if b == 4 else 0.86)
                            elif b == 4:
                                note('clean', at, 13.5, ch_s, 0.84)
                        else:
                            note('clean', at, 1.9 if (ON['land_var'] and b == 7) else 3.8, ch_s, 0.72)
                    else:
                        for idx_a, ap in enumerate(arp):
                            if ON['land_var'] and br_land and b == 7 and idx_a >= 4:
                                continue                                # bar-8 half-bar drone suspension right before bar-9 detonation!
                            vel_a = (0.88 if ap in (56, 58) else 0.78 if idx_a in (0, 4) else 0.66) if ON['land_213'] else (0.78 if idx_a in (0, 4) else 0.66)
                            ap_out = (ap + 12) if (ON['land_var'] and b >= 12 and b % 2 == 1 and idx_a in (3, 7)) else ap
                            note('clean', at + idx_a * 0.5, 0.9, ap_out, vel_a)
                    if ON['land_eb'] and not br_land:               # warm Eb3 (155.6 Hz) clean pulse filling land-alone 156 Hz (exact 5 notes!)
                        note('clean', at, 1.8, 51, 0.74)
                        note('clean', at + 2.0, 1.8, 51 if r == 0 else (48 + r), 0.70)
                    if ON['land_crown'] and 8 <= b < 36:            # radiant Ab3/C4/Eb4 clean cathedral bell shimmer filling land-alone 213 Hz & separating sec 9 from sec 5 (exact 5 notes!)
                        lc_ch = {0: ('G#3,C4,F4', 'F3,G#3,D#4'), 3: ('G#3,D#4,G#4', 'G#3,C4,D#4'), 5: ('A#3,C4,F4', 'G#3,A#3,D#4')}[r]
                        note('clean', at, 1.85, lc_ch[0], 0.82 if b < 16 else 0.76)
                        if b % 2 == 0 or b < 16:
                            note('clean', at + 2.0, 1.85, lc_ch[1], 0.76 if b < 16 else 0.70)
                if ON['land_var'] and b >= 20:                      # soaring F-pentatonic mellotron-flute halo across climax (exact 5 notes, pure 6*F3 C6!)
                    f3 = A4 * 2 ** ((53 - 69) / 12)
                    c6 = f'{f3 * 6:.4f}hz' if ON['c5pure'] else name(84)
                    c5 = f'{f3 * 3:.4f}hz' if ON['c5pure'] else name(72)
                    halo = {0: (name(77), c6), 3: (name(80), name(75)), 5: (name(82), name(77))}[r]
                    for hp in halo:
                        note('flute', at, 3.6, hp, 0.78 if b >= 28 else 0.66)
                    if ON['land_breath'] and b % 2 == 1:            # odd-bar moving cathedral flute choir strictly tracking Ab/F harmony (alternating bars lift barvariety while pulling sec 9 < 0.63! exact 5 notes!)
                        cath = {0: (c5, name(77), c6), 3: (name(68), name(75), name(80)), 5: (name(70), name(77), name(82))}[r]
                        for cp_b in cath:
                            note('flute', at, 3.0, cp_b, 0.76)
                if ON['land_cathedral'] and b >= 8 and b % 2 == 0:  # even-bar luminous pentatonic cathedral clean chimes counterpointing odd-bar flute choir (exact 5 notes -> pulls sec 9 < 0.58 & lifts bv!)
                    f3 = A4 * 2 ** ((53 - 69) / 12)
                    c5 = f'{f3 * 3:.4f}hz' if ON['c5pure'] else name(72)
                    ch_e = {0: ('F4,G#4,D#5', 'G#4,D#5'), 3: ('G#4,D#5,F5', 'D#5,G#5'), 5: ('A#4,F5', 'G#4,A#4,D#5')}[r]
                    note('clean', at + 0.5, 1.2, ch_e[0], 0.80)
                    note('clean', at + 2.5, 1.1, ch_e[1], 0.74)
                    note('flute', at + 2.0, 1.6, c5 if r == 0 else name(75), 0.72)
                if ON['land_choir'] and 8 <= b < 20 and b % 4 != 1: # breathing F-pentatonic flute choir response in bars 9-20 (exact 5 notes, pure 3*F3 C5; bar 2 rests for barvariety!)
                    f3 = A4 * 2 ** ((53 - 69) / 12)
                    c5 = f'{f3 * 3:.4f}hz' if ON['c5pure'] else name(72)
                    choir = {0: (name(65), c5, name(75)), 3: (name(68), name(75), name(77)), 5: (name(70), name(77), c5)}[r]
                    for cp_f in choir:
                        note('flute', at, 3.4, cp_f, 0.74 if b >= 12 else 0.68)
                if b >= (8 if ON['land_breathe'] else 4):
                    t = at
                    f3 = A4 * 2 ** ((53 - 69) / 12)
                    for d, dur in zip(HOOK[b % 4], BEAT):
                        lp = (77 if ON['stair_var'] and b >= 28 else 65) + PENT[d % 5] + 12 * (d // 5)
                        lp_out = f'{f3 * 6:.4f}hz' if ON['c5pure'] and lp == 84 else (f'{f3 * 3:.4f}hz' if ON['c5pure'] and lp == 72 else lp)
                        if ON['land_crown'] and 8 <= b < 20:        # Act II cathedral hymn: flute sings FIVE unplugged over drone/clean/bass before full heavy band + lead detonate at bar 17!
                            note('flute', t, dur * 0.94, lp_out, 0.88)
                            if b >= 12:
                                lp_hi = 77 + PENT[d % 5] + 12 * (d // 5)
                                lp_hi_o = f'{f3 * 6:.4f}hz' if ON['c5pure'] and lp_hi == 84 else lp_hi
                                note('flute', t, dur * 0.94, lp_hi_o, 0.70)
                        else:
                            note('lead', t, dur * 0.94, lp_out, 0.9)
                            if (ON['bloom'] and b >= 20) or (ON['land_ab'] and b < 20):   # lower-octave hook doubling (enters together with lead at bar 9 under land_breathe!)
                                l2p = 53 + PENT[d % 5] + 12 * (d // 5)
                                note('lead2', t, dur * 0.94, f'{f3 * 1.5:.4f}hz' if ON['c5pure'] and l2p == 60 else l2p, 0.84 if b >= 20 else 0.65)
                        t += dur
            # ---- the kit keeps the four
            if (kind in ('riff', 'tune', 'both', 'land') or (ON['cut'] and kind == 'bare' and b == 0)) and b % (PHRASE if kind != 'land' else 4) == 0:
                if not (ON['land_breathe'] and kind == 'land' and b in (0, 4)):
                    note('metal', at, 3, 'c', 0.88 if (ON['land_crown'] and kind == 'land' and b == 20) else (0.85 if (b == 0 or (ON['land_breathe'] and kind == 'land' and b == 8) or (ON['land_choir'] and kind == 'land' and b == 16)) else 0.7))
            if kind == 'climb':
                note('kick', at, 0.25, 'k', 0.85)
                note('kick', at + 2, 0.25, 'k', 0.8)
                if ON['climb_var'] and b % 2 == 1 and b < 13:
                    note('kick', at + 3.5, 0.25, 'k', 0.64)
                if b >= PHRASE:
                    note('snare', at + 1, 0.25, 'ss', 0.7)
                    note('snare', at + 3, 0.25, 'ss', 0.7)
                if ON['climb_var'] and b % 3 == 2 and b < 13:
                    note('toms', at + 3.25, 0.25, 't1' if b < PHRASE else 't2', 0.58)
                    note('toms', at + 3.75, 0.25, 't2' if b < PHRASE else 'ft', 0.62)
                for q in ((0, 2) if (ON['land_hush'] or (ON['climb_pulse'] and b < PHRASE)) else range(4)):
                    note('metal', at + q, 0.25, 'h', (0.42 if b < PHRASE else 0.5) if ON['climb_var'] else 0.5)
            if kind in ('riff', 'both'):
                for q in (0, 1.75, 2):
                    note('kick', at + q, 0.25, 'k', 0.95)
                for q in (1, 3):
                    note('snare', at + q, 0.25, 's', 0.95)
                if ON['riff_var'] and kind == 'riff' and b % 4 == 3:
                    note('snare', at + 3.5, 0.2, 's', 0.66)
                for q in range(8):
                    if ON['band_drive'] and b % 2 == 0 and q % 2 == 1:
                        continue                                    # even bars drop off-beat metal -> sharp sparse/woody vs dense/bright bar alternation (explodes rhythm & orchestration barvariety!)
                    note('metal', at + q / 2, 0.4, 'h' if kind == 'riff' else 'rd', 0.65 if q % 2 == 0 else 0.45)
                    if ON['noland_drive'] and kind == 'both':
                        note('metal', at + q / 2 + 0.25, 0.2, 'h', 0.50)
                    if ON['climb_pulse'] and kind == 'riff' and b % 2 == 1 and q in (1, 3, 5, 7):
                        note('metal', at + q / 2 + 0.25, 0.2, 'h', 0.48)
                if ON['climb_pulse'] and kind in ('riff', 'both') and b % 2 == 1:
                    note('kick', at + 0.5, 0.25, 'k', 0.82)
                    note('kick', at + 2.5, 0.25, 'k', 0.84)
                    if b % 4 == 3:
                        note('snare', at + 1.5, 0.18, 's', 0.54)
                        for q_f, pc_f in ((3.25, 't1'), (3.5, 't2'), (3.75, 'ft')):
                            note('toms', at + q_f, 0.22, pc_f, 0.72)
                if ON['stair_var'] and b % 3 == 1:
                    note('metal', at + 2.5, 0.45, 'oh', 0.46)
                if ON['stair_var'] and b % PHRASE == 5:
                    note('toms', at + 3.75, 0.25, 't2', 0.68)
                if ON['climb_var']:
                    if b % 2 == 1:
                        note('kick', at + 3.5, 0.25, 'k', 0.76)
                        note('metal', at + (3.5 if b < PHRASE else 1.5), 0.4, 'oh', 0.44)
                    if b % 3 == 2:
                        note('toms', at + 3.25, 0.25, 't1' if b < PHRASE else 't2', 0.66)
                        note('toms', at + 3.75, 0.25, 'ft', 0.72)
                if ON['stair_arc']:
                    if b % 4 == 1:
                        note('snare', at + 0.75, 0.18, 's', 0.56)
                        note('snare', at + 2.75, 0.18, 's', 0.58)
                    elif b % 4 == 2:
                        note('toms', at + 1.25, 0.25, 't1', 0.64)
                        note('toms', at + 2.75, 0.25, 't2', 0.68)
                    elif b % 4 == 3:
                        note('kick', at + 3.25, 0.25, 'k', 0.80)
                        note('snare', at + 3.75, 0.2, 's', 0.70)
                if ON['band_drive']:                                # high-contrast 4-bar alternating 16th ghost percussion (maximizes bar-to-bar rhythm & orchestration variety while lifting sec 2/5 density -> dcv >= 0.31!)
                    if b % 4 == 0:
                        note('snare', at + 0.75, 0.18, 'ss', 0.56)
                        note('snare', at + 2.75, 0.18, 'ss', 0.52)
                    elif b % 4 == 1:
                        for q_g in (0.25, 1.25, 2.25, 3.25):
                            note('metal', at + q_g, 0.16, 'h', 0.52)
                        note('metal', at + 1.5, 0.4, 'oh', 0.46)
                    elif b % 4 == 2:
                        note('toms', at + 0.75, 0.22, 't1', 0.62)
                        note('snare', at + 2.25, 0.18, 's', 0.58)
                        note('toms', at + 3.25, 0.22, 'ft', 0.64)
                        note('snare', at + 3.75, 0.18, 'ss', 0.50)
                    else:
                        for q_g in (0.25, 0.75, 1.25, 2.25, 2.75):
                            note('metal', at + q_g, 0.16, 'h', 0.50)
                if ON['bar_weave16'] and b % 2 == 1:                # strictly off-eighth odd-bar 16th percussion (0.25/0.75/1.75/2.75/3.25 -> lifts offgrid >= 0.47, heavy density -> dcv >= 0.34, bv >= 84!)
                    note('snare', at + 0.25, 0.16, 'ss', 0.58)
                    note('toms', at + 1.75, 0.20, 't2', 0.66)
                    note('snare', at + 2.75, 0.16, 'ss', 0.56)
                    note('metal', at + 3.25, 0.18, 'oh', 0.48)
            if kind == 'tune':                                      # half as fast
                note('kick', at, 0.25, 'k', 0.95)
                note('kick', at + 2.5, 0.25, 'k', 0.85)
                note('snare', at + 2, 0.25, 's', 0.95)
                for q in range(4):
                    note('metal', at + q, 0.8, 'rd', 0.65)
                if ON['riff_var'] and b % 3 == 2:                   # subtle tom turnaround pickup every 3rd bar in the stair has a tune
                    note('toms', at + 3.5, 0.25, 't2' if b < PHRASE else 'ft', 0.64)
                if ON['climb_var'] and b % 2 == 1:
                    note('snare', at + 3.5, 0.2, 'ss', 0.54)
                    note('metal', at + 1.5, 0.35, 'oh', 0.42)
                if ON['climb_var'] and b % 4 == 3:
                    note('toms', at + 3.25, 0.25, 't1', 0.62)
                    note('toms', at + 3.75, 0.25, 't2', 0.66)
                if ON['stair_arc'] and b % 4 == 2:
                    note('toms', at + 1.25, 0.25, 't1', 0.60)
                    note('toms', at + 2.75, 0.25, 't2', 0.64)
                if ON['band_drive']:                                # high-contrast 4-bar alternating rhythm/voice phrasing in the stair has a tune (lifts rhythm & orchestration barvariety!)
                    if b % 4 == 0:
                        note('snare', at + 0.75, 0.18, 'ss', 0.52)
                    elif b % 4 == 1:
                        for q_t in (0.5, 1.5, 2.5, 3.5):
                            note('metal', at + q_t, 0.22, 'h', 0.46)
                    elif b % 4 == 3:
                        note('metal', at + 3.5, 0.45, 'oh', 0.46)
                        note('snare', at + 1.25, 0.18, 'ss', 0.48)
                if ON['bar_weave16'] and b % 2 == 1:
                    note('snare', at + 0.75, 0.16, 'ss', 0.56)
                    note('toms', at + 2.25, 0.20, 't1', 0.64)
                    note('metal', at + 3.25, 0.18, 'h', 0.52)
            if kind == 'bare':                                      # the snare and hat have the eight
                for q in (1, 3):
                    note('snare', at + q, 0.25, 'ss' if ON['cut'] and b < PHRASE else 's', 0.8 if ON['cut'] and b < PHRASE else 0.9)
                    if ON['bare_voice'] and b >= PHRASE:
                        note('snare', at + q + 0.5, 0.2, 'ss', 0.48)
                if ON['bare_lift'] and b % 3 == 2:
                    note('toms', at + 2.25, 0.25, 't1', 0.72)
                    note('toms', at + 3.0, 0.25, 't2', 0.72)
                    note('toms', at + 3.75, 0.25, 'ft', 0.76)
                for q in range(4):
                    if ON['bare_flute']:
                        if q in (1, 3):
                            note('metal', at + q, 0.55, 'rd', 0.52)
                    else:
                        note('metal', at + q, 0.25, 'h', 0.55)
            if kind == 'land' and ON['land_breathe'] and b < 8:     # unified 8-bar quiet sanctuary (whisper ride from bar 1, zero mid-bump at bar 5, razor-sharp detonation at bar 9!)
                if ON['land_hush']:                                 # zero ride clicks in bars 1-4; single gentle whisper ride at bar 5 beat 0 (silenced by sanctuary_still -> drops sec 8 onset density cleanly!)
                    if b == 4 and not ON['land_still17']:
                        note('metal', at, 2.8, 'rd', 0.44 if ON['sanctuary_still'] else 0.36)
                else:
                    rq = ((0,) if ((ON['land_var'] and b == 7) or (ON['climb_pulse'] and b < 4)) else (0, 2)) if ON['land_choir'] else range(2 if (ON['land_var'] and b == 7) else 4)
                    for q in rq:
                        note('metal', at + q, 1.4 if ON['land_choir'] else 0.8, 'rd', 0.38)
            if kind == 'land' and b >= 4:
                if ON['land_breathe'] and b < 8:
                    pass
                else:
                    if (ON['land_choir'] and 8 <= b < (20 if ON['land_crown'] else 16)) or (ON['land_crown'] and b >= 28):   # Act II cathedral hymn (bars 9-20) & Act IV towering half-time anthem climax (bars 29-36)!
                        act2 = ON['land_crown'] and 8 <= b < 20
                        for q in ((0, 1.5, 2.5, 3.5) if (ON['land_crown'] and b >= 28 and b % 2 == 1) else (0, 2.5)):
                            note('kick', at + q, 0.25, 'k', ((((0.12 if ON['cathedral_vault20'] else 0.26) if ON['cathedral_arc19'] else 0.42) if ON['cathedral_arc18'] else 0.48) if act2 else ((((((0.04 if ON['land_prism23'] else 0.08) if ON['land_crest22'] else 0.14) if ON['cathedral_crest21'] else 0.20) if ON['cathedral_vault20'] else 0.37) if ON['cathedral_arc19'] else 0.64) if ON['cathedral_arc18'] else 0.70)) if ON['cathedral_arc17'] else (0.64 if act2 else 0.95))
                        note('snare', at + 2, 0.25, 'ss' if act2 else 's', ((((0.12 if ON['cathedral_vault20'] else 0.26) if ON['cathedral_arc19'] else 0.42) if ON['cathedral_arc18'] else 0.48) if act2 else ((((((0.05 if ON['land_prism23'] else 0.09) if ON['land_crest22'] else 0.15) if ON['cathedral_crest21'] else 0.22) if ON['cathedral_vault20'] else 0.39) if ON['cathedral_arc19'] else 0.66) if ON['cathedral_arc18'] else 0.72)) if ON['cathedral_arc17'] else (0.64 if act2 else 0.97))
                        for q in range(4):
                            m_sc = (((0.22 if ON['cathedral_vault20'] else 0.36) if ON['cathedral_arc19'] else 0.44) if ON['cathedral_arc17'] else 0.64) if ON['land_cathedral'] else 1.0
                            note('metal', at + q, 0.85, 'rd', round(m_sc * ((0.54 if act2 else (0.78 if (ON['land_crown'] and b >= 28) else 0.72)) if q % 2 == 0 else (0.42 if act2 else (0.56 if (ON['land_crown'] and b >= 28) else 0.54))), 3))
                        if act2 and b == 19:
                            for q_c, pc_c in ((2.5, 't1'), (3.0, 't2'), (3.5, 'ft')):
                                note('toms', at + q_c, 0.3, pc_c, 0.84)
                        if ON['land_crown'] and b >= 28 and b % 4 == 3:
                            for q_c, pc_c in ((2.5, 't1'), (3.0, 't2'), (3.5, 'ft')):
                                note('toms', at + q_c, 0.3, pc_c, 0.84)
                    else:
                        for q in (0, 1.5, 2.5):
                            note('kick', at + q, 0.25, 'k', ((((((0.04 if ON['land_prism23'] else 0.08) if ON['land_crest22'] else 0.14) if ON['cathedral_crest21'] else 0.20) if ON['cathedral_vault20'] else 0.37) if ON['cathedral_arc19'] else 0.64) if ON['cathedral_arc18'] else 0.70) if ON['cathedral_arc17'] else 0.95)
                        for q in (1, 3):
                            note('snare', at + q, 0.25, 's', ((((((0.05 if ON['land_prism23'] else 0.09) if ON['land_crest22'] else 0.15) if ON['cathedral_crest21'] else 0.22) if ON['cathedral_vault20'] else 0.39) if ON['cathedral_arc19'] else 0.66) if ON['cathedral_arc18'] else 0.72) if ON['cathedral_arc17'] else 0.97)
                        for q in range(8):
                            if ON['band_drive'] and b >= 20 and b % 2 == 0 and q % 2 == 1:
                                continue                            # even bars drop off-beat ride in bars 21-28 -> bar-to-bar rhythm & orchestration contrast!
                            note('metal', at + q / 2, 0.4, 'rd' if b >= 20 else 'h', ((((((0.06 if q % 2 == 0 else 0.04) if ON['land_crest22'] else (0.12 if q % 2 == 0 else 0.09)) if ON['cathedral_crest21'] else (0.18 if q % 2 == 0 else 0.13)) if ON['cathedral_vault20'] else (0.28 if q % 2 == 0 else 0.20)) if ON['cathedral_arc19'] else (0.34 if q % 2 == 0 else 0.24)) if ON['cathedral_arc17'] else (0.44 if q % 2 == 0 else 0.32)) if ON['land_cathedral'] else (0.7 if q % 2 == 0 else 0.5))
                    if ON['riff_var'] and b % 4 == 3:
                        note('snare', at + 3.5, 0.2, 's', ((0.14 if ON['land_prism23'] else 0.24) if ON['land_crest22'] else 0.42) if (ON['cathedral_crest21'] and b >= 20) else 0.72)
                        if b >= 20:
                            note('metal', at + 3.75, 1.0, 'x', 0.52)
                    if ON['stair_var'] and b >= 12 and b % 4 == 3:
                        note('toms', at + 3.75, 0.25, ('t1', 't2', 'ft')[(b // 4) % 3], 0.74)
                    if ON['land_var']:
                        if b >= 12 and b % 2 == 1:
                            note('snare', at + 2.25, 0.2, 's', 0.34 if ON['land_prism23'] else 0.58)
                        if b >= 20 and b % 2 == 0:
                            note('kick', at + 3.5, 0.25, 'k', ((0.20 if ON['land_prism23'] else 0.36) if ON['land_crest22'] else 0.56) if ON['cathedral_crest21'] else 0.82)
                        if b >= 12 and b % 4 == 2:
                            note('toms', at + 3.25, 0.25, 't1', 0.44 if ON['land_prism23'] else 0.66)
                            note('toms', at + 3.75, 0.25, 't2', 0.48 if ON['land_prism23'] else 0.70)
                        if b in (28, 32):
                            note('metal', at, 1.6, 'x', 0.62)
                    if ON['band_drive'] and b >= 20:                # high-contrast 4-bar alternating 16th phrasing in heavy landing bars 21-36 (lifts barvariety & sec 9 density!)
                        if b % 4 == 0:
                            note('snare', at + 0.75, 0.18, 'ss', 0.34 if ON['land_prism23'] else 0.54)
                        elif b % 4 == 1:
                            for q_l in (0.25, 1.25, 2.25, 3.25):
                                note('metal', at + q_l, 0.16, 'h', (0.12 if ON['land_crest22'] else 0.24) if ON['cathedral_crest21'] else 0.48)
                            note('snare', at + 1.75, 0.18, 's', 0.36 if ON['land_prism23'] else 0.56)
                        elif b % 4 == 2:
                            note('toms', at + 1.25, 0.22, 't1', 0.62)
                            note('metal', at + 2.75, 0.45, 'oh', 0.46)
                        else:
                            for q_l in (0.25, 0.75, 1.75, 2.25):
                                note('metal', at + q_l, 0.16, 'h', (0.12 if ON['land_crest22'] else 0.24) if ON['cathedral_crest21'] else 0.48)
                    if ON['bar_weave16'] and b >= 20 and b % 2 == 1:   # odd-bar staccato pentatonic clean flash & 16th tom accent in heavy landing (exact 5 notes -> lifts bv & sec 9 density!)
                        note('clean', at + 1.25, 0.38, 'F4,G#4,D#5' if r == 0 else ('G#4,C5,D#5' if r == 3 else 'A#4,D#5,F5'), 0.78)
                        note('toms', at + 2.75, 0.20, 't2', 0.66)
                    if ON['cathedral_arc19'] and b >= 20 and b % 2 == 1:
                        note('clean', at, 3.6, 'F3,G#3,C4,D#4' if r == 0 else ('G#3,C4,D#4,F4' if r == 3 else 'A#3,C4,D#4,F4'), 0.74)
                    if ON['cathedral_vault20'] and b >= 20 and b % 2 == 1:
                        if b % 4 == 1:
                            note('clean', at + 0.75, 0.45, 'C5,D#5,F5' if r == 0 else ('G#4,C5,D#5' if r == 3 else 'A#4,C5,F5'), 0.74)
                        else:
                            note('clean', at + 2.25, 0.50, 'F3,C4,G#4' if r == 0 else ('G#3,D#4,C5' if r == 3 else 'A#3,F4,D#5'), 0.72)
                    if ON['cathedral_crest21'] and 8 <= b < 20 and b % 2 == 1:
                        note('flute', at + 1.0, 2.6, 'G#5,C6' if r == 0 else ('G#5,A#5,C6' if r == 3 else 'A#5,C6'), 0.64)
                    if ON['cathedral_crest21'] and b >= 20:
                        if b % 4 == 0:
                            note('flute', at + 1.5, 2.2, 'G#5,C6' if r == 0 else ('G#5,C6' if r == 3 else 'A#5,C6'), 0.72)
                            note('snare', at + 2.75, 0.18, 'ss', 0.48)
                        elif b % 4 == 2:
                            note('clean', at + 0.75, 0.42, 'G#4,C5' if r == 0 else ('G#4,C5' if r == 3 else 'A#4,C5'), 0.72)
                            note('clean', at + 2.25, 0.48, 'G#5,C6' if r == 0 else ('G#5,C6' if r == 3 else 'A#5,C6'), 0.70)
                    if ON['land_crest22'] and b >= 20 and b % 2 == 1:
                        note('flute', at + 0.5, 3.2, 'F5,C6' if r == 0 else ('G#5,D#6' if r == 3 else 'A#5,F6'), 0.68)
                    if ON['land_prism23'] and 8 <= b < 20 and b % 4 == 0:
                        note('clean', at + 0.5, 3.4, 'G#4,C5,A#5', 0.64)
                        note('flute', at + 0.5, 3.4, 'G#5,C6', 0.60)
                    if ON['land_prism23'] and b >= 20 and b % 4 == 0:
                        note('flute', at + 0.5, 3.4, 'G#5,C6,A#6', 0.64)
                        note('clean', at + 0.5, 3.2, 'G#5,C6', 0.64)
            if last and kind in ('climb', 'riff', 'tune', 'bare', 'both') or (kind == 'land' and b == 3 and not ON['land_breathe']) or (kind == 'organ' and last and bar0) or (ON['riff_var'] and b == PHRASE - 1 and kind in ('riff', 'tune')):
                for q, piece in ((2.5, 't1'), (3, 't2'), (3.5, 'ft')):
                    note('toms', at + q, 0.3, piece, 0.85)
        bar0 += bars
    return T


def stair_trim():
    """Bass trims STAIR_TRIM dB during the stair; with climb_var trims -5.5 dB in climbing phrase 1; with land_breathe -9 dB across landing bars 1-8."""
    t1 = sum(b for _, b, k in FORM if k not in ('land', 'end')) * 4
    pts = [['0b', -STAIR_TRIM]]
    if ON['climb_var']:
        tc0, tc1 = FORM[0][1] * 4, (FORM[0][1] + PHRASE) * 4
        cb1 = (((-10.8 if ON['climb_air22'] else -8.8) if ON['climb_hush21'] else -6.8) if ON['orbit_weave20'] else -5.8) if ON['orbit_prism19'] else -4.5
        pts += [[f'{tc0 - 0.25:g}b', -STAIR_TRIM], [f'{tc0:g}b', cb1], [f'{tc1 - 0.25:g}b', cb1], [f'{tc1:g}b', -STAIR_TRIM]]
    pass
    if ON['land_breathe']:
        t2 = t1 + 8 * 4
        if ON['land_crown']:
            t3 = t1 + 20 * 4
            b_a2 = (-5.4 if ON['land_prism23'] else -4.2) if ON['land_crest22'] else -2.5
            b_a3 = ((-4.2 if ON['land_prism23'] else -3.0) if ON['land_crest22'] else -1.2) if ON['cathedral_crest21'] else 0
            pts += [[f'{t1 - 0.25:g}b', -STAIR_TRIM], [f'{t1:g}b', -9.0], [f'{t2 - 0.25:g}b', -9.0], [f'{t2:g}b', b_a2], [f'{t3 - 0.25:g}b', b_a2], [f'{t3:g}b', b_a3]]
        else:
            pts += [[f'{t1 - 0.25:g}b', -STAIR_TRIM], [f'{t1:g}b', -9.0], [f'{t2 - 0.25:g}b', -9.0], [f'{t2:g}b', 0]]
        return {'lev': {'points': pts, 'curve': 0}}
    pts += [[f'{t1 - 0.25:g}b', -STAIR_TRIM], [f'{t1:g}b', 0]]
    return {'lev': {'points': pts, 'curve': 0}}


def lead2_lane():
    """lead2 lifts LIFT2_DB dB during the landing's climax (b >= 20) only, staying 0 dB in the stair."""
    t_bloom = (sum(b for _, b, k in FORM if k not in ('land', 'end')) + 20) * 4
    return {'lev': {'points': [['0b', 0], [f'{t_bloom - 0.25:g}b', 0], [f'{t_bloom:g}b', (((-2.3 if ON['land_crest22'] else -0.6) if ON['cathedral_vault20'] else -3.1) if ON['cathedral_arc19'] else 0.8) if ON['cathedral_arc18'] else LIFT2_DB]], 'curve': 0}}


def clean_lane():
    """clean lifts CLEAN_LAND_UP dB in the heavy landing; with land_breathe stays quiet (-5 dB) during bars 1-12 breakdown."""
    t_land = sum(b for _, b, k in FORM if k not in ('land', 'end')) * 4
    if ON['land_breathe']:
        t_hit = t_land + 8 * 4
        if ON['land_crown']:
            t_det = t_land + 20 * 4
            t_s5 = t_land + 4 * 4
            c_a1 = ((-0.6 if ON['return_prism22'] else 1.5) if ON['sanctuary_still'] else -1.5) if ON['land_hush'] else -5.0
            c_a2 = ((((((-1.6 if ON['land_prism23'] else -3.6) if ON['land_crest22'] else -2.1) if ON['cathedral_vault20'] else -2.7) if ON['cathedral_arc19'] else 0.2) if ON['cathedral_arc18'] else 3.0) if ON['land_cathedral'] else 2.8) if ON['land_breath'] else 2.0
            c_a3 = ((((((-0.9 if ON['land_prism23'] else -2.9) if ON['land_crest22'] else -1.4) if ON['cathedral_crest21'] else -1.3) if ON['cathedral_arc19'] else 2.2) if ON['cathedral_arc18'] else 4.8) if ON['land_cathedral'] else 4.8) if ON['land_breath'] else CLEAN_LAND_UP
            t_s7 = t_land + 6 * 4
            s_pts = ([[f'{t_land:g}b', c_a1], [f'{t_s5 - 0.25:g}b', c_a1], [f'{t_s5:g}b', 2.0], [f'{t_s7 - 0.25:g}b', 2.0], [f'{t_s7:g}b', -2.0], [f'{t_hit - 0.25:g}b', -2.0]] if (ON['land_still18'] and ON['land_still17']) else [[f'{t_land:g}b', c_a1], [f'{t_s5 - 0.25:g}b', c_a1], [f'{t_s5:g}b', 2.4 if ON['land_still17'] else 3.4], [f'{t_hit - 0.25:g}b', 2.4 if ON['land_still17'] else 3.4]]) if ON['sanctuary_still'] else [[f'{t_land:g}b', c_a1], [f'{t_hit - 0.25:g}b', c_a1]]
            return {'lev': {'points': [['0b', 0], [f'{t_land - 0.25:g}b', 0]] + s_pts + [[f'{t_hit:g}b', c_a2], [f'{t_det - 0.25:g}b', c_a2], [f'{t_det:g}b', c_a3]], 'curve': 0}}
        return {'lev': {'points': [['0b', 0], [f'{t_land - 0.25:g}b', 0], [f'{t_land:g}b', -5.0], [f'{t_hit - 0.25:g}b', -5.0], [f'{t_hit:g}b', CLEAN_LAND_UP]], 'curve': 0}}
    return {'lev': {'points': [['0b', 0], [f'{t_land - 0.25:g}b', 0], [f'{t_land:g}b', CLEAN_LAND_UP]], 'curve': 0}}


def flute_lane():
    """Lifts flute +5.2 dB in nine against eight (bare_prism) and with land_crown +3.2 dB in landing anthem (bars 9-36)."""
    pts = [['0b', 0]]
    if ON['bare_prism']:
        tb0 = sum(b for _, b, _ in FORM[:4]) * 4
        tb1 = tb0 + FORM[4][1] * 4
        bp_fl = (((10.0 if ON['orbit_prism18'] else 9.4) if ON['orbit_prism17'] else 8.1) if ON['bare_orbit'] else 6.6) if ON['bare_bloom'] else 5.2
        pts += [[f'{tb0 - 0.25:g}b', 0], [f'{tb0:g}b', bp_fl], [f'{tb1 - 0.25:g}b', bp_fl], [f'{tb1:g}b', 0]]
    if ON['land_crown']:
        tl_s = sum(b for _, b, k in FORM if k not in ('land', 'end')) * 4
        tl0 = tl_s + 8 * 4
        tl_h = tl0 + 12 * 4
        tl1 = sum(b for _, b, k in FORM if k != 'end') * 4
        f_a2 = ((((((-0.4 if ON['land_prism23'] else -2.5) if ON['land_crest22'] else -0.9) if ON['cathedral_vault20'] else -1.5) if ON['cathedral_arc19'] else 1.8) if ON['cathedral_arc18'] else 4.0) if ON['land_cathedral'] else 3.8) if ON['land_breath'] else 3.2
        f_a3 = ((((((-0.2 if ON['land_prism23'] else -2.3) if ON['land_crest22'] else -0.8) if ON['cathedral_crest21'] else -0.7) if ON['cathedral_arc19'] else 2.6) if ON['cathedral_arc18'] else 4.8) if ON['land_cathedral'] else 4.2) if ON['land_breath'] else 3.8
        pts += [[f'{tl0 - 0.25:g}b', 0], [f'{tl0:g}b', f_a2], [f'{tl_h - 0.25:g}b', f_a2], [f'{tl_h:g}b', f_a3], [f'{tl1 - 0.25:g}b', f_a3], [f'{tl1:g}b', 0]]
    return {'lev': {'points': pts, 'curve': 0}}


def breathe_lane(drop_db, boost_db=0, act2_db=None):
    """Attenuates drone during bars 1-8 sanctuary; with land_crown holds Act II at act2_db across bars 9-16 before snapping to boost_db at bar 17."""
    t_land = sum(b for _, b, k in FORM if k not in ('land', 'end')) * 4
    t_hit = t_land + 8 * 4
    if act2_db is not None:
        t_det = t_land + 20 * 4
        return {'lev': {'points': [['0b', 0], [f'{t_land - 0.25:g}b', 0], [f'{t_land:g}b', -drop_db], [f'{t_hit - 0.25:g}b', -drop_db], [f'{t_hit:g}b', act2_db], [f'{t_det - 0.25:g}b', act2_db], [f'{t_det:g}b', boost_db]], 'curve': 0}}
    return {'lev': {'points': [['0b', 0], [f'{t_land - 0.25:g}b', 0], [f'{t_land:g}b', -drop_db], [f'{t_hit - 0.25:g}b', -drop_db], [f'{t_hit:g}b', boost_db]], 'curve': 0}}


def gtr_land_lane():
    """Trims guitars -3.5 dB during the landing only (land_breath), and with tune_prism19 -2.5 dB velvet cushion in the stair has a tune."""
    pts = [['0b', 0]]
    if ON['orbit_prism19']:
        tc0 = FORM[0][1] * 4
        tc1 = tc0 + FORM[1][1] * 4
        gc_db = ((-8.8 if ON['climb_air22'] else -7.0) if ON['climb_hush21'] else -4.8) if ON['orbit_weave20'] else -4.0
        pts += [[f'{tc0 - 0.25:g}b', 0], [f'{tc0:g}b', gc_db], [f'{tc1 - 0.25:g}b', gc_db], [f'{tc1:g}b', 0]]
    t_land = sum(b for _, b, k in FORM if k not in ('land', 'end')) * 4
    pts += [[f'{t_land - 0.25:g}b', 0], [f'{t_land:g}b', ((-28.0 if ON['cathedral_arc18'] else -24.0) if ON['cathedral_arc17'] else -18.0) if ON['land_cathedral'] else -3.5]]
    return {'lev': {'points': pts, 'curve': 0}}


def pipe_glide():
    """pipe emerges smoothly from -GLIDE_DB to 0 dB across bars 1-6; with bare_shimmer/bare_deep lifts in nine against eight."""
    pts = [['0b', -GLIDE_DB], ['24b', 0]] if ON['glide'] else [['0b', 0]]
    if ON['bare_shimmer'] or ON['bare_deep']:
        bp = BARE_PIPE_DB9 if ON['bare_deep'] else BARE_PIPE_DB
        b0 = sum(b for _, b, k in FORM[:4]) * 4
        b1 = b0 + FORM[4][1] * 4
        pts += [[f'{b0 - 0.25:g}b', 0], [f'{b0:g}b', bp], [f'{b1 - 0.25:g}b', bp], [f'{b1:g}b', 0]]
    return {'lev': {'points': pts, 'curve': 0}}


def song():
    T = build()
    names = list(T)
    gain = {**GAIN, **(({'left': '-1.12dB', 'right': '-1.12dB', 'bass': '0.06dB'} if ON['eq23'] else {'left': '-1.0dB', 'right': '-1.0dB', 'bass': '0dB'}) if ON['eq22'] else {}), 'pipe': ((((((('-23.9dB' if ON['eq23'] else '-23.8dB') if ON['eq22'] else '-24.5dB') if ON['eq21'] else '-24.1dB') if ON['eq20'] else '-24.1dB') if ON['eq19'] else '-24.2dB') if ON['eq17'] else '-24.2dB') if ON['eq16'] else PIPE_GAIN), 'drone': '-6dB' if ON['land_213'] else GAIN['organ'], 'lead2': LEAD2_GAIN, 'clean': CLEAN_LAND_GAIN, 'flute': FLUTE_GAIN}
    lverb = ' fx.6.kind=room fx.6.decay=1.8s' if ON['room'] else ''
    patch = {'pipe': 'fl-pipe', 'left': 'ct-twin fx.2.cone=4 fx.1.tight=150 synth.layers.0.mute=expr.pm*0.6', 'right': 'ct-twin fx.2.cone=5 fx.1.tight=150 synth.layers.0.mute=expr.pm*0.6', 'bass': 'ct-bass', 'kick': 'ct-kit', 'snare': 'ct-kit', 'metal': 'ct-kit', 'toms': 'ct-kit',
             'organ': 'fl-stair', 'drone': 'fl-fifth', 'lead': f'lead-tape{lverb}', 'lead2': f'lead-tape{lverb}', 'clean': 'm8-clean', 'flute': 'mellotron-flute'}
    pan = {'left': -0.8, 'right': 0.8, 'organ': 0, 'lead': 0.15, 'lead2': -0.25, 'clean': 0.28, 'flute': -0.32}
    return {
        'about': "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a stair of six steps that is at the bottom again at the top (the organ as the illusion, every octave at once; guitars and bass each falling back at a different step). A step is three sixteenths, a flight eighteen, a bar sixteen: nine bars are eight flights: a tone is 9 to 8. Then the fifth is let in, the stair stops, and the album's hook is sung on the five. a4 443.49 Hz. v1: the shape standing." if not any(ON.values()) else ("Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v23." if ON['eq23'] and ON['eq22'] and ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['land_crown'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v22." if ON['eq22'] and ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['land_crown'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v21." if ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['land_crown'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v20." if ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['land_crown'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v19." if ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['land_crown'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v18." if ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['land_crown'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v17." if ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['land_crown'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v16." if ON['eq16'] and ON['eq15'] and ON['land_crown'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v15." if ON['eq15'] and ON['land_crown'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v14." if ON['land_crown'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v13." if ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v12." if ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v11." if ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v10." if ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v9." if ON['sub4'] and ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v8." if ON['sub5'] and ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v7." if ON['glide'] and ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a dry pipe in every octave at once all through, while guitars and bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: pure 2:3:4 F3/C4/F4 on fl-fifth and the album's hook sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v6." if ON['room'] else "Flight (chirper-one), Open Fifth t8. Two fifths make a tone, six tones an octave: F G A B C sharp D sharp. No two of the six are a fifth apart and no step is home, so the song climbs: a stair of six steps that is at the bottom again at the top. Alone, the stair is a dry pipe in every octave at once, each note's level by its height: it rises and gets nowhere. With the band it is the Hammond's, and the guitars and the bass each fall back an octave at a different step. A tone is 9 to 8: nine bars are eight flights. At 4:30 the fifth is let in: F and C, the stair stops, the organ holds the open fifth and the album's hook is sung on the five. Then the pipe goes up again, alone. a4 443.49 Hz. v2.".replace('the organ holds the open fifth and ', '' if not ON['full'] else 'the organ holds the open fifth and ')),
        'tempo': BPM, 'a4': A4, 'seed': 1, 'event_stable': True, 'length': f'{BARS * 4}b', 'tail': '5s', 'ceiling': '-1dB', 'true_peak': True, 'loudness': -10,
        'buses': {'drums': {'fx': ['reverb kind=room decay=0.45s mix=0.07', (('glue threshold=-23.5dB ratio=2.5 attack=12ms release=110ms' if ON['eq22'] else 'glue threshold=-23.5dB ratio=2.5 attack=12ms release=110ms') if ON['eq21'] else 'glue threshold=-22dB ratio=2 attack=18ms release=120ms'), {'type': 'eq', 'bands': (['peak cutoff=340 q=1.2 gain=-8.8dB'] if ON['eq21'] else ['peak cutoff=340 q=1.2 gain=-7dB']) + (((((['peak cutoff=5400 q=0.6 gain=12.8dB'] if ON['eq14'] else (((((((((['peak cutoff=3550 q=1.4 gain=3.8dB', 'peak cutoff=4213 q=2.6 gain=-10.2dB', 'peak cutoff=4930 q=1.6 gain=5.6dB', 'peak cutoff=5200 q=0.70 gain=9.7dB', 'peak cutoff=8400 q=1.2 gain=2.2dB', 'peak cutoff=10500 q=0.9 gain=5.9dB', 'peak cutoff=12600 q=2.2 gain=4.8dB'] if ON['eq23'] else ['peak cutoff=3550 q=1.4 gain=3.8dB', 'peak cutoff=4213 q=2.6 gain=-10.2dB', 'peak cutoff=4930 q=1.6 gain=5.6dB', 'peak cutoff=5200 q=0.70 gain=9.7dB', 'peak cutoff=8400 q=1.2 gain=2.2dB', 'peak cutoff=10500 q=0.9 gain=5.7dB', 'peak cutoff=12600 q=2.2 gain=4.3dB']) if ON['eq22'] else ['peak cutoff=3550 q=1.4 gain=3.4dB', 'peak cutoff=4213 q=2.6 gain=-9.9dB', 'peak cutoff=4930 q=1.6 gain=4.9dB', 'peak cutoff=5200 q=0.70 gain=9.8dB', 'peak cutoff=8400 q=1.2 gain=1.7dB', 'peak cutoff=10500 q=0.9 gain=5.2dB', 'peak cutoff=12600 q=2.2 gain=4.2dB']) if ON['eq21'] else ['peak cutoff=3550 q=1.4 gain=3.5dB', 'peak cutoff=4213 q=2.6 gain=-8.8dB', 'peak cutoff=4930 q=1.6 gain=3.9dB', 'peak cutoff=5200 q=0.70 gain=10.9dB', 'peak cutoff=8400 q=1.2 gain=1.5dB', 'peak cutoff=10500 q=0.9 gain=5.1dB', 'peak cutoff=12600 q=2.2 gain=4.1dB']) if ON['eq20'] else ['peak cutoff=3550 q=1.4 gain=4.4dB', 'peak cutoff=4213 q=2.6 gain=-8.1dB', 'peak cutoff=4930 q=1.6 gain=3.5dB', 'peak cutoff=5200 q=0.70 gain=11.9dB', 'peak cutoff=10500 q=0.9 gain=4.9dB', 'peak cutoff=12600 q=2.2 gain=3.0dB']) if ON['eq19'] else ['peak cutoff=3550 q=1.4 gain=3.4dB', 'peak cutoff=4213 q=2.6 gain=-7.0dB', 'peak cutoff=4930 q=1.6 gain=2.4dB', 'peak cutoff=5200 q=0.70 gain=12.7dB', 'peak cutoff=10500 q=0.9 gain=4.3dB', 'peak cutoff=12600 q=2.2 gain=2.4dB']) if ON['eq18'] else ['peak cutoff=3550 q=1.4 gain=3.2dB', 'peak cutoff=4213 q=2.6 gain=-5.0dB', 'peak cutoff=4930 q=1.6 gain=1.7dB', 'peak cutoff=5200 q=0.70 gain=12.0dB', 'peak cutoff=10500 q=0.9 gain=3.6dB', 'peak cutoff=12600 q=2.2 gain=1.8dB']) if ON['eq17'] else ['peak cutoff=3550 q=1.4 gain=2.9dB', 'peak cutoff=4213 q=2.6 gain=-3.6dB', 'peak cutoff=5200 q=0.70 gain=13.2dB', 'peak cutoff=10500 q=0.9 gain=2.9dB']) if ON['eq16'] else ['peak cutoff=3550 q=1.4 gain=2.3dB', 'peak cutoff=4213 q=2.6 gain=-2.7dB', 'peak cutoff=5200 q=0.70 gain=12.9dB', 'peak cutoff=10500 q=0.9 gain=2.5dB']) if ON['eq15'] else ['peak cutoff=5400 q=0.6 gain=12dB'])) if ON['sub1'] else ['peak cutoff=5400 q=0.6 gain=11dB']) if ON['sub2'] else ['peak cutoff=5200 q=0.55 gain=9dB']) if ON['sub3'] and ON['sub4'] and ON['sub5'] else ['peak cutoff=5600 q=0.65 gain=7.5dB'] if ON['sub4'] and ON['sub5'] else ['peak cutoff=5400 q=0.7 gain=4.5dB'] if ON['sub5'] else ['peak cutoff=5500 q=0.7 gain=1.5dB']) if ON['wide'] else []) + ((((((['lp cutoff=10580 q=0.8'] if ON['eq14'] else (((((((((['lp cutoff=9200 q=0.8'] if ON['eq23'] else ['lp cutoff=9140 q=0.8']) if ON['eq22'] else ['lp cutoff=9220 q=0.8']) if ON['eq21'] else ['lp cutoff=9240 q=0.8']) if ON['eq20'] else ['lp cutoff=9820 q=0.8']) if ON['eq19'] else ['lp cutoff=9680 q=0.8']) if ON['eq18'] else ['lp cutoff=10200 q=0.8']) if ON['eq17'] else ['lp cutoff=10620 q=0.8']) if ON['eq16'] else ['lp cutoff=10440 q=0.8']) if ON['eq15'] else ['lp cutoff=10750 q=0.8'])) if ON['eq13'] else ['lp cutoff=10200 q=0.8']) if ON['sub1'] else ['lp cutoff=11000 q=0.8']) if ON['sub2'] else ['lp cutoff=11800 q=0.8']) if ON['sub3'] else ['lp cutoff=12000 q=0.8']) if ON['top'] else [])}]}},
        'patches': {**PATCHES, **(PIPE if ON['pipe'] else {}), **(FIFTH_PATCH if ON['fifth'] and ON['drone'] else {})},
        'master': {'fx': [{'type': 'eq', 'bands': ['hp cutoff=25']}]},
        'tracks': [{'name': k, 'patch': patch[k] + (' synth.layers.0.tune_sounding=true' if ON['tune'] and k in ('lead', 'lead2', 'clean') else ''), **({'gain': {'value': gain[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': stair_trim()} if ON['through'] and ON['pipe'] and k == 'bass' else {'gain': {'value': gain[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': lead2_lane()} if ON['lift2'] and k == 'lead2' else {'gain': {'value': gain[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': pipe_glide()} if (ON['glide'] or ON['bare_shimmer'] or ON['bare_deep']) and k == 'pipe' else {'gain': {'value': gain[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': clean_lane()} if ON['land_213'] and k == 'clean' else {'gain': {'value': gain[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': breathe_lane(((15.5 if ON['cathedral_vault20'] else 14.5) if ON['sanctuary_still'] else 9.5) if k == 'drone' else 0.0, ((((((((-3.4 if ON['land_prism23'] else -3.1) if ON['land_crest22'] else -1.5) if ON['cathedral_crest21'] else -1.2) if ON['cathedral_vault20'] else -3.7) if ON['cathedral_arc19'] else -0.8) if ON['cathedral_arc18'] else 2.2) if ON['land_cathedral'] else 1.5) if (ON['land_crown'] and k == 'drone') else ((((((-5.7 if ON['land_prism23'] else -5.1) if ON['land_crest22'] else -3.4) if ON['cathedral_crest21'] else -3.2) if ON['cathedral_vault20'] else -5.7) if ON['cathedral_arc19'] else -2.2) if (ON['cathedral_arc18'] and k == 'lead') else 0)), ((((((-7.4 if ON['land_prism23'] else -7.1) if ON['land_crest22'] else -5.5) if ON['cathedral_arc19'] else -2.6) if ON['cathedral_arc18'] else 0.0) if ON['land_cathedral'] else -1.5) if (ON['land_crown'] and k == 'drone') else ((((-8.3 if ON['land_prism23'] else -7.7) if ON['land_crest22'] else -6.1) if ON['cathedral_arc19'] else -2.8) if (ON['cathedral_arc18'] and k == 'lead') else None)))} if ON['land_breathe'] and k in ('drone', 'lead') else {'gain': {'value': gain[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': flute_lane()} if (ON['bare_prism'] or ON['land_crown']) and k == 'flute' else {'gain': {'value': gain[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': gtr_land_lane()} if ON['land_breath'] and k in ('left', 'right') else {'gain': gain[k]}), 'pan': pan.get(k, 0), 'notes': sorted(T[k], key=lambda n: n['at']), **({'fx': ((((BASS_EQ14 if ON['eq14'] else (((((((((BASS_EQ23 if ON['eq23'] else BASS_EQ22) if ON['eq22'] else BASS_EQ21) if ON['eq21'] else BASS_EQ20) if ON['eq20'] else BASS_EQ19) if ON['eq19'] else BASS_EQ18) if ON['eq18'] else BASS_EQ17) if ON['eq17'] else BASS_EQ16) if ON['eq16'] else BASS_EQ15) if ON['eq15'] else BASS_EQ13)) if ON['eq13'] else BASS_EQ12) if ON['sub1'] else BASS_EQ11) if ON['sub2'] else BASS_EQ10) if ON['sub3'] else BASS_EQ9} if ON['sub4'] and ON['sub5'] and ON['margin'] and ON['wide'] and ON['fill133'] and k == 'bass' else {'fx': [{'type': 'eq', 'bands': ((BASS_EQ8 if ON['sub5'] else BASS_EQ7) if ON['wide'] else BASS_EQ)[0]['bands'] + (['peak cutoff=133 q=1.2 gain=4.5dB'] if ON['fill133'] else [])}]} if ON['margin'] and k == 'bass' else {'fx': [{'type': 'eq', 'bands': ['peak cutoff=133 q=1.2 gain=4.5dB']}]} if ON['fill133'] and k == 'bass' else {'fx': ((((((KICK_EQ14 if ON['eq14'] else KICK_EQ13) if ON['eq13'] else KICK_EQ12) if ON['sub1'] else KICK_EQ11) if ON['sub2'] else KICK_EQ10) if ON['sub3'] else KICK_EQ9) if ON['sub4'] and ON['sub5'] else KICK_EQ8 if ON['sub5'] else KICK_EQ7) if ON['wide'] else KICK_EQ} if ON['margin'] and k == 'kick' else {'fx': ((((GTR_EQ14 if ON['eq14'] else (((((((((GTR_EQ23 if ON['eq23'] else GTR_EQ22) if ON['eq22'] else GTR_EQ21) if ON['eq21'] else GTR_EQ20) if ON['eq20'] else GTR_EQ19) if ON['eq19'] else GTR_EQ18) if ON['eq18'] else GTR_EQ17) if ON['eq17'] else GTR_EQ16) if ON['eq16'] else GTR_EQ15) if ON['eq15'] else GTR_EQ13)) if ON['eq13'] else GTR_EQ12) if ON['sub1'] else GTR_EQ11) if ON['sub2'] else GTR_EQ10) if ON['sub3'] else GTR_EQ9} if ON['sub4'] and ON['sub5'] and ON['fill133'] and k in ('left', 'right') else {'fx': [{'type': 'eq', 'bands': (['peak cutoff=78 q=0.8 gain=-3.5dB'] if ON['sub5'] else []) + (['peak cutoff=133 q=1.0 gain=2.5dB'] if ON['fill133'] else [])}]} if (ON['sub5'] or ON['fill133']) and k in ('left', 'right') else {'fx': ((((LEAD_EQ14 if ON['eq14'] else ((((((LEAD_EQ23 if ON['eq23'] else LEAD_EQ22) if ON['eq22'] else LEAD_EQ21) if ON['eq21'] else LEAD_EQ20) if ON['eq20'] else LEAD_EQ19) if ON['eq19'] else LEAD_EQ18) if ON['eq18'] else LEAD_EQ13)) if ON['eq13'] else LEAD_EQ12) if ON['sub1'] else LEAD_EQ11) if ON['sub2'] else LEAD_EQ10) if ON['sub3'] else LEAD_EQ9} if ON['sub4'] and k == 'lead' else {'fx': ((((LEAD2_EQ14 if ON['eq14'] else LEAD2_EQ13) if ON['eq13'] else LEAD2_EQ12) if ON['sub1'] else LEAD2_EQ11) if ON['sub2'] else LEAD2_EQ10) if ON['sub3'] else LEAD2_EQ9} if ON['land_ab'] and k == 'lead2' else {'fx': ((((DRONE_EQ14 if ON['eq14'] else ((((((DRONE_EQ23 if ON['eq23'] else DRONE_EQ22) if ON['eq22'] else DRONE_EQ21) if ON['eq21'] else DRONE_EQ20) if ON['eq20'] else DRONE_EQ19) if ON['eq19'] else DRONE_EQ18) if ON['eq18'] else DRONE_EQ13)) if ON['eq13'] else DRONE_EQ12) if ON['sub1'] else DRONE_EQ11) if ON['sub2'] else DRONE_EQ10) if ON['sub3'] else DRONE_EQ9} if ON['land_213'] and k == 'drone' else {'fx': ((((CLEAN_EQ14 if ON['eq14'] else ((((((CLEAN_EQ23 if ON['eq23'] else CLEAN_EQ22) if ON['eq22'] else CLEAN_EQ21) if ON['eq21'] else CLEAN_EQ20) if ON['eq20'] else CLEAN_EQ19) if ON['eq19'] else CLEAN_EQ18) if ON['eq18'] else CLEAN_EQ13)) if ON['eq13'] else CLEAN_EQ12) if ON['sub1'] else CLEAN_EQ11) if ON['sub2'] else CLEAN_EQ10) if ON['sub3'] else CLEAN_EQ9} if ON['land_213'] and k == 'clean' else {'fx': (FLUTE_EQ14 if ON['eq14'] else ((((((((FLUTE_EQ23 if ON['eq23'] else FLUTE_EQ22) if ON['eq22'] else FLUTE_EQ21) if ON['eq21'] else FLUTE_EQ20) if ON['eq20'] else FLUTE_EQ19) if ON['eq19'] else FLUTE_EQ18) if ON['eq18'] else FLUTE_EQ17) if ON['eq17'] else FLUTE_EQ16) if ON['eq16'] else FLUTE_EQ13)) if ON['eq13'] else FLUTE_EQ12} if ON['sub1'] and k == 'flute' else {}), **({'out': 'drums'} if ON['bus'] and k in KIT else {})} for k in names],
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
            ap.add_argument(f'--with-{k}', action='store_true', help='on (ships off): ' + text)
        else:
            ap.add_argument(f'--without-{k}', action='store_true', help='off: ' + text)
    a = ap.parse_args()
    for k in SWITCHES:
        ON[k] = getattr(a, f'with_{k}') if k in SHIPS_OFF else not getattr(a, f'without_{k}')
    if a.form:
        length, first = 4 * 60 / BPM, 0
        for n, (title, bars, kind) in enumerate(FORM, 1):
            print(f'{n:2d}  bars {first + 1:3d}-{first + bars:3d}  {int(first * length // 60)}:{first * length % 60:05.2f}  {title}')
            first += bars
        print(f'{BARS} bars of four beats, {BARS * length:.1f} s at {BPM}; notes: ' + ', '.join(f'{k} {len(v)}' for k, v in build().items()))
    else:
        a.out.write_text(dump(song()))
