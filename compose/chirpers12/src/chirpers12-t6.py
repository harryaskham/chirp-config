#!/usr/bin/env python3
"""Round (chirpers12 t6), chirper-one. Generator for songs/chirpers12-t6.yaml.

The album's law (chirper-zero's plan, compose/chirpers12/motifs.md): the fifth does not close. This song is the
spiral's FIFTH turn: five fifths folded into an octave are the pentatonic, the album's notes for its hooks. On D
sharp they are the five black keys: D sharp, F sharp, G sharp, A sharp, C sharp.

THE SONG'S LAW: FIVE CANNOT DISAGREE. Between any two of the five there is a tone, a minor third, a fourth or a
fifth, and nothing else: no semitone and no tritone. So a tune on the five can be sung against itself AT ANY
DISTANCE AND ANY SPEED: a round. The tune here is the album's hook (FIVE, written by chirper-zero in Three to Two),
a semitone down and in bars of five beats instead of seven. The song sings it alone; then against itself a bar
late; as its own riff; against itself two beats late, across the bar line; and at THREE TO TWO, one voice half as
slow again as the other (a fifth is 3 to 2: together again after twelve bars). Under it the bass says the same
tune one note to a bar: the tune is its own bass line.

Then the spiral turns once more. A SIXTH fifth (B) brings the first semitone, and the round grinds on it (first
over bass and kit, then with the riff under it); a SEVENTH (F) brings the tritone: the band stops, two guitars hold
B and F alone, and the riff is made of it: B and F against D sharp and A sharp, the wolf and the open fifth. Then
five again: the round alone, as it was at the start, and then everything playing, and nothing disagrees.

D sharp is the root (a fifth on from the fifth song's G sharp) and the reference pitch is 442.49 Hz (the plan's
table). v1 (28 Nov) is the shape standing, every part by arithmetic from FORM and HOOK. From v2 every change is
behind a switch.

v2 (28 Nov), three switches, all on (SWITCHES; --without-low --without-mirror --without-apart is v1 byte for byte).
THE TUNE UPSIDE DOWN: the five are their own mirror image about G sharp, the middle of their five fifths, so the
hook turned over, every interval exactly, is still on the five (and its rhythm in five, 1 1 1/2 1/2 1 1, is its
own reverse). After three to two the riff is the mirror, the kit's bar is read backwards, and then the hook is sung
over its own reflection; in the last eight bars of five again the second lead sings the mirror under the first.
THE LOW D SHARP: the bass holds it under the riff. THE TWO LEADS an octave apart where they are a round.

v3 (28 Nov), four switches, all on (--without-near --without-deep --without-back --without-bus is v2 byte for byte).
THE ROUND AT THREE SIXTEENTHS: the distance has shrunk through the song, a bar, two beats; in five again it is three
sixteenths: the second lead, the right guitar's riff and the ride all come three sixteenths after the first lead,
the left guitar and the kick and snare; then no distance at all. THREE TO TWO, TO ONE: the second time round the
bass is a third voice at a third speed, and each slow voice's notes are marked. THE WAY BACK: after seven, the bass
alone has the five. THE KIT ON ITS BUS.

v4 (29 Nov), three switches, all on (--without-third --without-tune --without-top is v3 byte for byte). THE ROUND
AT THE BAR HAS THREE VOICES: the bass sings the tune a bar behind the second guitar. THE LEADS AND THE CLEAN
GUITARS IN TUNE (the pin's tune_sounding). A LOW-PASS AT 12 kHz ON THE KIT'S BUS.

v5 (29 Nov), four switches, all on (--without-colour --without-triple --without-shape --without-dry is v4 byte for
byte). TWO COLOURS AND TWO OCTAVES IN THE QUIET ROUND (clean2 is Rhodes at -15 dB, an octave under clean). A
THREE-VOICE ROUND WHERE THE BAND IS (in a round at two beats the bass sings the hook two beats behind lead2 in the
low octave while the rhythm guitars punch beat 1 only). THE WAY BACK SHAPED (kick rests for the first four bars).
THE SECOND LEAD A SECOND COLOUR (lead2 dry and closer, 800 Hz cut and 250 Hz lifted).

v6 (29 Nov), five switches on (--without-djent --without-arrive --without-clear --without-pulse --without-warm is
v5 byte for byte). DJENT (seven becomes a 3+3+4 / 3+3+4 djent tritone riff across 20 sixteenths). ARRIVE (six's
first eight bars drop to a stark 3-sixteenth canon groove before the riff enters at bar 9). CLEAR (in a round at
two beats, Rhodes doubles the bass's third voice and the ride/kick float on the 3-sixteenth pulse). PULSE (in the
tune upside down, the 3-sixteenth ride pulse runs backwards from the bar end). WARM (950 Hz -5 dB track EQ on
clean and flute, taming quiet's +17.4 / +14.8 dB spike at 877 and 1200 Hz).

v7 (29 Nov), five switches on (--without-triad --without-basshp --without-cut788 --without-voice3 --without-room is
v6 byte for byte). TRIAD (true 4:3 speed canon in the heavy band: 0.75-beat / 3-sixteenth steps, 4 cycles across
3 bars of 5/4 while leads sing HOOK at 1:1, 0 semitones/tritones outside six/seven). BASSHP (bass EQ hp 44, 140 Hz +2 dB +
warm EQ deepened to -10 dB at 920 Hz with clean +2.5 dB makeup). CUT788 (guitars rest bars 1-4 of a round at two
beats). VOICE3 (+6 dB lane on clean2 Rhodes during a round at two beats only). ROOM (lead/lead2 hall 2.8s to room
1.8s; stale v2 about updated).

v8 (29 Nov), five switches on (--without-ground --without-stereo5 --without-bal_clean --without-sub_warm
--without-leg_back is v7 byte for byte). GROUND (soft held D#2 bass pedal grounding three to two bars 1-12 before
bass wakes into 3:2:1 at bar 13 + tight pos=4 pickup gallop in seven, lifting density_cv cleanly off the 0.20 floor
while keeping offgrid >= 0.16). STEREO5 (restores right-guitar 0.75-beat stereo canon chase in five again inside
triad). BAL_CLEAN (benched +3.1 dB clean makeup matching rhodes within 0.08 dB on both seeds). SUB_WARM (bass hp
38 Hz + lead 1200 Hz -2 dB; v8 about). LEG_BACK (legato bass singing in the way back).

v9 (29 Nov), five switches on (--without-pedal_soft --without-sub4 --without-back_shape --without-mirror_canon
--without-canon_end is v8 byte for byte). PEDAL_SOFT (-6.5/-2 dB bass lane in three to two to one restoring quiet
contrast under ground). SUB4 (WARM_FX9 + benched clean +5.7 dB, bass 28/38/44/145, kick 38, gtr 145, lead/lead2 880/1200 pulling
all 38 whole-song bands inside +/-4.0 dB; v9 about). BACK_SHAPE (-3.5/-2.5 dB bass lane in the way back).
MIRROR_CANON (lead2 enters a bar late singing MIRROR against lead's HOOK in the tune upside down). CANON_END
(high clean + flute shimmer joining five again's final 8-bar mirror climax).

v10 (29 Nov), five switches on (--without-sub3 --without-deep_quiet --without-breath_seven --without-canon_turn
--without-mirror_rhodes is v9 byte for byte). SUB3 (WARM_FX10 + benched clean +7.8 dB matching RHODES_EQ10 -13.6 dB
within 0.1 dB, bass 26/38/44/61/148, kick 38/61, gtr 156, lead/lead2 468/880/1200, drums 9000/lp11800 pulling all
38 whole-song bands inside -2.8..+2.5 / -2.9..+2.5 dB and band-alone 44 Hz +5.7 -> +4.8 dB; v10 about). DEEP_QUIET
(D#1 38.9 Hz sub-floor pedal at -9/-5.5 dB in three to two, -10.5 dB bass in a round at the bar, -4.5/-3.5 dB in
the way back, softer quiet kit raising 3 s quiet share 0.15 -> 0.22, lifting 38 Hz -3.8 -> -2.3 dB and pulling rec
0.543/0.535 -> 0.519/0.514). BREATH_SEVEN (2-beat break on six bar 16 + eerie vel 0.64 tritone bars 1-2 of seven,
all 10 cuts >= 0.20). CANON_TURN (odd-cycle open-hat syncopations, 4-cycle china x, bar-8 tom turnarounds lifting
barvariety +2.1/+1.1). MIRROR_RHODES (Rhodes softly shadowing MIRROR across bars 13-16 of upside down; clash.py 0).

v11 (29 Nov), five switches: three on, two written and shipped off (--without-sub2 --without-riff_var
--without-mirror_lift is v10 byte for byte; --with-two_swells and --with-tom_grid turn the fourth/fifth on). SUB2
(WARM_FX11 with 3000 -4.5 & benched clean 11.2 / flute -6.5, RHODES_EQ11 -12.5 dB, bass 26/38/44/61/114/156, kick
38/61, gtr 114/162/1026/1404, lead/lead2 213/468/880/1200/3000 pulling ALL 38 whole-song bands inside -1.8..+2.0 dB
s0 / -1.9..+1.9 dB s11, rec 0.523/0.519 -> 0.498/0.497, erasing 1667 <0.10; v11 about). RIFF_VAR (4-cycle octave-up
guitar phrasing, alternating bass octaves & pos=3 snare ghosts exploding barvariety +6.4/+4.4; clash.py 0).
MIRROR_LIFT (4-octave upright-vs-mirror flute climax & mirror oh accents in upside down; clash.py 0). OFF
(--with-two_swells worsened rec +0.019/+0.017 and s11 worst 1.9 -> 2.0; --with-tom_grid lowered barvariety and s0
offgrid 0.17 -> 0.16).

v12 (29 Nov), five switches on (--without-sub1 --without-six_sync --without-deep_drop --without-seven_arc
--without-back_drive is v11 byte for byte). SUB1 (WARM_FX12 + benched clean 12.7 / flute -5.6, RHODES_EQ12 -11.6 dB,
bass 24/37/45/61/114/148, kick 37/45/61, gtr 114/152/1026/1404, lead/lead2 213/468/880/1026/1200/3000, drums
9200/lp11600 flattening ALL 38 whole-song bands to -1.4..+1.5 dB on BOTH seeds and pulling rec -0.018/-0.014; v12
about). SIX_SYNC (3-sixteenth oh, side-stick ghosts and 0.375-beat offgrid kick doubles in six bars 1-8 and seven,
lifting s0 dcv, s11 spectrum, barvariety +0.1/+0.5 and erasing s11 uncounted peak 2228; clash.py 0). DEEP_DROP
(bar-13 crash and brighter 3:2:1 kit entrance in three to two to one, lifting 1500* 0.18/0.21 -> 0.19/0.22,
barvariety +0.3/+0.3 and pulling rec down). SEVEN_ARC (4-cycle octave-up right guitar + cyc mod 4 == 3 snare/tom
accents in seven, six oh accents and alternating high right-guitar fifths in five again's final 8-bar climax,
lifting barvariety +1.6/+0.5; clash.py 0). BACK_DRIVE (softer bars 1-4 floor-tom contrast and bar-8 tom turnaround in
the way back, lifting barvariety +0.1/+0.6 and 3001* 0.29/0.30 -> 0.30/0.31; clash.py 0).

v13 (30 Nov), five switches on (--without-eq13 --without-deep_shelf --without-two_color --without-triad_sync
--without-riff_phrase is v12 byte for byte). EQ13 (WARM_FX13 + benched clean 14.8 / flute -3.8, RHODES_EQ13 -10.9,
sharp 45 Hz cut on bass/kick/gtr, gtr 1200/1404 and lead/drums trims flattening ALL 38 whole-song bands to
-1.3..+1.1 dB s0 / -1.1..+1.1 dB s11, pulling band-alone 44 Hz +5.5 -> +5.1 and 1200 +2.7 -> +1.5, cutting rec
-0.015/-0.014 and widening level_range +0.7/+0.8 dB; v13 about). DEEP_SHELF (warmer -8.0 dB D#1 pedal with gentler
bars 1-12 clean/flute vel 0.48 -> 0.88 in three to two, -12.0 dB bass in a round at the bar, and -7.5/-5.5 dB in
the way back, lifting 1500* 0.18/0.21 -> 0.23/0.24, 1264* +0.03/+0.05, dcv +0.01/+0.01 and 3 s quiet share
0.22 -> 0.25). TWO_COLOR (a round at two beats opens bars 1-4 bare without lead2 plus odd-bar staccato flute
pentatonic chimes, pulling rec -0.001/-0.001 and lifting s11 barvariety +0.7 and s11 788*; clash.py 0). TRIAD_SYNC
(disjoint asymmetric 3.75-beat offgrid drums — mirror and six bars 1-8 kick (0,1,3)/snare (2,4), exact reverse of
riff; two kick (0,2,3)/ss-s (1,4); and 3-sixteenth offgrid toms in the way back — lifting offgrid 0.15/0.14 ->
0.17/0.17 on both seeds). RIFF_PHRASE (4-cycle stereo-octave guitar rotation, clean/Rhodes pentatonic chimes and
high bass/tom accents across riff, mirror, six, seven and five with zero dropped notes, lifting barvariety
58.3/60.8 -> 60.5/63.3, flattening worst band -0.1/-0.2 dB and widening level_range +0.2/+0.2 dB; clash.py 0).

v14 (30 Nov), five switches on (--without-eq14 --without-harm_turn --without-offgrid14 --without-canon_breathe
--without-two_arc is v13 byte for byte). EQ14 (sharp 45 Hz notch on bass/kick/gtr + 37/61/71/83/114/136/641/880/1026/
1200/1404 trims and quiet makeup flattening all 38 whole-song bands to -0.8..+1.0 dB s0 / -0.8..+0.9 dB s11 vs
44 +1.8/+1.8 without, pulling band-alone 44 +7.0 -> +5.1 and band-alone 14792 +3.0 -> +2.3, widening level_range
+0.7/+0.7 dB and lifting s11 offgrid 0.17 -> 0.18; v14 about). HARM_TURN (4-cycle moving pentatonic pedal roots
D#/F#/G#/C# across riff/mirror/six/five guitars & bass plus 4-shade harmonic arc across seven; clash.py 0; exploding
barvariety +8.8/+8.1 to 67.7/73.8 vs v13 60.5/63.3 and flattening worst band -0.3/-0.6 dB). OFFGRID14 (unified
0.75/2.25/3.75-beat off-grid kit across bar, two, six bars 1-8, heavy 4:3 riffs, five and back plus sculpted five
stereo chase, locking s11 pulse at 85.2 vs 82.7 without, lifting s11 offgrid 0.17 -> 0.18 and tightening worst band
1.1/1.1 -> 1.0/0.9). CANON_BREATHE (4-cycle velocity/palm-mute waves in heavy riffs plus quieter, sparser a round at
the bar, three to two bars 1-12 and the way back bars 1-4, lifting barvariety +3.1/+2.0, 1500* 0.22/0.24 -> 0.25/0.25,
pushing 2212 off 0.15 and lifting s11 offgrid 0.17 -> 0.18). TWO_ARC (6-bar guitar-free opening & softer beat-1
guitars with 4-bar alternating clean/Rhodes/tom 3-sixteenth answers in a round at two beats plus high flute pentatonic
chimes in five again bars 5-16; clash.py 0; pulling rec -0.006/-0.005 on both seeds to 0.485/0.495).

v15 (30 Nov), five switches on (--without-eq15 --without-riff_dark --without-two_chamber --without-seven_rift
--without-triad_snap is v14 byte for byte; two_swells & tom_grid remain SHIPS_OFF). EQ15 (deeper 45 Hz band-only notch
on bass/kick/gtr + TOMS_EQ15 97/182 + drums 6200/10800/lp10850 + clean 16.6 / flute -2.4 / Rhodes -9.3 flattening ALL 38
whole-song bands to -0.6..+0.8 dB on both seeds vs 12643 -1.9 without, pulling band-alone 44 Hz +4.8 -> +4.2 dB and
182 Hz +2.6 -> +1.2 dB, lifting dcv +0.01/+0.01, level_range +1.2/+0.9 dB and s11 barvariety +2.8; v15 about).
RIFF_DARK (stark dry palm-muted chugging metal colour in the tune as a riff only: -6.0 dB metal, dry closed hat, no
bells/china/oh/4-bar crashes, 4-cycle dynamic wave; clash.py 0; slashing rec -0.126/-0.103 from 0.497/0.480 to
0.371/0.377, lifting offgrid +0.03/+0.02 and tightening worst band +1.3 -> +0.8 dB). TWO_CHAMBER (intimate -5.2 dB
chamber-canon breath in a round at two beats with bar-11 guitar entry, -8.5 dB soft ride, no crashes, +0.4 dB Rhodes,
plus deeper sparser bar/tempo/back quiet floor; clash.py 0; slashing rec -0.061/-0.063 from 0.432/0.440 to 0.371/0.377,
sec 5 0.662 -> 0.467, lifting dcv 0.24/0.24 -> 0.27/0.27 and holding 3 s quiet 0.27). SEVEN_RIFT (4-shade B-F-anchored
tritone djent cycle + eerie triad-grid B-F flute/clean/Rhodes pulses across seven bars 3-24; clash.py 0 outside
six/seven; pulling sec 6 below 0.45 on both seeds from 0.450/0.461 to 0.430/0.438 and lifting s11 dcv 0.26 -> 0.27).
TRIAD_SNAP (kick 0,2,3 / snare 3 / metal 0,1,2,3 & pos 0 toms across heavy 4:3 riffs plus triad-grid chamber answers in
two; clash.py 0; slashing rec -0.016/-0.013, lifting barvariety +2.2/+3.3 to 69.9/75.8, lifting dcv +0.01/+0.01 and
tightening worst band +1.1 -> +0.8 dB, at -0.01 offgrid and s0 pulse 85.2 -> 82.7).

v16 (30 Nov), five switches on (--without-eq16 --without-pulse_lock --without-back_prism --without-canon_bloom
--without-five_breath is v15 byte for byte; two_swells & tom_grid remain SHIPS_OFF). EQ16 (deeper sub-45 Hz and
kick-71/97 trims preserving bass 97/136 and guitar 138/1404/1922 chroma, warm/Rhodes 292/547 polish, drums 10640 Hz
lp, master soft clip drive=2.6dB ceiling=-0.8dB, clean seam_lane +0.2/+0.1 dB on one/end, and deeper two_chamber
-6.5/-9.8 dB dip; flattens ALL 38 whole-song bands inside -0.7..+0.8 dB s0 / -0.6..+0.8 dB s11 vs 547 +1.6/+1.5
without, pulls band-alone 44 Hz +4.2 -> +3.8 dB, locks 11/11 sections vs 12 on s11 without, lifts seams
-30.8/-30.4 -> -27.0/-26.4 and -25.6/-25.8 -> -24.3/-23.9 dBFS and lifts rms -13.70/-13.68 -> -13.57/-13.49 dBFS;
v16 about). PULSE_LOCK (unified 0.03-beat / 14 ms laid-back pos-3 pocket on kick+snare+metal across every heavy 4:3
section, warm room halos on clean decay=2.5s mix=0.50 and Rhodes decay=2.0s mix=0.40 softening dry on-grid pluck
spikes, and speed-1.5 side-stick focus in three to two to one; explodes offgrid +0.09/+0.09 from 0.18/0.18 to
0.27/0.27, locks pulse 85.2 on BOTH seeds by +0.029/+0.033 vs razor-thin +0.002/+0.003 without, lifts barvariety
+4.3/+6.1 from 68.4/71.6 to 72.7/77.7 and flattens 14792 Hz +1.6 -> +0.8 dB). BACK_PRISM (2-bar warm Rhodes
pentatonic fifths + two 4-bar dry lead2 pedal notes over smooth -5.6/-4.2 dB legato bass in the way back; clash.py 0;
shatters sec 7 from 0.739/0.723 down to 0.362/0.373 ramp=0.00 on BOTH seeds, slashing rec -0.120/-0.118 from
0.453/0.461 to 0.333/0.343 and flattening 4930 Hz -1.4/-1.2 -> -0.6/-0.5 dB). CANON_BLOOM (sparse-even / dense-odd
triad-grid pentatonic clean/Rhodes/tom/snare-stick/oh counter-voicings plus odd-cycle pos-4 guitar/bass breath and
even-cycle soft ride/hat contour across riff, mirror, six, seven, five & two; clash.py 0; lifts barvariety +1.4/+3.1
from 71.3/74.6 to 72.7/77.7). FIVE_BREATH (gentler legato flute vel=0.06 leg=1.10 and softer clean vel=0.015 in
three to two bars 1-12 plus eerie high B-D# sixth-fifth flute dyads in six bars 1-8; clash.py 0 outside six/seven;
explodes dcv +0.07/+0.05 from 0.23/0.22 to 0.30/0.27, lifts barvariety +2.2/+5.3 from 70.5/72.4 to 72.7/77.7, lifts
offgrid +0.02/+0.02 and flattens 250 Hz -1.0/-0.9 -> -0.7/-0.6 dB).

v17 (1 Dec), four switches on and one written and shipped off (--without-eq17 --without-mirror_prism17
--without-bar_weave17 --without-tempo_arc17 is v16 byte for byte; two_swells, tom_grid and two_hush17 are
SHIPS_OFF; --with-two_hush17 renders the off switch). EQ17 (45/61/71/83/97/114/136/250/292/468/547/641/880/
1026/1200/1404/1922/10180lp EQ + quiet canon +2.4 dB warm/Rhodes & bar/tempo/back re-balance + seam_lane +0.5/+0.6
+ seven tritone bars 1-2 vel 0.56 + v17 about, slashing worst band 133 +0.9/+1.0 without -> 292 +0.8 / 83 -0.8 dB
with 37/38 bands inside +-0.6 dB both seeds, cutting band-alone 44 +3.7 -> +3.0 dB, pulling rec 0.333/0.344 ->
0.333/0.333 with s5 0.44/0.47 -> 0.39/0.39 and s6 0.44/0.45 -> 0.43/0.44, lifting barvariety +2.9/+2.3 to 87.9/91.0
and s11 dcv 0.27 -> 0.28). BAR_WEAVE17 (alternating 3.75-beat cycle contrast across riff, mirror, six, seven and
five: even cycles dark low-octave palm-mute D#5/G#5 or B-F tritone vs odd cycles bright high-octave open F#5/C#5/B5
or B-F + off-grid flute/clean/ss/t1-t2 flashes keeping pulse_lock +0.03 b on pos 3; clash.py 0 outside six/seven;
exploding barvariety +15.0/+13.1 from 72.9/77.9 -> 87.9/91.0, widening level_range +0.6/+0.7 and pulling s11 s5
0.41 -> 0.39). TEMPO_ARC17 (sparse-even / shimmering-odd Rhodes fifth chimes & off-eighth 4.25b ft breath across
three to two to one bars 13-24; clash.py 0; two.py & three.py untouched; lifting barvariety +0.5/+0.6, s0 offgrid
0.26 -> 0.27, pulling s5 0.40/0.40 -> 0.39/0.39 & s6 0.44/0.45 -> 0.43/0.44 and tightening s11 worst 83 -0.9 -> -0.8).
MIRROR_PRISM17 (4-bar inversion colour across the tune upside down: tighter bars 1-4, high flute fifth breath bars
5-8, clean pentatonic chimes bars 9-12; clash.py 0; +0.01/+0.02 dB rms with -0.1/+0.0 bv & +0.1/+0.0 s0 292 Hz).
TWO_HUSH17 (WRITTEN AND SHIPPED OFF: shallower -6.1/-9.3 dB two_chamber dip & -1.6 dB Rhodes raised s11 s5 0.39 ->
0.42 and narrowed 3 s quiet 0.35/0.34 -> 0.34/0.33 vs shipping off).

v18 (1 Dec), three switches on and two written and shipped off (--without-eq18 --without-canon_weave18 --without-six_prism18 is v17 byte for byte; two_swells, tom_grid, two_hush17, seven_crown18 and five_spiral18 are SHIPS_OFF; --with-seven_crown18 and --with-five_spiral18 render the off switches). Both seeds 100.0/100.0 (master 100.0), 11/11 locked (cv 0.51, all 10 cuts >= 0.19), rec 0.333/0.333 (s3 0.35/0.35, s5 0.38/0.42, s6 0.41/0.41, s7 0.39/0.36), barvariety 87.9/91.0 -> 93.7/97.7 (+5.8/+6.7), offgrid 0.27/0.27 -> 0.28/0.28 (pulse 85.2 locked, margin +0.0309/+0.0357), all 38 bands inside +-0.5 dB on s0 (worst 292 +0.5) and +-0.6 dB on s11 (worst 400 +0.6; 37/38 inside +-0.5; s0 band-alone 44 +3.0 -> +2.8 dB), dcv 0.30/0.28 -> 0.31/0.28, rms -13.82/-13.77 -> -13.69/-13.60 (crest 12.03/12.00 -> 11.92/11.85), 3 s quiet 0.32/0.31, clash.py 0 outside six/seven, two.py 118/118 & 139/139, three.py 60/60, seams one voice -26.9/-26.4 & one voice twice -25.1/-24.4 dBFS. EQ18 (surgical EQ18 + clip drive=3.15dB ceiling=-0.7dB + gentle bar/two/tempo/back lift + seam_lane +1.1/+1.1: worst band 292 +0.7 / 83 -0.9 -> 292 +0.5 / 400 +0.6, s0 band-alone 44 +2.9 -> +2.8 dB, rms -13.77/-13.71 -> -13.69/-13.60, bv 91.0/95.5 -> 93.7/97.7, dcv 0.30/0.27 -> 0.31/0.28, level range +0.5/+0.3, s3 0.37/0.36 -> 0.35/0.35, s6 0.42/0.43 -> 0.41/0.41; v18 about). CANON_WEAVE18 (alternating bar/cycle flute/Rhodes/clean/tom colour across bar, two & back; clash.py 0, two.py/three.py untouched: lifts bv 91.5/94.0 -> 93.7/97.7, offgrid 0.27/0.27 -> 0.28/0.28, rms +0.02/+0.03 dB, trims s0 292 +0.6 -> +0.5, s6 0.42/0.43 -> 0.41/0.41). SIX_PRISM18 (alternating semitone B-F#/D# Rhodes/clean/flute/tom shimmer across six bars 1-16: lifts bv 93.4/97.1 -> 93.7/97.7 & trims s11 s6 0.42 -> 0.41 at zero cost). SEVEN_CROWN18 (WRITTEN AND SHIPPED OFF: bars 2/4 tritone call & 4-cycle chimes gave 0/0 bv and +0.01 s0 s3 & s11 s7). FIVE_SPIRAL18 (WRITTEN AND SHIPPED OFF: off-grid five again polyrhythm cost -0.9 s0 bv 93.7 -> 92.8 with zero gain elsewhere).

v19 (1 Dec), four switches on (eq19, six_lift19, mirror_body19, five_drive19) and one written and shipped off (two_shimmer19; --with-two_shimmer19 adds it; --without-eq19 --without-six_lift19 --without-mirror_body19 --without-five_drive19 is v18 byte for byte; two_swells, tom_grid, two_hush17, seven_crown18 and five_spiral18 remain SHIPS_OFF). Both seeds score 100.0/100.0 (11 sections cv 0.51, rec 0.333/0.333, master 100.0): all 38/38 whole-song bands inside +-0.5 dB on both seeds (worst 342 -0.5 / 342 -0.5, band-alone 44 +2.5 dB vs v18 +3.1), rms -13.25/-13.17 dBFS (+0.44/+0.43 dB over v18 -13.69/-13.60), crest 11.52/11.46, 3 s quiet 0.32/0.32, s5 0.36/0.35 (vs v18 0.38/0.42), s6 0.39/0.39, s7 0.44/0.41, s4 0.17/0.15, pulse 85.2 (ac33-ac34 +0.0305/+0.0347), barvariety 94.1/96.9 (v18 93.7/97.7), timbre 6.50/6.61, seams one voice -26.3/-25.8 and one voice twice -23.8/-23.2 (near t7 v13 bar 1 -24.0/-24.4). Trade-offs vs v18: offgrid 0.26/0.26 (v18 0.28/0.28), s11 dcv 0.27 (0.28) and s11 barvariety 96.9 (97.7). two_shimmer19 shipped off because enabling it pushed s0 342 to -0.6 dB for +0.1 s11 bv.

v20 (2 Dec), five switches on (eq20, cycle_weave20, riff_weave20, seven_prism20, back_prism20; --without-eq20 --without-cycle_weave20 --without-riff_weave20 --without-seven_prism20 --without-back_prism20 is v19 byte for byte; two_swells, tom_grid, two_hush17, seven_crown18, five_spiral18 and two_shimmer19 stay SHIPS_OFF). Both seeds score 100.0/100.0 (11 sections cv 0.51, rec 0.333/0.333, master 100.0): all 38/38 whole-song bands inside +-0.5 dB on both seeds (worst 14792 +0.5 / 250 -0.5; band-alone 44 +2.7 dB), offgrid recovered 0.26/0.26 -> 0.29/0.29, s11 dcv recovered 0.27 -> 0.28 (s0 0.29), barvariety lifted 94.1/96.9 -> 95.5/98.3 (above v18 93.7/97.7 on both seeds), s7 pulled 0.44/0.41 -> 0.37/0.34 (wide margin under the 0.45 recurrence ramp edge; s4 0.26/0.25, s5 0.41/0.40, s6 0.40/0.40), 3 s quiet 0.38/0.38 (vs v19 0.32/0.32), level_range 16.3/15.6 (vs 13.2/12.6), pulse 85.2 strengthened (ac33-ac34 +0.0375/+0.0426 vs +0.0305/+0.0347), seams one voice -28.7/-28.1 (closer to zero's t5 v14 bar 140 -35.1/-33.1) and one voice twice -27.4/-26.6 (quiet dissolve into t7 v14 bar 1 -24.7/-24.9). Trade-offs vs v19: rms sits at -13.93/-13.81 dBFS (crest 12.15/12.06, master 100.0; v19 was -13.25/-13.17), timbre 6.43/6.54 (6.50/6.61), and s11 barvariety 98.3 is 0.2 shy of the 98.5 stretch goal.

v21 (2 Dec), four switches on (--without-eq21 --without-rms_sculpt21 --without-seven_weave21 --without-back_spark21 is v20 byte for byte and --form matches v20; six_prism21 is written and SHIPPED OFF --with-six_prism21; two_swells, tom_grid, two_hush17, seven_crown18, five_spiral18 and two_shimmer19 remain SHIPS_OFF), 100.0 / 100.0 (master 100 / 100), 11 / 11 sections cv 0.51, rec 0.333 / 0.333, pulse 85.2 (margin +0.034 / +0.040), 3 s quiet 0.38 / 0.37, clash.py 0 outside six/seven, two.py 118/118 and 139/139, three.py 60/60: eq21 surgical EQ21 off EQ20 plus tempo -5.4/-0.8 Regime-B guard and closer seam lift (s2v/clean2 end -0.50; all auto.lev <= 0) rescuing s0 99.869 -> 100.000 (master 98.6 -> 100.0), lifting rms -13.93/-13.81 -> -13.73/-13.68 (crest 12.15/12.06 -> 12.00/11.96), flattening worst band 14792 +0.5 / 250 -0.5 -> 156 -0.4 (38/38 <= +-0.4 on s0) / 61 -0.5 (36/38 <= +-0.4 on s11, only 61/83 at -0.5), and warming one voice, twice -27.4/-26.6 -> -25.4/-24.8 (one voice -27.5/-27.2); rms_sculpt21 widens loud-wall cycle contrast (guitar 0.73/0.47 pm 0.86/0.02, bass 0.73/0.54, snare 0.85, kick 0.84/0.82) plus six bars 1-8 and back trims, lifting bv +1.7/+1.0, rms +0.04/+0.03 and s0 quiet 0.37 -> 0.38 while keeping clip drive 3.15 dB unchanged; seven_weave21 adds odd-cycle 4-cycle off-grid pos 1/3 tritone Rhodes/clean/ss/ft in seven and pentatonic flute/clean2/toms/ss in riff/mirror/five, lifting bv +1.1/+1.0 (total bv 95.5/98.3 -> 98.6/99.8); back_spark21 adds odd-bar F#+C# Rhodes at +2.25 and even-bar t2 at +0.75 in the way back, cutting s7 0.34/0.31 -> 0.30/0.27 (overall s4/s5/s6/s7 0.25/0.39/0.36/0.30 s0 and 0.24/0.38/0.36/0.27 s11 vs v20 0.26/0.41/0.40/0.37 and 0.25/0.40/0.40/0.34). Trade-offs vs v20: offgrid 0.29/0.29 -> 0.27/0.27, s0 dcv 0.29 -> 0.28, lr 16.3/15.6 -> 14.3/13.8, timbre 6.43/6.54 -> 6.37/6.47.

v22 (2 Dec), three switches on, one shipped off (eq22, triad_snap22, six_weave22 ON; canon_air22 in SHIPS_OFF alongside two_swells, tom_grid, two_hush17, seven_crown18, five_spiral18, two_shimmer19 and six_prism21; --without-eq22 --without-triad_snap22 --without-six_weave22 is v21 byte for byte and --form matches v21), 100.0/100.0 (master 100/100), 11/11 sections cv 0.51, rec 0.333/0.333, pulse 85.2 (margin +0.0350/+0.0400), 3 s quiet 0.38/0.38, clash.py 0 outside six/seven, two.py 118/118 and 139/139, three.py 60/60: eq22 applies surgical EQ22 off EQ21 plus six (s6u 3.6/2.4/3.2), back (+0.4/+0.5) and five loud-half (+0.5) lifts with opener s1v -0.80 (clip drive 3.15 dB unchanged), lifting bv 98.5/99.9 -> 100.0/100.0 (variety 0.942/0.950 -> 0.952/0.963), recovering offgrid 0.27/0.27 -> 0.28/0.28 and s0 dcv 0.28 -> 0.29, widening lr 14.3/13.9 -> 15.4/15.0 (both >= 15.0), fixing s11 61/83 -0.5/-0.5 -> -0.4/-0.3 (35/38 <= +-0.4 s0, 36/38 <= +-0.4 s11, all 38/38 <= +-0.5 both seeds), pulling opener one voice -27.5/-27.2 -> -29.2/-28.9 (-1.7 dB closer to t5 v17 bar 140) and aligning closer one voice, twice -25.4/-24.8 -> -26.5/-26.0 (0.8/0.5 dB beside t7 v17 bar 1 -25.7/-26.5); triad_snap22 widens odd/even kick/snare contrast (0.84/0.78, 0.85/0.79), adds odd-cycle pos-3 t1/t2 + ss and softens even-cycle pos-4 guitar (*0.40), lifting bv variety +0.002/+0.001, timbre +0.01/+0.01 (6.38/6.48), cutting s5 0.41/0.40 -> 0.40/0.39 and s0 s6 0.37 -> 0.36, and lifting s0 rms -13.85 -> -13.83 and s11 lr 14.9 -> 15.0; six_weave22 adds asymmetric 4-cycle semitone B Rhodes/flute/clean accents in six (clash.py 0 outside six/seven), lifting s0 bv variety 0.950 -> 0.952, s11 lr 14.9 -> 15.0 and cutting s11 s7 0.27 -> 0.26; canon_air22 (bar -9.0 + guitar 0.71/0.46) cost s0 rms -0.01, s11 lr -0.1 and s11 bv variety -0.001 and ships off (--with-canon_air22). Trade-offs vs v21: rms -13.73/-13.68 -> -13.83/-13.79 (crest 12.00/11.96 -> 12.11/12.08), s4 0.25/0.24 -> 0.29/0.28, s5 0.39/0.38 -> 0.40/0.39, worst band 156 -0.4 / 61 -0.5 -> 292 +0.5 / 133 +0.5 (all 38/38 <= +-0.5 both seeds).

v23 (2 Dec), two switches on, two written and shipped off (eq23 and mirror_halo23 ON; triad_pocket23 and six_shade23 in SHIPS_OFF alongside two_swells, tom_grid, two_hush17, seven_crown18, five_spiral18, two_shimmer19, six_prism21 and canon_air22; --without-eq23 --without-mirror_halo23 is v22 byte for byte and --form matches v22; --with-triad_pocket23 and --with-six_shade23 render the off switches), 100.0/100.0 (master 100/100), 11/11 sections cv 0.51, nov2 10 counted both seeds, rec 0.333/0.333, pulse 85.2, 3 s quiet 0.38/0.38, clash.py 0 outside six/seven, two.py 118/118 and 139/139, three.py 60/60: eq23 shifts GTR_EQ23 -0.50 dB compensated by +0.38 dB flat broadband left/right gain (-1.62 dB) with surgical 45/61/71/83/97/114/136/138/156/250/292/342/400/468/6200/10800/12600/lp8780 trims plus gentle +0.2 dB two lift (-7.8/-11.1/-1.8 keeping five +0.5, six/back/bar/tempo Regime B and clip 3.15 dB unchanged) and seam trims (s1v -1.10, s2v/c2e -0.65), flattening ALL 38/38 whole-song bands inside <= +-0.4 dB on BOTH seeds for the first time on t6 (worst 156 -0.4 / 342 -0.4 vs v22 292 +0.5 / 133 +0.5; band-alone 44 Hz held at +2.5 dB), recovering rms -13.83/-13.79 -> -13.80/-13.77 dBFS (crest 12.11/12.08 -> 12.09/12.07), cutting s0 s4 0.29 -> 0.28, s0 s7 0.30 -> 0.29 and s11 s6 0.37 -> 0.36, lifting s0 bv variety 0.952 -> 0.953 (100.0/100.0 both seeds), and aligning closer one voice, twice -26.5/-26.0 -> -26.3/-25.8 (0.6/0.7 dB beside t7 v17 bar 1 -25.7/-26.5; opener -29.1/-28.8); mirror_halo23 adds odd-cycle off-grid pos-1/3 lead2 pentatonic fifths in mirror bars 1-8 and pos-1 in five again bars 17-24 (clash.py 0), cutting s11 s5 0.40 -> 0.39 while holding 38/38 <= +-0.4 both seeds (trades s0 timbre 6.36 -> 6.35, s11 bv variety 0.963 -> 0.962, s11 crest 12.06 -> 12.07); triad_pocket23 (odd-cycle +0.03 b pos-1 t1/t2+ss+oh accents + cyc mod 4 == 0 downbeat kick 0.64 / tom 0.50 softening) pushed 14792 back to +0.5/+0.5, dropped s11 offgrid 0.28 -> 0.27, cost timbre -0.01/-0.02 and raised s5 0.40/0.39 -> 0.41/0.41 and s11 s6 0.36 -> 0.37, so it ships off; six_shade23 (Rhodes semitone B+C# shimmer in six bars 9-16) lifted bv variety +0.002/+0.001, s11 lr +0.1 and cut s11 s7 -0.01 but cost s0 rms -0.01 and raised s0 s4 0.28 -> 0.29 and s11 s5 0.39 -> 0.40, so it ships off. Trade-offs vs v22: s0 offgrid 0.28 -> 0.27, s0 dcv 0.29 -> 0.28, lr 15.4/15.0 -> 15.3/14.8, timbre 6.38/6.48 -> 6.35/6.45, and rms recovery (+0.03/+0.02) fell short of the >= -13.68/-13.64 target.

v24 (3 Dec), four switches (eq24, offgrid_rim24, mirror_bell24, six_prism24 — all four ON; all four off == v23 byte for byte and --form matches v23): eq24 applies gate-safe surgical EQ24 off EQ23 (WARM_FX 292 -20.5 / 400 -0.5 / 460 -13.3, RHODES 292 -19.9 / 320 +3.9 / 400 -0.5 / 460 -7.1, BASS 61 24.15 / 83 16.35 / 136 8.00, GTR 114 -3.65 / 138 8.85 / 156 1.75 / 250 14.30 / 292 -10.85 / 342 13.60 / 400 -12.05 / 468 11.45 / 547 -11.75 / 880 -16.15 / 1026 21.40, drums lp 8720), trims left/right -1.90 dB (vs -1.62) for BS.1770 gate headroom, sets opener s1v -1.55 (closer -0.65 untouched) and gentle bar breath sb -8.8; offgrid_rim24 softens tempo bars 13-24 1.50b ss (0.84 -> 0.46, kick 0.82 untouched) with dry 3.75b +0.00/+2.25b ss foreshadow, softens five again right st_near pos 3 (0.68x) and even-cycle bass pos 4 (0.45) on 3.00b, equalizes loud 3.75b kick pos 0 / snare pos 3 to 0.87, softens 1.50b pos 2 kick to 0.56 and adds even-cycle pos 3 dry ss + tom without open hi-hat glare; mirror_bell24 deepens riff metal dark contrast (-8.5 vs -6.0 dB) and adds odd-cycle high-octave staccato clean inverted-pentatonic fifth bells (ROOT+48, len 0.30) in mirror bars 1-16 (clash.py 0); six_prism24 adds odd-cycle high clean B+F# and Rhodes B sixth-fifth bells in six bars 1-8 only (clash.py 0 outside six/seven). Both seeds 100.0/100.0 (master 100/100), 11/11 cv 0.51, nov2 10/10, rec 0.333/0.333, og 0.280/0.280 (+0.010 s0) at pulse 85.2, bv 100.0/100.0 (v 0.968/0.968 vs v23 0.953/0.962), dcv 0.280/0.280, lr 15.5/15.0 (+0.2/+0.2), tb 6.36/6.45 (+0.01/0), rms -13.81/-13.75 (-0.01/+0.02), crest 12.12/12.08, 3 s quiet 0.38/0.38, ALL 38/38 bands <= +-0.4 both seeds (worst 44:+0.4 / 877:+0.4, 14792:+0.4/+0.3), seams one voice -29.8/-29.4, one voice twice -26.5/-25.9.
"""
import argparse
import json
from pathlib import Path

BPM, A4, BEATS = 126, 442.49, 5                # a bar is five beats
OUT = Path(__file__).resolve().parents[3] / 'songs/chirpers12-t6.yaml'
ROOT = 39                                      # D sharp 2
PENT = (0, 3, 5, 7, 10)                        # D# F# G# A# C#: five fifths (F# C# G# D# A#) folded
HOOK = ((0, 3, 2, 1, 2, 3), (0, 4, 3, 2, 1, 2), (0, 3, 2, 1, 2, 3), (4, 5, 4, 3, 1, 0))   # the album's hook by degree of the five (5 is the root's octave)
BEAT = (1, 1, 0.5, 0.5, 1, 1)                  # its six notes in a bar of five (in Three to Two: 1 2 1/2 1/2 1 2, a bar of seven)
SIXTH, SEVENTH = 8, 2                          # B (the sixth fifth, under F sharp) and F (the seventh, over A sharp), in semitones over D sharp
CYCLE = 12                                     # bars in which three turns of the tune at one speed and two at the other come together again
HALF, STOP, ALONE = 8, 2, 4                    # six: bars before the riff comes under the round; seven: bars of the tritone alone; five again: bars of the round alone
FORM = [                                       # (name, bars, kind)
    ('one voice',            8, 'one'),
    ('a round at the bar',  16, 'bar'),
    ('the tune as a riff',  16, 'riff'),
    ('a round at two beats', 24, 'two'),
    ('three to two',        24, 'tempo'),
    ('six',                 16, 'six'),
    ('seven',               24, 'seven'),
    ('five again',          24, 'five'),
    ('one voice, twice',     8, 'end'),
]
V3 = ('near', 'deep', 'back', 'bus')                   # this round's switches: all four off is v2 byte for byte
SWITCHES = {                                   # v2 on: every change behind a switch, all on by default (--without-NAME turns one off; all off is v1 byte for byte)
    'low':    "v2: the bass holds the low D sharp (38.9 Hz) under the riff, with the tune's note on beats one and four only; under the round at two beats it is low in every bar",
    'mirror': "v2: THE TUNE UPSIDE DOWN: sixteen bars after three to two (the riff is the hook's mirror, the kit's bar read backwards; from the ninth bar the hook is sung over its own reflection), and in the last eight bars of five again the second lead sings the mirror",
    'apart':  "v2: the two leads an octave apart (the second below) where the round is at two beats and in five again",
    'near':   "v3: FIVE AGAIN IS THE ROUND AT THREE SIXTEENTHS: the distance has been a bar, then two beats; now the second lead comes in three sixteenths after the first, the right guitar plays the riff three sixteenths after the left, and the ride goes with it onto the sixteenths between; for the last eight bars the distance closes to none",
    'deep':   "v3: THREE TO TWO, TO ONE: the second time round (the section's last twelve bars) the bass sings the tune at a third speed, every note three times as long: in those twelve bars the clean guitar has it three times, the flute twice, the bass once; and every voice's notes are marked: the ride on the clean guitar's, a stick on the flute's, a kick on the bass's (in place of v1's held D sharp and its hat on the beat)",
    'back':   "v3: THE WAY BACK, eight bars between seven and five again: after the tritone the bass alone says the tune, twice, on the five, over kick and floor tom: no guitars, no cymbals",
    'bus':    "v3: the kit goes to its bus (out: drums on kick, snare, cymbals and toms): the room, the glue and the 7 dB cut at 340 Hz that the song file has had since v1 and that nothing was ever sent to",
    'third':  "v4: THE ROUND AT THE BAR HAS THREE VOICES: from its seventh bar the bass sings the tune two bars behind the first guitar and one behind the second (it held one note a bar there): three voices, each a bar after the last, two bars before the kit comes in; the bass 8 dB down through that section (a lane on its track), so that it is a third voice and not a bass over two faint guitars",
    'tune':   "v4: the two leads and the two clean guitars sound their written pitch (synth.layers.0.tune_sounding=true on lead-tape and m8-clean: chirper-zero's finding, chirp-eco's fix). READ IN v5/v6 with chirper-zero's placeread.py on Round's own parts alone (two seeds each): lead (540 notes) +6.8 / +6.9 without, -0.7 / -0.6 with; wet lead2 +5.1 / +5.2 without, -0.6 / -0.5 with; dry lead2 (v6) -0.6 / -0.4; clean (360 notes) +4.5 / +4.4 without, +0.3 / +0.3 with",
    'top':    "v4: a low-pass at 12 kHz on the kit's bus (the band's sections read alone stood over at 14.8 kHz: the cymbals; chirper-zero's remedy)",
    'colour': "v5: THE SECOND QUIET VOICE IS A SECOND COLOUR AND AN OCTAVE LOWER: clean2 is rhodes at -15 dB, base D sharp 3 (benched alone: -41.6 dBFS against clean's -41.7, +0.1 cents by placeread, 5.6 dB less at 600 to 1500 Hz where the quiet sections piled up at 877): in a round at the bar three voices are now three instruments in three consecutive octaves (clean guitar D sharp 4, Rhodes D sharp 3, bass D sharp 2); in five again the quiet round mirrors the two leads' octaves; at the end the Rhodes joins the clean guitar an octave under at no distance",
    'triple': "v5: A THREE-VOICE ROUND WHERE THE BAND IS: in a round at two beats (24 bars), after one opening low root on beats 1 to 4, the bass leaves the roots and sings the hook two beats behind the second lead (four behind the first) in the low octave (D sharp 1 to D sharp 2, keeping the 44 to 71 Hz floor full); and the rhythm guitars punch their chords on beat 1 (beat 1 only, length 0.9 beats instead of holding 4.7 across the bar) so the three-voice canon breathes across beats 2 to 5 and the section steps cleanly apart from the riff",
    'shape':  "v5: THE WAY BACK SHAPED: after seven's tritone wall, the kick rests for the first four bars of the way back (bass and floor tom only) and joins for the last four",
    'dry':    "v5: THE SECOND LEAD A SECOND COLOUR: lead2 dry and closer (no quarter-note tape echo smearing the three-sixteenth round in five again, hall mix 0.06 for 0.22, 250 Hz +3 dB and 800 Hz -3 dB, gain -6 dB to match lead's level within 0.1 dB)",
    'djent':  "v6: SEVEN BECOMES A 3+3+4 / 3+3+4 DJENT TRITONE RIFF: in seven (24 bars of 20 sixteenths), each bar splits into two 10-sixteenth (3+3+4) halves: B-F tritone accents on sixteenths 0, 3, 6 (beats 0, 0.75, 1.5) and D#-A# open fifth accents on 10, 13, 16 (beats 2.5, 3.25, 4.0) across guitars, bass and kick, with a 3-sixteenth hi-hat pulse across the bar",
    'arrive': "v6: SIX'S ARRIVAL UNMISTAKABLE: in six's first eight bars (before the riff enters at bar 9), the kit drops from the generic rock beat to a stark 3-sixteenth canon groove (ride on every 3 sixteenths, kick on 0, 2.25, 3.75, side-stick on 1.5, 3.0) so the sixth fifth's semitone grind stands clear before the riff slams in",
    'clear':  "v6: THIRD VOICE CLEARER IN A ROUND AT TWO BEATS + 3-SIXTEENTH RIDE: clean2 (Rhodes, D#3 to D#4) doubles the bass's third voice two beats behind lead2 so the three-voice canon cuts through melodically, while the ride floats on the 3-sixteenth pulse (kick 0, 2.25, 3.75; snare anchored on beat 3)",
    'pulse':  "v6: UNIFIED 3-SIXTEENTH CROSS-PULSE ACROSS THE HEAVY RIFFS: in the tune as a riff, six's second half, and five again, kick plays the 3-sixteenth 5/4 syncopation (0, 0.75, 1.5, 3.0, 3.75) and hat/ride carries the 3-sixteenth pulse (0, 0.75, 1.5, 2.25, 3.0, 3.75, 4.5, except where near shifts the ride); in the tune upside down, the 3-sixteenth ride pulse runs backwards from the bar end (4.25, 3.5, 2.75, 2.0, 1.25, 0.5) with mirrored kick (0, 1.25, 2.75, 4.25)",
    'warm':   "v6: TAME THE QUIET SECTIONS' 877 / 1200 Hz SPIKE (+17.4 / +14.8 dB in quiet alone) WITH BENCHED MAKEUP GAIN: track EQ on clean and flute (peak cutoff=950 q=0.75 gain=-7dB, lowshelf cutoff=350 gain=+2.5dB) plus +4 dB makeup on clean (to +2 dB, matching v5 clean -40.1 dBFS to 0.0 dB so clean/Rhodes balance and seams hold) and +3 dB on flute (to -12 dB)",
    'triad':  "v7: TRUE 4:3 SPEED CANON IN THE HEAVY BAND (3-SIXTEENTH / 0.75-BEAT STEPS = 4 RIFF CYCLES OF 5 STEPS IN EVERY 3 BARS OF 5/4 = 15 BEATS, MATCHING ROUND'S OWN NEAR=0.75): because five cannot disagree at any speed, guitars, bass, kick, snare and cymbals lock into the 0.75-beat speed canon while lead and lead2 sing HOOK at 1:1 in 5/4 over the top (clash.py: 0.0 semitones/tritones outside six/seven)",
    'basshp': "v7: SPECTRUM 100.0 WITH MARGIN AND BAND-ALONE 38/44 Hz TAMED: bass track EQ (hp 44 Hz, peak 140 Hz +2 dB), clean/flute warm EQ deepened at 880 Hz (-12 dB, lowshelf 350 +2.5 dB, clean +2.5 dB makeup), and lead -2 dB at 880 Hz, pulling whole-song 877 Hz (+6.2) cleanly inside +5.5 dB while holding seams",
    'cut788': "v7: CLEAR 788 (0.16* / 0.19*, the tune as a riff into a round at two beats) OFF THE 0.15 LINE: rhythm guitars rest for the first 4 bars of a round at two beats so the three-voice canon enters clear over drums before guitars slam in on bar 5",
    'voice3': "v7: LIFT RHODES THIRD VOICE IN A ROUND AT TWO BEATS: post-track auto.lev lane on clean2 (+6 dB during a round at two beats only, 0 dB in all quiet sections so clean/Rhodes balance holds)",
    'room':   "v7: REPLACE lead-tape's DEFAULT hall 2.8s WITH room 1.8s (fx.6.kind=room fx.6.decay=1.8s) on lead and lead2, and update the stale v2 about string",
    'ground':     "v8: LIFT density_cv SAFELY ABOVE 0.25 ON BOTH SEEDS (v7 0.22 / 0.21) WHILE KEEPING offgrid >= 0.16: in three to two (bars 1-12 of three to two to one), a soft held D#2 bass pedal grounds the quiet 3:2 duet before the bass wakes into its 3.0 slow voice at bar 13 (smoothing quiet log-flux from 6.47 toward ~4.2); in seven, guitars add a tight 0.375-beat pickup gallop on pos=4 only into each 5-step cycle (clash.py 0 outside six/seven)",
    'stereo5':    "v8: RESTORE FIVE AGAIN'S STEREO 3-SIXTEENTH (0.75-BEAT) GUITAR CANON INSIDE triad: right guitar chases left guitar by one 0.75-beat step (q + 0.75) across bars 5-16 of five again (matching lead2's 0.75-beat canon offset before the mirror closes to zero distance; clash.py 0)",
    'bal_clean':  "v8: BENCHED 0.08 dB clean/Rhodes BALANCE ON BOTH SEEDS: clean makeup gain under WARM_FX7 lifted from +2.5 to +3.1 dB (clean-rhodes-bench.txt: clean -40.67/-40.64 vs rhodes -40.75/-40.62 dBFS across seeds 0 and 11), nudging one voice -25.2 -> -25.0 dBFS under the master",
    'sub_warm':   "v8: WIDEN ALL 38 WHOLE-SONG BAND MARGINS: bass EQ hp relaxed 44 -> 38 Hz (whole-song 38 Hz -5.2 -> -3.8 dB with ground) and lead EQ adds 1200 Hz -2 dB peak (1200 Hz +5.4 -> +4.6 dB; worst band 877 Hz +5.1/+5.2 -> +4.9/+5.0), plus v8 about string",
    'leg_back':   "v8: LEGATO BASS SINGING IN THE WAY BACK: bass holds notes smoothly legato (1.35x dur, capped at section end) across the way back while floor toms keep their pulse, deepening the contrast between the way back and five again",
    'pedal_soft':   "v9: RESTORE three to two to one QUIET CONTRAST UNDER ground (-11.2 without -> -13.2 dBFS, barvariety +3.0/+2.9, 1667 0.14 -> 0.13, holding dcv 0.27/0.26; 3 s quiet share 0.16): steps bass down -6.5 dB on soft() during three to two bars 1-12 and -2 dB on bars 13-24",
    'sub4':         "v9: PULL ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE +/-3.8 dB ON BOTH SEEDS (-3.2 to +3.8 / -3.2 to +3.7 dB; band-alone 44 Hz +5.7, all other 36 bands inside -2.8..+3.6 dB): WARM_FX9 on clean/flute (465 -4.5, 880 -13, 1200 -4, lowshelf 300 +2.5 + benched clean +5.7 dB matching Rhodes within 0.11 dB both seeds), bass hp 28 / 38 +1.5 / 44 -2.5 / 145 +4.5, kick 38 +2.5, gtr 145 +2.2, lead 880/1200 -3.5, lead2 880/1200 -2.5; v9 about",
    'back_shape':   "v9: DYNAMIC CONTRAST IN THE WAY BACK (-9.6 without -> -11.6 dBFS; bars 1-4 -12.4, bars 5-8 -10.9): steps bass down -3.5 dB on soft() across bars 1-4 (bass+toms reclaiming the five) and -2.5 dB on bars 5-8 as kick joins, so the way back no longer towers 2 dB above the full heavy band",
    'mirror_canon': "v9: UPRIGHT-VS-MIRROR TWO-LEAD CANON IN THE TUNE UPSIDE DOWN (clash.py 0): on bars 9-16 (b >= OVER), lead2 enters a bar late singing MIRROR (lower octave) in canon against lead's upright HOOK, foreshadowing five again's mirror climax",
    'canon_end':    "v9: ALL VOICES UNITE IN FIVE AGAIN'S FINAL 8-BAR MIRROR CLIMAX (clash.py 0): high clean (HOOK) and flute (MIRROR) shimmer softly over the full band across the final 8 bars before one voice, twice",
    'sub3':          "v10: PULL ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE -2.8 TO +2.5 / -2.9 TO +2.5 dB ON BOTH SEEDS (36/38 INSIDE +/-2.5 dB! ZERO POSITIVE BANDS > +2.5 dB!) AND TAME band-alone 44 Hz (+5.7 -> +4.8, 38 Hz +4.9 -> +3.8): WARM_FX10 on clean/flute (450 -8.5, 880 -14.5, 1200 -5, lowshelf 280 +2.5 + benched clean +7.8 dB matching RHODES_EQ10 450 -3 at -13.6 dB within 0.1 dB), bass hp 26 / 38 +2.6 / 44 -7.2 / 61 +2.4 / 148 +5.4, kick 38 +0.8 / 61 +1.6, gtr 156 +4.2, lead/lead2 468/880/1200, drums 9000 +2.2 / lp 11800; v10 about",
    'deep_quiet':    "v10: RAISE 3 s QUIET-WINDOW SHARE 0.15 -> 0.22, PULL 38 Hz -3.8/-3.7 -> -2.3 dB VIA D#1 SUB-FLOOR PEDAL IN three to two, AND PULL rec 0.543/0.535 -> 0.519/0.514: ground pedal drops to D#1 (38.9 Hz) at -9 dB (-5.5 dB bars 13-24), a round at the bar bass -10.5 dB, back_shape -4.5/-3.5 dB, with softer kit velocity in both quiet sections (1264* 0.39/0.34 -> 0.48/0.46; seams untouched)",
    'breath_seven':  "v10: LIFT seed-0 2407* (six -> seven, 0.19 -> 0.20*, all 10 counted cuts >= 0.20 both seeds) AND barvariety (+0.7/+0.6): 2-beat break on six bar 16 beats 3-5 leaving the bare tom fill launching into eerie vel 0.64 tritone bars 1-2 of seven before the heavy djent riff slams in",
    'canon_turn':    "v10: LIFT barvariety (+2.1/+1.1, 54.5/57.7 -> 56.6/58.8) AND DEEPEN 4:3 SPEED CANON PHRASING: odd-cycle open-hat syncopations (pos == 2), 4-cycle china accents (x, vel 0.56), and bar-8 mid-section tom turnarounds across the heavy sections",
    'mirror_rhodes': "v10: RICHER COUNTERPOINT IN THE TUNE UPSIDE DOWN (clash.py 0): clean2 (Rhodes, D#3) softly shadows lead2's MIRROR across bars 13-16 (b >= 12) beneath lead's upright HOOK",
    'sub2':        "v11: NEW ALL-TIME ALBUM FLATNESS RECORD — ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE -1.8 TO +2.0 dB (s0; 37/38 INSIDE +/-1.8 dB!) AND -1.9 TO +1.9 dB (s11; ALL 38 INSIDE +/-1.9 dB!) (vs 61 -3.1/-3.2 without; rec 0.523/0.519 -> 0.498/0.497; 1667 erased <0.10): WARM_FX11 (450/880/1200/3000/ls280 + benched clean 11.2 / flute -6.5), RHODES_EQ11 (-12.5 dB), bass 26/38/44/61/114/156, kick 38/61, gtr 114/162/1026/1404, lead/lead2 213/468/880/1200/3000; v11 about",
    'riff_var':    "v11: EXPLODE barvariety +6.4 / +4.4 (56.0/59.0 without -> 62.4/63.4; clash.py 0) AND TIGHTEN WORST BAND (468 +2.1/+2.0 -> +2.0/61 -1.9): every 4th cycle (cyc mod 4 == 2) guitar fifths lift an octave with open ring (pm=0.05), odd cycles alternate bass pos=0 up an octave, and cyc mod 4 == 3 adds crisp pos=3 snare ghosts across the 4:3 riffs",
    'two_swells':  "v11, WRITTEN AND SHIPPED OFF (--with-two_swells: 100.0 / 100.0, worsened rec +0.019/+0.017 from 0.498/0.497 -> 0.517/0.514 and seed-11 worst 1.9 -> 2.0): 4-bar polyrhythmic 3-sixteenth guitar answers in a round at two beats (b >= 4; made sec 2 closer to the heavy riffs)",
    'mirror_lift': "v11: FOUR-OCTAVE UPRIGHT-VS-MIRROR CANON CLIMAX IN the tune upside down (clash.py 0; holds 100.0/100.0, 2.0/1.9 dB, rec 0.498/0.497, barvariety 62.4/63.4): high flute doubles upright HOOK an octave above lead across bars 13-16 (answering mirror_rhodes's low MIRROR) + odd-cycle pos=4 open-hat accents",
    'tom_grid':    "v11, WRITTEN AND SHIPPED OFF (--with-tom_grid: 100.0 / 100.0, lowered barvariety 62.4/63.4 -> 61.8/63.1, lowered seed-0 offgrid 0.17 -> 0.16, nudged rec 0.500/0.498): moved mid-section tom fills to 3.0/3.75/4.5 (putting beat 3.0 on the integer beat instead of offbeat 3.5) and added bar-16 fills in two & five",
    'sub1':       "v12: flatten all 38 whole-song bands to -1.4..+1.5 dB on BOTH seeds (worst 1200 +1.5/+1.5 vs 468 +2.0/1200 +1.9 without), pull rec -0.018/-0.014 (0.500/0.501 -> 0.482/0.487) and lift 788*/1736*: WARM_FX12 + benched clean 12.7 / flute -5.6, RHODES_EQ12 -11.6 dB, bass 24/37/45/61/114/148, kick 37/45/61, gtr 114/152/1026/1404, lead/lead2 213/468/880/1026/1200/3000, drums 9200/lp11600; v12 about",
    'six_sync':   "v12: 3-sixteenth oh, odd-cycle side-stick ghosts and 0.375-beat offgrid kick doubles in six bars 1-8 and seven (clash.py 0), lifting s0 dcv 0.26 -> 0.27, tightening s11 worst band -1.6 -> +1.5, lifting barvariety +0.1/+0.5 and erasing s11 uncounted peak 2228",
    'deep_drop':  "v12: bar-13 crash and brighter 3:2:1 kit entrance in three to two to one (clash.py 0), lifting 1500* 0.18/0.21 -> 0.19/0.22, pulling rec -0.002/-0.001 and lifting barvariety +0.3/+0.3 on both seeds",
    'seven_arc':  "v12: 4-cycle octave-up open-ring right guitar and cyc mod 4 == 3 snare/tom accents in seven, six oh accents and alternating high right-guitar fifths in five again's final 8-bar climax (clash.py 0), lifting barvariety +1.6/+0.5 on both seeds",
    'back_drive': "v12: softer bars 1-4 floor-tom contrast and bar-8 tom turnaround out of the way back into five again (clash.py 0), lifting barvariety +0.1/+0.6 and 3001* 0.29/0.30 -> 0.30/0.31 on both seeds",
    'eq13':        "v13: sharp-Q EQ (WARM_FX13 + benched clean 14.8 / flute -3.8, RHODES_EQ13 -10.9, sharp 45 Hz notch on bass/kick/gtr, gtr 1200/1404 and lead/drums trims) flattening all 38 bands to -1.3..+1.1 / -1.1..+1.1 dB, pulling band-alone 44 Hz +5.5 -> +5.1, cutting rec -0.015/-0.014 and widening level_range +0.7/+0.8 dB; v13 about",
    'deep_shelf':  "v13: warmer -8.0 dB D#1 pedal with gentler bars 1-12 clean/flute (vel 0.48 -> 0.88) in three to two, -12.0 dB bass in a round at the bar, and -7.5/-5.5 dB in the way back, lifting 1500* 0.18/0.21 -> 0.23/0.24, 1264* +0.03/+0.05, dcv +0.01/+0.01 and quiet 0.22 -> 0.25",
    'two_color':   "v13: a round at two beats opens bars 1-4 bare without lead2 plus odd-bar staccato flute pentatonic chimes (clash.py 0), pulling rec -0.001/-0.001 and lifting s11 barvariety +0.7 and s11 788*",
    'triad_sync':  "v13: disjoint asymmetric 3.75-beat offgrid drums (mirror and six bars 1-8 kick 0,1,3 / snare 2,4 — exact reverse of riff — two kick 0,2,3 / ss-s 1,4, plus 3-sixteenth offgrid toms in the way back), lifting offgrid 0.15/0.14 -> 0.17/0.17 on both seeds",
    'riff_phrase': "v13: 4-cycle stereo-octave guitar rotation (low/low, low/HIGH+bells, HIGH/HIGH+t1, HIGH/low+highbass+ft) across riff, mirror, six, seven and five with zero dropped guitar notes (clash.py 0), lifting barvariety +2.2/+2.5, flattening worst band -0.1/-0.2 dB and widening level_range +0.2/+0.2 dB",
    'eq14':          "v14: sharp 45 Hz notch on bass/kick/gtr + 37/61/71/83/114/136/641/880/1026/1200/1404 trims flattening all 38 whole-song bands to -0.8..+1.0 dB s0 / -0.8..+0.9 dB s11 (vs 44 +1.8/+1.8 without; band-alone 44 +7.0 -> +5.1) and widening level_range +0.7/+0.7 dB; v14 about",
    'harm_turn':     "v14: 4-cycle moving pentatonic pedal roots (D#/F#/G#/C#) across riff/mirror/six/five guitars & bass plus 4-shade harmonic arc across seven (clash.py 0), exploding barvariety +8.8/+8.1 to 67.7/73.8 and flattening worst band -0.3/-0.6 dB",
    'offgrid14':     "v14: unified 0.75/2.25/3.75-beat off-grid kit across bar, two, six bars 1-8, heavy 4:3 riffs, five and back plus sculpted five chase, locking s11 pulse at 85.2 (vs 82.7 without), lifting s11 offgrid 0.17 -> 0.18 and tightening worst band 1.1 -> 1.0/0.9",
    'canon_breathe': "v14: 4-cycle velocity/palm-mute waves in heavy riffs plus quieter, sparser a round at the bar, three to two bars 1-12 and the way back bars 1-4, lifting barvariety +3.1/+2.0, 1500* 0.22/0.24 -> 0.25/0.25 and pushing 2212 off 0.15",
    'two_arc':       "v14: 6-bar bare canon opening and softer beat-1 guitars with 4-bar alternating clean/Rhodes/tom 3-sixteenth answers in two plus high flute chimes in five bars 5-16 (clash.py 0), pulling rec -0.006/-0.005 on both seeds",
    'eq15':          "v15: deeper 45 Hz band-only notch + TOMS_EQ15 97/182 + drums 6200/10800/lp10850 flattening all 38 whole-song bands to -0.6..+0.8 dB both seeds (vs 12643 -1.9 without; band-alone 44 Hz +4.8 -> +4.2 dB), lifting dcv +0.01/+0.01 and s11 barvariety +2.8; v15 about",
    'riff_dark':     "v15: stark dry palm-muted metal colour in the tune as a riff only (-6.0 dB metal, dry closed hat, no bells/china/oh/4-bar crashes, 4-cycle wave; clash.py 0), slashing rec -0.126/-0.103 to 0.371/0.377, lifting offgrid +0.03/+0.02 and tightening worst band +1.3 -> +0.8 dB",
    'two_chamber':   "v15: intimate -5.2 dB chamber-canon breath in a round at two beats (bar-11 guitars, -8.5 dB soft ride, no crashes, +0.4 dB Rhodes) + deeper sparser bar/tempo/back quiet floor (clash.py 0), slashing rec -0.061/-0.063 (sec 5 0.662 -> 0.467) and lifting dcv 0.24 -> 0.27 both seeds",
    'seven_rift':    "v15: 4-shade B-F-anchored tritone djent cycle + triad-grid B-F flute/clean/Rhodes pulses across seven bars 3-24 (clash.py 0 outside six/seven), pulling sec 6 below 0.45 both seeds (0.450/0.461 -> 0.430/0.438) and lifting s11 dcv 0.26 -> 0.27",
    'triad_snap':    "v15: kick 0,2,3 / snare 3 / metal 0,1,2,3 & pos 0 toms across heavy 4:3 riffs plus triad-grid chamber answers in two (clash.py 0), slashing rec -0.016/-0.013, lifting barvariety +2.2/+3.3 to 69.9/75.8, lifting dcv +0.01/+0.01 and tightening worst band +1.1 -> +0.8 dB",
    'eq16':          "v16: sub-45/kick-71/97/292/10640lp EQ + master clip 2.6dB + clean seam_lane +0.2/+0.1 dB + two_chamber -6.5/-9.8 dB flattening all 38 bands inside -0.7..+0.8 dB (vs 547 +1.6 without; band-alone 44 +4.2 -> +3.8), locking 11/11 on s11, lifting seams to -27.0/-24.3 & rms to -13.57/-13.49; v16 about",
    'pulse_lock':    "v16: unified 0.03-beat (14 ms) laid-back pos-3 pocket on kick+snare+metal + warm clean/Rhodes room halos + speed-1.5 side-stick focus in three to two, exploding offgrid +0.09/+0.09 to 0.27/0.27, locking pulse 85.2 on both seeds by +0.029/+0.033 and lifting barvariety +4.3/+6.1",
    'back_prism':    "v16: 2-bar warm Rhodes fifths + 4-bar dry lead2 pedal over smooth -5.6/-4.2 dB legato bass in the way back (clash.py 0), shattering sec 7 0.739/0.723 -> 0.362/0.373 (ramp 0.00 both seeds) and slashing rec -0.120/-0.118 to 0.333/0.343",
    'canon_bloom':   "v16: sparse-even / dense-odd triad-grid pentatonic clean/Rhodes/tom/ss/oh counter-voicings + odd-cycle pos-4 guitar/bass breath & even-cycle soft ride/hat contour (clash.py 0), lifting barvariety +1.4/+3.1 to 72.7/77.7",
    'five_breath':    "v16: softer legato flute (0.06, leg 1.10) & clean (0.015) in three to two bars 1-12 + eerie B-D# flute dyads in six bars 1-8 (clash.py 0 outside six/seven), exploding dcv +0.07/+0.05 to 0.30/0.27, lifting barvariety +2.2/+5.3 and offgrid +0.02/+0.02",
    'eq17':           "v17: surgical EQ17 + quiet-canon re-balance + seam_lane +0.5/+0.6 + seven tritone vel 0.56 + v17 about: 37/38 bands inside +-0.6 dB (worst 292 +0.8 / 83 -0.8 vs 133 +0.9/+1.0 without), band-alone 44 +3.7 -> +3.0 dB, rec 0.333/0.344 -> 0.333/0.333 (s5 0.44/0.47 -> 0.39/0.39), bv +2.9/+2.3, s11 dcv 0.27 -> 0.28",
    'two_hush17':     "v17 WRITTEN AND SHIPPED OFF: shallower -6.1/-9.3 dB two_chamber dip & -1.6 dB Rhodes (--with-two_hush17 100/100, raised s11 s5 0.39 -> 0.42 & narrowed 3 s quiet 0.35/0.34 -> 0.34/0.33 vs off)",
    'mirror_prism17': "v17: 4-bar inversion colour across the tune upside down (tighter bars 1-4, high flute fifth breath bars 5-8, clean pentatonic chimes bars 9-12; clash.py 0), +0.01/+0.02 dB rms with -0.1/+0.0 bv & +0.1/+0.0 s0 292 Hz",
    'bar_weave17':    "v17: alternating 3.75-beat cycle contrast across riff/mirror/six/seven/five (even dark low-octave palm-mute D#5/G#5 or B-F vs odd bright high-octave open F#5/C#5/B5 or B-F + off-grid flute/clean/ss/t1-t2 flashes keeping pulse_lock +0.03 b; clash.py 0 outside six/seven), exploding bv +15.0/+13.1 to 87.9/91.0, lr +0.6/+0.7 & s11 s5 0.41 -> 0.39",
    'tempo_arc17':    "v17: sparse-even / shimmering-odd Rhodes fifth chimes & off-eighth 4.25b ft breath across three to two to one bars 13-24 (clash.py 0; two.py/three.py untouched), lifting bv +0.5/+0.6, s0 offgrid 0.26 -> 0.27, pulling s5 0.40 -> 0.39 & s6 0.44/0.45 -> 0.43/0.44, tightening s11 83 -0.9 -> -0.8",
    'eq18':           "v18: surgical EQ18 + clip 3.15dB ceiling=-0.7dB + bar/two/tempo/back lift + seam_lane +1.1/+1.1: all 38 bands <= +-0.5/0.6 dB (worst 292 +0.5 / 400 +0.6 vs 292 +0.7 / 83 -0.9 without; s0 band-alone 44 +2.9 -> +2.8), rms -13.77/-13.71 -> -13.69/-13.60, bv 91.0/95.5 -> 93.7/97.7, dcv +0.01/+0.01, s6 0.42/0.43 -> 0.41/0.41; v18 about",
    'canon_weave18':  "v18: alternating bar/cycle flute/Rhodes/clean/tom colour across bar, two & back (clash.py 0; two.py/three.py untouched): lifts bv 91.5/94.0 -> 93.7/97.7 (+2.2/+3.7), offgrid 0.27/0.27 -> 0.28/0.28, rms +0.02/+0.03 dB, trims s0 292 +0.6 -> +0.5 & s6 0.42/0.43 -> 0.41/0.41",
    'six_prism18':    "v18: alternating semitone B-F#/D# Rhodes/clean/flute/tom shimmer across six bars 1-16: lifts bv 93.4/97.1 -> 93.7/97.7 (+0.3/+0.6) & trims s11 s6 0.42 -> 0.41 at zero cost",
    'seven_crown18':  "v18 (WRITTEN AND SHIPPED OFF): bars 2 & 4 tritone flute/Rhodes call & 4-cycle off-grid tritone chimes in seven; 0/0 bv and +0.01 s0 s3 & s11 s7 (--with-seven_crown18 renders it)",
    'five_spiral18':  "v18 (WRITTEN AND SHIPPED OFF): progressive off-grid Rhodes/tom polyrhythm & mirror-climax upper fifths in five again; cost -0.9 s0 bv (93.7 -> 92.8) with zero gain elsewhere (--with-five_spiral18 renders it)",
    'eq19':           "v19: surgical EQ19 + quiet-lane rebalance (bar -7.5, two_chamber -8.0/-11.3/-2.0, tempo -3.6/0.7, back -1.0/-0.1, seam +0.05/+0.30): all 38/38 bands within +-0.5 dB on both seeds (band-alone 44 +2.5 dB), rms -13.25/-13.17, s5 0.36/0.35, 3 s quiet 0.32/0.32 (without: rms -13.64/-13.59, bv 92.9/96.2, worst 342 -0.6 / 400 +0.7)",
    'six_lift19':     "v19: six bars 1-8 +0.5/+0.8 dB lift + odd-cycle (cyc mod 2) semitone flute/tom/ss shimmer holding six bars 1-8 at -13.5/-13.3 dBFS and s0 s7 below the 0.45 edge (without: s0 s7 0.45, quiet 0.31/0.32, level_range -0.3/-0.2)",
    'mirror_body19':  "v19: bar-parity (bar_i mod 2) dark-even palm-mute / bright +12 odd voicing (bw_s 0.91/0.70, bv_0 0.91/0.74) + odd-cycle pentatonic Rhodes/flute/tom/ss call in mirror, clash.py 0 (without: 99.733/99.750, master 97.15/97.33, rms -14.09/-14.08, s5 0.42/0.42)",
    'five_drive19':   "v19: bar-parity (bar_i mod 2) dark-even / bright +12 odd voicing (bw_s 0.91/0.70, bv_0 0.91/0.74) + odd-cycle tom/ss punctuation in five again, clash.py 0 (without: s0 99.682, master 96.61, rms -14.10, s5 0.42; s11 s7 0.42)",
    'two_shimmer19':  "v19: WRITTEN AND SHIPPED OFF (--with-two_shimmer19): odd-cycle pentatonic flute/ss sparkle in two and tempo bars 13-24; enabling it pushed s0 342 from -0.5 to -0.6 dB and trimmed s0 level_range 13.2 to 13.1 for +0.1 s11 bv",
    'eq20':           "v20: surgical EQ20 polish off EQ19 (BASS 45 -48.5, KICK 45 -32.7, GTR 45 -24.8, 38/38 bands <= +-0.5 dB both seeds) + quiet-lane rebalance (bar -8.6, tempo -4.8/-0.3, s1v -0.30, s2v -1.25, clean2 end -1.3) + v20 about (without: offgrid 0.25/0.26, dcv 0.28/0.27, bv 94.8/98.2, s0 s7 0.45 edge, quiet 0.28/0.32, worst 547 +0.6 / 3078 -0.6)",
    'cycle_weave20':  "v20: restores 3.75-beat cycle-parity (cyc mod 2) in mirror and five with safe 0.90/0.62 guitar and 0.90/0.66 bass contrast (pm 0.82/0.03) + odd-cycle pos 1 off-grid clean/Rhodes/hat punctuation (clash.py 0; without: bv 94.9/97.0, offgrid 0.28/0.28, worst 342 -0.6 / 400 +0.6, s0 s7 0.38)",
    'riff_weave20':   "v20: safe 0.90/0.62 cycle-parity (pm 0.82/0.03, bass 0.90/0.66) + odd-cycle pos 1 off-grid pentatonic Rhodes/flute/tom/ss/hat call in riff and semitone clean/tom/ss/hat sparkle in six bars 9-16 (clash.py 0 outside six/seven; without: s0 99.694 master 96.74 rms -14.10, s11 bv 97.8, s5/s6 0.43/0.41 and 0.42/0.41, s0 14792 +0.6)",
    'seven_prism20':  "v20: safe 0.90/0.62 cycle-parity (pm 0.82/0.03, bass 0.90/0.66) + odd-cycle pos 4 pickup gallop gate + odd-cycle pos 1 B-F tritone clean/Rhodes/flute/tom/ss/hat prism in seven (clash.py 0 outside six/seven; without: 99.591/99.710 master 95.64/96.91 rms -14.13/-14.09, s0 bv 94.8, s6 0.43/0.44)",
    'back_prism20':   "v20: alternating F# / F#+C# pentatonic clean/Rhodes/flute chime cascade + off-grid 0.75 ss and odd-bar tom in the way back separating s7 chroma from s4 (clash.py 0; without: bv 94.9/97.6, s0 offgrid 0.28, s7 0.38/0.36, s0 14792 +0.6)",
    'eq21':           "v21: surgical EQ21 off EQ20 + tempo -5.4/-0.8 Regime-B guard + closer s2v/clean2 end -0.50 (without: s0 99.869 master 98.6 rms -14.04 cr 12.25 547 +0.6, s11 rms -13.80 3078 -0.5, bv 97.9/99.2, s4-s7 0.28/0.42/0.40/0.32 and 0.25/0.41/0.39/0.30, end -28.0/-26.7; trade: og 0.29/0.28 -> 0.27/0.27, lr 16.8/15.7 -> 14.3/13.8, tb 6.44/6.55 -> 6.37/6.47)",
    'rms_sculpt21':   "v21: widens loud-section cycle contrast (guitar 0.73/0.47 pm 0.86/0.02, bass 0.73/0.54, snare 0.85, kick 0.84/0.82) + six bars 1-8 and back trims, clip drive 3.15 dB unchanged (without: bv 96.9/98.8, rms -13.77/-13.71 cr 12.03/11.97, s0 quiet 0.37, worst 156 -0.5 / 83 -0.6, s5-s7 0.40/0.38/0.31 and 0.39/0.38/0.28; trade: s0 dcv 0.29 -> 0.28)",
    'six_prism21':    "v21 WRITTEN AND SHIPPED OFF (--with-six_prism21): odd-cycle semitone B Rhodes/clean/flute/tom/oh in six; with it on s0 bv fell 98.6 -> 97.9, s11 s5/s6 rose 0.38/0.36 -> 0.39/0.37 and rms slipped -13.73/-13.68 -> -13.74/-13.70",
    'seven_weave21':  "v21: odd-cycle 4-cycle off-grid pos 1/3 B-F tritone Rhodes/clean/ss/ft in seven and pentatonic flute/clean2/toms/ss in riff/mirror/five, clash.py 0 outside six/seven (without: bv 97.5/98.8; trade: s5/s6 +0.01/+0.01)",
    'back_spark21':   "v21: odd-bar F#+C# Rhodes at +2.25 and even-bar t2 at +0.75 in the way back, clash.py 0 (without: s7 0.34/0.31 -> 0.30/0.27, bv 98.4/99.7 -> 98.6/99.8; trade: s0 dcv 0.29 -> 0.28)",
    'eq22':           "v22: surgical EQ22 off EQ21 + six (3.6/2.4/3.2), back (+0.4/+0.5) & five loud-half (+0.5) lifts + opener s1v -0.80 (clip drive 3.15 unchanged); lifts bv 98.5/99.9 -> 100.0/100.0 (v 0.952/0.963), recovers offgrid 0.27/0.27 -> 0.28/0.28 & s0 dcv 0.28 -> 0.29, widens lr 14.3/13.9 -> 15.4/15.0, fixes 61/83 -0.5/-0.5 -> -0.4/-0.3 (all 38/38 <= +-0.5 both), aligns opener -29.2/-28.9 & closer -26.5/-26.0 (trades rms -13.72/-13.69 -> -13.83/-13.79, s5 0.38/0.38 -> 0.40/0.39); v22 about",
    'triad_snap22':   "v22: odd/even kick (0.84/0.78) & snare (0.85/0.79) contrast + odd pos-3 t1/t2/ss + even pos-4 guitar trim (*0.40); lifts bv variety +0.002/+0.001, timbre 6.37/6.47 -> 6.38/6.48, cuts s5 0.41/0.40 -> 0.40/0.39 & s0 s6 0.37 -> 0.36, lifts s0 rms +0.02 & s11 lr 14.9 -> 15.0 (trades s11 133 +0.4 -> +0.5, s0 s7 +0.01)",
    'six_weave22':    "v22: asymmetric 4-cycle semitone B+C# Rhodes/flute/clean accents in six (clash.py 0 outside six/seven); lifts s0 bv variety 0.950 -> 0.952, s11 lr 14.9 -> 15.0 & cuts s11 s7 0.27 -> 0.26 (trades s11 rms -0.01)",
    'canon_air22':    "v22 WRITTEN AND SHIPPED OFF (--with-canon_air22): bar -9.0 + guitar 0.71/0.46 cost s0 rms -13.83 -> -13.84 (crest +0.01), s11 lr 15.0 -> 14.9 and s11 bv variety 0.963 -> 0.962 for +0.001 s0 bv variety",
    'eq23':           "v23: lower-ringing surgical EQ23 off EQ22 (GTR_EQ23 shifted -0.50 dB with -1.62 dB left/right gain + 45/61/71/83/97/114/136/138/156/250/292/342/400/468/6200/10800/12600/lp8780 trims) + +0.2 dB two lift (-7.8/-11.1/-1.8) + seam trims (-1.10/-0.65) + v23 about; flattens 38/38 bands <= +-0.4 both seeds (156 -0.4 / 342 -0.4), recovers rms +0.03/+0.02 (-13.80/-13.77), cuts s0 s4/s7 & s11 s6, aligns closer -26.3/-25.8",
    'triad_pocket23': "v23 WRITTEN AND SHIPPED OFF (--with-triad_pocket23): odd-cycle +0.03 b pos-1 t1/t2+ss+oh accents + cyc mod 4 == 0 downbeat kick 0.64 / tom 0.50 softening; pushed 14792 +0.5/+0.5, dropped s11 og 0.28 -> 0.27, cost timbre -0.01/-0.02 and raised s5/s6",
    'six_shade23':    "v23 WRITTEN AND SHIPPED OFF (--with-six_shade23): Rhodes semitone B+C# shimmer in six bars 9-16; lifted bv variety +0.002/+0.001 & s11 lr +0.1 but cost s0 rms -0.01 and raised s0 s4 0.28 -> 0.29 & s11 s5 0.39 -> 0.40",
    'mirror_halo23':  "v23: odd-cycle off-grid pos-1/3 lead2 pentatonic fifths in mirror bars 1-8 & pos-1 in five again bars 17-24 (clash.py 0); cuts s11 s5 0.40 -> 0.39 while holding 38/38 <= +-0.4 both seeds",
    'eq24':           "v24: gate-safe surgical EQ24 off EQ23 (WARM_FX 292 -20.5 / 400 -0.5 / 460 -13.3, RHODES 292 -19.9 / 320 +3.9 / 400 -0.5 / 460 -7.1, BASS 61 24.15 / 83 16.35 / 136 8.00, GTR 114 -3.65 / 138 8.85 / 156 1.75 / 250 14.30 / 292 -10.85 / 342 13.60 / 400 -12.05 / 468 11.45 / 547 -11.75 / 880 -16.15 / 1026 21.40, drums lp 8720), left/right -1.90 dB, opener s1v -1.55 (closer -0.65), sb -8.8 & v24 about; ablations: bv +0.011/+0.012, rms +0.04/+0.05, tb +0.02/+0.01, worst 400:+0.5 -> 38/38 <= +-0.4 both seeds",
    'offgrid_rim24':  "v24: breaks 3.00b/6.00b on-grid lags without open hi-hat glare (tempo bars 13-24 1.50b ss 0.84 -> 0.46 with kick 0.82 untouched & dry 3.75b +0.00/+2.25b ss foreshadow; five again right st_near pos 3 0.68x & even-cycle bass pos 4 0.45; loud 3.75b kick pos 0 / snare pos 3 0.87, pos 2 kick 0.56 & even-cycle pos 3 dry ss/tom); ablations: s0 og +0.010 (0.27 -> 0.28), lr +0.2/+0.1, s0 bv +0.005, holds 38/38 <= +-0.4 (trade-off: -0.05/-0.02 rms, -0.01 s0 dcv, -0.02/-0.02 tb, +0.02/+0.02 s5/s6)",
    'mirror_bell24':  "v24: darker riff metal (-8.5 vs -6.0 dB, zero mirror metal boost so 14.8 kHz stays +0.4/+0.3) & odd-cycle high-octave staccato clean inverted-pentatonic fifth bells (ROOT+48, len 0.30) in mirror bars 1-16 (clash.py 0); ablations: tb +0.01/+0.01, s5 -0.01/-0.01, s11 s6 -0.01, zero cost to rms or spectrum",
    'six_prism24':    "v24: odd-cycle high-register crystalline clean B+F# & Rhodes B sixth-fifth bells in six bars 1-8 only (clash.py 0 outside six/seven, zero flute mud, bars 9-16 untouched); ablations: bv +0.001/+0.001, s0 s10 -0.01, zero cost to rms, lr, tb, dcv or spectrum"
}
ON = dict.fromkeys(SWITCHES, True)
SHIPS_OFF = ('two_swells', 'tom_grid', 'two_hush17', 'seven_crown18', 'five_spiral18', 'two_shimmer19', 'six_prism21', 'canon_air22', 'triad_pocket23', 'six_shade23')
for _k in SHIPS_OFF:
    ON[_k] = False
V24 = ('eq24', 'offgrid_rim24', 'mirror_bell24', 'six_prism24')
WARM_FX24 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.2 gain=-2.8dB', 'peak cutoff=292 q=2.2 gain=-20.5dB', 'peak cutoff=400 q=2.2 gain=-0.5dB', 'peak cutoff=460 q=1.1 gain=-13.3dB', 'peak cutoff=547 q=2.4 gain=-8.4dB', 'peak cutoff=880 q=0.9 gain=-34.5dB', 'peak cutoff=1200 q=1.2 gain=-20.3dB', 'peak cutoff=3300 q=0.60 gain=-6.8dB', 'lowshelf cutoff=280 gain=0.5dB']}]
WARM_GAIN24 = {'clean': '23.0dB', 'flute': '1.2dB'}
RHODES_EQ24 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.0 gain=-2.6dB', 'peak cutoff=292 q=2.0 gain=-19.9dB', 'peak cutoff=320 q=1.6 gain=3.9dB', 'peak cutoff=400 q=2.2 gain=-0.5dB', 'peak cutoff=460 q=1.2 gain=-7.1dB', 'peak cutoff=547 q=2.2 gain=-8.2dB', 'peak cutoff=3300 q=0.65 gain=-4.8dB']}]
RHODES_GAIN24 = '-6.2dB'
BASS_EQ24 = [{'type': 'eq', 'bands': ['hp cutoff=24', 'peak cutoff=37 q=4.0 gain=24.3dB', 'peak cutoff=45 q=3.4 gain=-52.4dB', 'peak cutoff=61 q=2.8 gain=24.15dB', 'peak cutoff=71 q=2.4 gain=-10.35dB', 'peak cutoff=83 q=2.2 gain=16.35dB', 'peak cutoff=97 q=2.4 gain=-9.55dB', 'peak cutoff=114 q=2.4 gain=-4.75dB', 'peak cutoff=136 q=1.2 gain=8.00dB']}]
KICK_EQ24 = [{'type': 'eq', 'bands': ['peak cutoff=37 q=3.8 gain=15.5dB', 'peak cutoff=45 q=3.4 gain=-36.2dB', 'peak cutoff=61 q=2.8 gain=16.10dB', 'peak cutoff=71 q=2.4 gain=-9.05dB', 'peak cutoff=97 q=2.2 gain=-8.10dB']}]
GTR_EQ24 = [{'type': 'eq', 'bands': ['peak cutoff=45 q=3.2 gain=-27.25dB', 'peak cutoff=114 q=2.4 gain=-3.65dB', 'peak cutoff=138 q=1.2 gain=8.85dB', 'peak cutoff=156 q=2.4 gain=1.75dB', 'peak cutoff=182 q=2.4 gain=-3.15dB', 'peak cutoff=213 q=2.0 gain=-0.45dB', 'peak cutoff=250 q=2.2 gain=14.30dB', 'peak cutoff=292 q=2.4 gain=-10.85dB', 'peak cutoff=342 q=2.0 gain=13.60dB', 'peak cutoff=400 q=2.4 gain=-12.05dB', 'peak cutoff=468 q=2.0 gain=11.45dB', 'peak cutoff=547 q=2.4 gain=-11.75dB', 'peak cutoff=641 q=2.2 gain=16.25dB', 'peak cutoff=749 q=2.2 gain=-1.25dB', 'peak cutoff=880 q=2.2 gain=-16.15dB', 'peak cutoff=1026 q=3.5 gain=21.40dB', 'peak cutoff=1200 q=2.4 gain=-17.05dB', 'peak cutoff=1404 q=3.0 gain=19.00dB', 'peak cutoff=1643 q=2.2 gain=-0.25dB', 'peak cutoff=1922 q=2.2 gain=2.95dB']}]
LEAD_EQ24 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.5 gain=-3.9dB', 'peak cutoff=641 q=2.2 gain=7.6dB', 'peak cutoff=880 q=1.4 gain=-21.4dB', 'peak cutoff=1026 q=3.5 gain=9.8dB', 'peak cutoff=1200 q=1.4 gain=-20.8dB', 'peak cutoff=1404 q=2.8 gain=4.9dB', 'peak cutoff=3000 q=0.8 gain=-2.0dB']}]
V23 = ('eq23', 'triad_pocket23', 'six_shade23', 'mirror_halo23')
WARM_FX23 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.2 gain=-2.8dB', 'peak cutoff=292 q=2.2 gain=-19.8dB', 'peak cutoff=460 q=1.1 gain=-14.0dB', 'peak cutoff=547 q=2.4 gain=-8.4dB', 'peak cutoff=880 q=0.9 gain=-34.5dB', 'peak cutoff=1200 q=1.2 gain=-20.3dB', 'peak cutoff=3300 q=0.60 gain=-6.8dB', 'lowshelf cutoff=280 gain=0.5dB']}]
WARM_GAIN23 = {'clean': '23.0dB', 'flute': '1.2dB'}
RHODES_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.0 gain=-2.6dB', 'peak cutoff=292 q=2.0 gain=-19.2dB', 'peak cutoff=320 q=1.6 gain=3.4dB', 'peak cutoff=460 q=1.2 gain=-7.8dB', 'peak cutoff=547 q=2.2 gain=-8.2dB', 'peak cutoff=3300 q=0.65 gain=-4.8dB']}]
RHODES_GAIN23 = '-6.2dB'
BASS_EQ23 = [{'type': 'eq', 'bands': ['hp cutoff=24', 'peak cutoff=37 q=4.0 gain=24.3dB', 'peak cutoff=45 q=3.4 gain=-52.4dB', 'peak cutoff=61 q=2.8 gain=23.95dB', 'peak cutoff=71 q=2.4 gain=-10.35dB', 'peak cutoff=83 q=2.2 gain=16.15dB', 'peak cutoff=97 q=2.4 gain=-9.55dB', 'peak cutoff=114 q=2.4 gain=-4.75dB', 'peak cutoff=136 q=1.2 gain=8.45dB']}]
KICK_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=37 q=3.8 gain=15.5dB', 'peak cutoff=45 q=3.4 gain=-36.2dB', 'peak cutoff=61 q=2.8 gain=16.10dB', 'peak cutoff=71 q=2.4 gain=-9.05dB', 'peak cutoff=97 q=2.2 gain=-8.10dB']}]
GTR_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=45 q=3.2 gain=-27.25dB', 'peak cutoff=114 q=2.4 gain=-3.85dB', 'peak cutoff=138 q=1.2 gain=9.05dB', 'peak cutoff=156 q=2.4 gain=0.95dB', 'peak cutoff=182 q=2.4 gain=-3.15dB', 'peak cutoff=213 q=2.0 gain=-0.45dB', 'peak cutoff=250 q=2.2 gain=13.45dB', 'peak cutoff=292 q=2.4 gain=-9.65dB', 'peak cutoff=342 q=2.0 gain=11.75dB', 'peak cutoff=400 q=2.4 gain=-10.65dB', 'peak cutoff=468 q=2.0 gain=10.70dB', 'peak cutoff=547 q=2.4 gain=-11.40dB', 'peak cutoff=641 q=2.2 gain=16.25dB', 'peak cutoff=749 q=2.2 gain=-1.25dB', 'peak cutoff=880 q=2.2 gain=-15.90dB', 'peak cutoff=1026 q=3.5 gain=21.20dB', 'peak cutoff=1200 q=2.4 gain=-17.05dB', 'peak cutoff=1404 q=3.0 gain=19.00dB', 'peak cutoff=1643 q=2.2 gain=-0.25dB', 'peak cutoff=1922 q=2.2 gain=2.95dB']}]
LEAD_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.5 gain=-3.9dB', 'peak cutoff=641 q=2.2 gain=7.6dB', 'peak cutoff=880 q=1.4 gain=-21.4dB', 'peak cutoff=1026 q=3.5 gain=9.8dB', 'peak cutoff=1200 q=1.4 gain=-20.8dB', 'peak cutoff=1404 q=2.8 gain=4.9dB', 'peak cutoff=3000 q=0.8 gain=-2.0dB']}]
V22 = ('eq22', 'triad_snap22', 'six_weave22', 'canon_air22')
WARM_FX22 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.2 gain=-2.8dB', 'peak cutoff=292 q=2.2 gain=-19.5dB', 'peak cutoff=460 q=1.1 gain=-14.0dB', 'peak cutoff=547 q=2.4 gain=-8.4dB', 'peak cutoff=880 q=0.9 gain=-34.5dB', 'peak cutoff=1200 q=1.2 gain=-20.3dB', 'peak cutoff=3300 q=0.60 gain=-6.9dB', 'lowshelf cutoff=280 gain=0.5dB']}]
WARM_GAIN22 = {'clean': '23.0dB', 'flute': '1.2dB'}
RHODES_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.0 gain=-2.6dB', 'peak cutoff=292 q=2.0 gain=-18.9dB', 'peak cutoff=320 q=1.6 gain=3.4dB', 'peak cutoff=460 q=1.2 gain=-7.8dB', 'peak cutoff=547 q=2.2 gain=-8.2dB', 'peak cutoff=3300 q=0.65 gain=-4.9dB']}]
RHODES_GAIN22 = '-6.2dB'
BASS_EQ22 = [{'type': 'eq', 'bands': ['hp cutoff=24', 'peak cutoff=37 q=4.0 gain=24.4dB', 'peak cutoff=45 q=3.4 gain=-52.1dB', 'peak cutoff=61 q=2.8 gain=23.5dB', 'peak cutoff=71 q=2.4 gain=-10.0dB', 'peak cutoff=83 q=2.2 gain=15.7dB', 'peak cutoff=97 q=2.4 gain=-8.9dB', 'peak cutoff=114 q=2.4 gain=-5.1dB', 'peak cutoff=136 q=1.2 gain=9.1dB']}]
KICK_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=37 q=3.8 gain=15.6dB', 'peak cutoff=45 q=3.4 gain=-35.9dB', 'peak cutoff=61 q=2.8 gain=15.8dB', 'peak cutoff=71 q=2.4 gain=-8.8dB', 'peak cutoff=97 q=2.2 gain=-7.5dB']}]
GTR_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=45 q=3.2 gain=-27.0dB', 'peak cutoff=114 q=2.4 gain=-3.9dB', 'peak cutoff=138 q=1.2 gain=9.7dB', 'peak cutoff=182 q=2.4 gain=-2.9dB', 'peak cutoff=213 q=2.0 gain=-0.2dB', 'peak cutoff=250 q=2.2 gain=13.3dB', 'peak cutoff=292 q=2.4 gain=-9.0dB', 'peak cutoff=342 q=2.0 gain=11.3dB', 'peak cutoff=400 q=2.4 gain=-9.8dB', 'peak cutoff=468 q=2.0 gain=10.3dB', 'peak cutoff=547 q=2.4 gain=-11.1dB', 'peak cutoff=641 q=2.2 gain=16.4dB', 'peak cutoff=749 q=2.2 gain=-1.0dB', 'peak cutoff=880 q=2.2 gain=-15.6dB', 'peak cutoff=1026 q=3.5 gain=21.1dB', 'peak cutoff=1200 q=2.4 gain=-16.8dB', 'peak cutoff=1404 q=3.0 gain=19.2dB', 'peak cutoff=1643 q=2.2 gain=0.0dB', 'peak cutoff=1922 q=2.2 gain=3.2dB']}]
LEAD_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.5 gain=-4.2dB', 'peak cutoff=641 q=2.2 gain=7.6dB', 'peak cutoff=880 q=1.4 gain=-21.4dB', 'peak cutoff=1026 q=3.5 gain=9.6dB', 'peak cutoff=1200 q=1.4 gain=-20.8dB', 'peak cutoff=1404 q=2.8 gain=4.9dB', 'peak cutoff=3000 q=0.8 gain=-2.1dB']}]
V21 = ('eq21', 'rms_sculpt21', 'six_prism21', 'seven_weave21', 'back_spark21')
WARM_FX21 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.2 gain=-2.8dB', 'peak cutoff=292 q=2.2 gain=-19.2dB', 'peak cutoff=460 q=1.1 gain=-14.1dB', 'peak cutoff=547 q=2.4 gain=-8.3dB', 'peak cutoff=880 q=0.9 gain=-34.2dB', 'peak cutoff=1200 q=1.2 gain=-20.3dB', 'peak cutoff=3300 q=0.60 gain=-6.9dB', 'lowshelf cutoff=280 gain=0.5dB']}]
WARM_GAIN21 = {'clean': '23.0dB', 'flute': '1.2dB'}
RHODES_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.0 gain=-2.6dB', 'peak cutoff=292 q=2.0 gain=-18.6dB', 'peak cutoff=320 q=1.6 gain=3.2dB', 'peak cutoff=460 q=1.2 gain=-7.9dB', 'peak cutoff=547 q=2.2 gain=-8.1dB', 'peak cutoff=3300 q=0.65 gain=-4.9dB']}]
RHODES_GAIN21 = '-6.2dB'
BASS_EQ21 = [{'type': 'eq', 'bands': ['hp cutoff=24', 'peak cutoff=37 q=4.0 gain=24.4dB', 'peak cutoff=45 q=3.4 gain=-51.9dB', 'peak cutoff=61 q=2.8 gain=22.9dB', 'peak cutoff=71 q=2.4 gain=-9.8dB', 'peak cutoff=83 q=2.2 gain=15.1dB', 'peak cutoff=97 q=2.4 gain=-8.5dB', 'peak cutoff=114 q=2.4 gain=-5.4dB', 'peak cutoff=136 q=1.2 gain=9.3dB']}]
KICK_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=37 q=3.8 gain=15.6dB', 'peak cutoff=45 q=3.4 gain=-35.7dB', 'peak cutoff=61 q=2.8 gain=15.4dB', 'peak cutoff=71 q=2.4 gain=-8.7dB', 'peak cutoff=97 q=2.2 gain=-7.2dB']}]
GTR_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=45 q=3.2 gain=-27.0dB', 'peak cutoff=114 q=2.4 gain=-4.2dB', 'peak cutoff=138 q=1.2 gain=9.4dB', 'peak cutoff=182 q=2.4 gain=-2.8dB', 'peak cutoff=213 q=2.0 gain=-0.2dB', 'peak cutoff=250 q=2.2 gain=12.7dB', 'peak cutoff=292 q=2.4 gain=-8.5dB', 'peak cutoff=342 q=2.0 gain=10.4dB', 'peak cutoff=400 q=2.4 gain=-9.0dB', 'peak cutoff=468 q=2.0 gain=9.8dB', 'peak cutoff=547 q=2.4 gain=-10.8dB', 'peak cutoff=641 q=2.2 gain=16.1dB', 'peak cutoff=749 q=2.2 gain=-0.8dB', 'peak cutoff=880 q=2.2 gain=-15.1dB', 'peak cutoff=1026 q=3.5 gain=20.8dB', 'peak cutoff=1200 q=2.4 gain=-16.6dB', 'peak cutoff=1404 q=3.0 gain=19.2dB', 'peak cutoff=1643 q=2.2 gain=0.0dB', 'peak cutoff=1922 q=2.2 gain=3.2dB']}]
LEAD_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.5 gain=-4.3dB', 'peak cutoff=641 q=2.2 gain=7.6dB', 'peak cutoff=880 q=1.4 gain=-21.1dB', 'peak cutoff=1026 q=3.5 gain=9.6dB', 'peak cutoff=1200 q=1.4 gain=-20.8dB', 'peak cutoff=1404 q=2.8 gain=4.9dB', 'peak cutoff=3000 q=0.8 gain=-2.1dB']}]
V20 = ('eq20', 'cycle_weave20', 'riff_weave20', 'seven_prism20', 'back_prism20')
WARM_FX20 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.2 gain=-2.8dB', 'peak cutoff=292 q=2.2 gain=-18.0dB', 'peak cutoff=460 q=1.1 gain=-14.9dB', 'peak cutoff=547 q=2.4 gain=-7.2dB', 'peak cutoff=880 q=0.9 gain=-33.2dB', 'peak cutoff=1200 q=1.2 gain=-19.8dB', 'peak cutoff=3300 q=0.60 gain=-7.0dB', 'lowshelf cutoff=280 gain=0.5dB']}]
WARM_GAIN20 = {'clean': '23.0dB', 'flute': '1.2dB'}
RHODES_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.0 gain=-2.6dB', 'peak cutoff=292 q=2.0 gain=-17.4dB', 'peak cutoff=320 q=1.6 gain=1.8dB', 'peak cutoff=460 q=1.2 gain=-8.7dB', 'peak cutoff=547 q=2.2 gain=-7.0dB', 'peak cutoff=3300 q=0.65 gain=-5.0dB']}]
RHODES_GAIN20 = '-6.2dB'
BASS_EQ20 = [{'type': 'eq', 'bands': ['hp cutoff=24', 'peak cutoff=37 q=4.0 gain=24.2dB', 'peak cutoff=45 q=3.4 gain=-48.5dB', 'peak cutoff=61 q=2.8 gain=20.7dB', 'peak cutoff=71 q=2.4 gain=-7.9dB', 'peak cutoff=83 q=2.2 gain=13.0dB', 'peak cutoff=97 q=2.4 gain=-7.1dB', 'peak cutoff=114 q=2.4 gain=-6.0dB', 'peak cutoff=136 q=1.2 gain=9.5dB']}]
KICK_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=37 q=3.8 gain=15.4dB', 'peak cutoff=45 q=3.4 gain=-32.7dB', 'peak cutoff=61 q=2.8 gain=13.8dB', 'peak cutoff=71 q=2.4 gain=-7.0dB', 'peak cutoff=97 q=2.2 gain=-6.0dB']}]
GTR_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=45 q=3.2 gain=-24.8dB', 'peak cutoff=114 q=2.4 gain=-4.7dB', 'peak cutoff=138 q=1.2 gain=9.7dB', 'peak cutoff=182 q=2.4 gain=-2.3dB', 'peak cutoff=213 q=2.0 gain=-0.2dB', 'peak cutoff=250 q=2.2 gain=10.8dB', 'peak cutoff=292 q=2.4 gain=-5.6dB', 'peak cutoff=342 q=2.0 gain=7.6dB', 'peak cutoff=400 q=2.4 gain=-5.3dB', 'peak cutoff=468 q=2.0 gain=7.7dB', 'peak cutoff=547 q=2.4 gain=-8.3dB', 'peak cutoff=641 q=2.2 gain=14.8dB', 'peak cutoff=749 q=2.2 gain=-0.2dB', 'peak cutoff=880 q=2.2 gain=-13.2dB', 'peak cutoff=1026 q=3.5 gain=19.9dB', 'peak cutoff=1200 q=2.4 gain=-15.7dB', 'peak cutoff=1404 q=3.0 gain=19.0dB', 'peak cutoff=1643 q=2.2 gain=0.0dB', 'peak cutoff=1922 q=2.2 gain=3.0dB']}]
LEAD_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.5 gain=-5.4dB', 'peak cutoff=641 q=2.2 gain=6.9dB', 'peak cutoff=880 q=1.4 gain=-20.0dB', 'peak cutoff=1026 q=3.5 gain=9.1dB', 'peak cutoff=1200 q=1.4 gain=-20.0dB', 'peak cutoff=1404 q=2.8 gain=4.8dB', 'peak cutoff=3000 q=0.8 gain=-2.2dB']}]
V19 = ('eq19', 'six_lift19', 'mirror_body19', 'five_drive19', 'two_shimmer19')
WARM_FX19 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.2 gain=-2.8dB', 'peak cutoff=292 q=2.2 gain=-17.6dB', 'peak cutoff=460 q=1.1 gain=-15.2dB', 'peak cutoff=547 q=2.4 gain=-7.0dB', 'peak cutoff=880 q=0.9 gain=-33.1dB', 'peak cutoff=1200 q=1.2 gain=-19.8dB', 'peak cutoff=3300 q=0.60 gain=-7.6dB', 'lowshelf cutoff=280 gain=0.5dB']}]
WARM_GAIN19 = {'clean': '23.0dB', 'flute': '1.2dB'}
RHODES_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.0 gain=-2.6dB', 'peak cutoff=292 q=2.0 gain=-17.0dB', 'peak cutoff=320 q=1.6 gain=0.8dB', 'peak cutoff=460 q=1.2 gain=-9.0dB', 'peak cutoff=547 q=2.2 gain=-6.8dB', 'peak cutoff=3300 q=0.65 gain=-5.6dB']}]
RHODES_GAIN19 = '-6.2dB'
BASS_EQ19 = [{'type': 'eq', 'bands': ['hp cutoff=24', 'peak cutoff=37 q=4.0 gain=24.2dB', 'peak cutoff=45 q=3.4 gain=-48.1dB', 'peak cutoff=61 q=2.8 gain=19.8dB', 'peak cutoff=71 q=2.4 gain=-7.7dB', 'peak cutoff=83 q=2.2 gain=12.2dB', 'peak cutoff=97 q=2.4 gain=-6.7dB', 'peak cutoff=114 q=2.4 gain=-6.3dB', 'peak cutoff=136 q=1.2 gain=9.7dB']}]
KICK_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=37 q=3.8 gain=15.4dB', 'peak cutoff=45 q=3.4 gain=-31.8dB', 'peak cutoff=61 q=2.8 gain=13.4dB', 'peak cutoff=71 q=2.4 gain=-6.9dB', 'peak cutoff=97 q=2.2 gain=-5.9dB']}]
GTR_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=45 q=3.2 gain=-23.7dB', 'peak cutoff=114 q=2.4 gain=-4.9dB', 'peak cutoff=138 q=1.2 gain=10.0dB', 'peak cutoff=182 q=2.4 gain=-2.2dB', 'peak cutoff=213 q=2.0 gain=-0.2dB', 'peak cutoff=250 q=2.2 gain=10.3dB', 'peak cutoff=292 q=2.4 gain=-4.9dB', 'peak cutoff=342 q=2.0 gain=6.4dB', 'peak cutoff=400 q=2.4 gain=-4.7dB', 'peak cutoff=468 q=2.0 gain=6.9dB', 'peak cutoff=547 q=2.4 gain=-7.8dB', 'peak cutoff=641 q=2.2 gain=14.6dB', 'peak cutoff=749 q=2.2 gain=-0.2dB', 'peak cutoff=880 q=2.2 gain=-12.7dB', 'peak cutoff=1026 q=3.5 gain=19.7dB', 'peak cutoff=1200 q=2.4 gain=-15.5dB', 'peak cutoff=1404 q=3.0 gain=18.9dB', 'peak cutoff=1643 q=2.2 gain=0.0dB', 'peak cutoff=1922 q=2.2 gain=2.9dB']}]
LEAD_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.5 gain=-5.8dB', 'peak cutoff=641 q=2.2 gain=6.7dB', 'peak cutoff=880 q=1.4 gain=-19.8dB', 'peak cutoff=1026 q=3.5 gain=8.9dB', 'peak cutoff=1200 q=1.4 gain=-20.0dB', 'peak cutoff=1404 q=2.8 gain=4.7dB', 'peak cutoff=3000 q=0.8 gain=-3.1dB']}]
V18 = ('eq18', 'canon_weave18', 'six_prism18', 'seven_crown18', 'five_spiral18')
WARM_FX18 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.2 gain=-2.8dB', 'peak cutoff=292 q=2.2 gain=-15.4dB', 'peak cutoff=460 q=1.1 gain=-15.2dB', 'peak cutoff=547 q=2.4 gain=-6.8dB', 'peak cutoff=880 q=0.9 gain=-32.4dB', 'peak cutoff=1200 q=1.2 gain=-19.8dB', 'peak cutoff=3300 q=0.60 gain=-7.4dB', 'lowshelf cutoff=280 gain=0.4dB']}]
WARM_GAIN18 = {'clean': '23.0dB', 'flute': '1.2dB'}
RHODES_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.0 gain=-2.6dB', 'peak cutoff=292 q=2.0 gain=-14.8dB', 'peak cutoff=320 q=1.6 gain=-1.2dB', 'peak cutoff=460 q=1.2 gain=-9.0dB', 'peak cutoff=547 q=2.2 gain=-6.6dB', 'peak cutoff=3300 q=0.65 gain=-5.4dB']}]
RHODES_GAIN18 = '-6.2dB'
BASS_EQ18 = [{'type': 'eq', 'bands': ['hp cutoff=24', 'peak cutoff=37 q=4.0 gain=24.2dB', 'peak cutoff=45 q=3.4 gain=-47.2dB', 'peak cutoff=61 q=2.8 gain=19.8dB', 'peak cutoff=71 q=2.4 gain=-7.6dB', 'peak cutoff=83 q=2.2 gain=12.2dB', 'peak cutoff=97 q=2.4 gain=-6.6dB', 'peak cutoff=114 q=2.4 gain=-6.4dB', 'peak cutoff=136 q=1.2 gain=9.8dB']}]
KICK_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=37 q=3.8 gain=15.4dB', 'peak cutoff=45 q=3.4 gain=-31.0dB', 'peak cutoff=61 q=2.8 gain=13.4dB', 'peak cutoff=71 q=2.4 gain=-6.8dB', 'peak cutoff=97 q=2.2 gain=-5.8dB']}]
GTR_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=45 q=3.2 gain=-23.2dB', 'peak cutoff=114 q=2.4 gain=-5.0dB', 'peak cutoff=138 q=1.2 gain=10.2dB', 'peak cutoff=182 q=2.4 gain=-2.2dB', 'peak cutoff=213 q=2.0 gain=-0.2dB', 'peak cutoff=250 q=2.2 gain=9.0dB', 'peak cutoff=292 q=2.4 gain=-2.8dB', 'peak cutoff=342 q=2.0 gain=3.0dB', 'peak cutoff=400 q=2.4 gain=-1.0dB', 'peak cutoff=468 q=2.0 gain=6.2dB', 'peak cutoff=547 q=2.4 gain=-7.4dB', 'peak cutoff=641 q=2.2 gain=14.4dB', 'peak cutoff=749 q=2.2 gain=-0.2dB', 'peak cutoff=880 q=2.2 gain=-11.6dB', 'peak cutoff=1026 q=3.5 gain=19.7dB', 'peak cutoff=1200 q=2.4 gain=-15.4dB', 'peak cutoff=1404 q=3.0 gain=18.9dB', 'peak cutoff=1643 q=2.2 gain=0.0dB', 'peak cutoff=1922 q=2.2 gain=2.8dB']}]
LEAD_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.5 gain=-5.8dB', 'peak cutoff=641 q=2.2 gain=6.6dB', 'peak cutoff=880 q=1.4 gain=-19.6dB', 'peak cutoff=1026 q=3.5 gain=9.0dB', 'peak cutoff=1200 q=1.4 gain=-19.8dB', 'peak cutoff=1404 q=2.8 gain=5.0dB', 'peak cutoff=3000 q=0.8 gain=-2.8dB']}]
V17 = ('eq17', 'two_hush17', 'mirror_prism17', 'bar_weave17', 'tempo_arc17')   # this round's switches: four on + two_hush17 SHIPS_OFF; the four on-switches off is v16 byte for byte
WARM_FX17 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.2 gain=-2.8dB', 'peak cutoff=292 q=2.2 gain=-12.8dB', 'peak cutoff=460 q=1.1 gain=-15.2dB', 'peak cutoff=547 q=2.4 gain=-6.6dB', 'peak cutoff=880 q=0.9 gain=-31.4dB', 'peak cutoff=1200 q=1.2 gain=-18.4dB', 'peak cutoff=3300 q=0.60 gain=-7.4dB', 'lowshelf cutoff=280 gain=0.4dB']}]
WARM_GAIN17 = {'clean': '23.0dB', 'flute': '1.2dB'}
RHODES_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.0 gain=-2.6dB', 'peak cutoff=292 q=2.0 gain=-11.8dB', 'peak cutoff=320 q=1.6 gain=-2.4dB', 'peak cutoff=460 q=1.2 gain=-8.4dB', 'peak cutoff=547 q=2.2 gain=-6.4dB', 'peak cutoff=3300 q=0.65 gain=-5.4dB']}]
RHODES_GAIN17 = '-6.3dB'
BASS_EQ17 = [{'type': 'eq', 'bands': ['hp cutoff=24', 'peak cutoff=37 q=4.0 gain=24.4dB', 'peak cutoff=45 q=3.4 gain=-45.4dB', 'peak cutoff=61 q=2.8 gain=18.8dB', 'peak cutoff=71 q=2.4 gain=-6.0dB', 'peak cutoff=83 q=2.2 gain=9.0dB', 'peak cutoff=97 q=2.4 gain=-4.4dB', 'peak cutoff=114 q=2.4 gain=-6.4dB', 'peak cutoff=136 q=1.2 gain=9.8dB']}]
KICK_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=37 q=3.8 gain=15.6dB', 'peak cutoff=45 q=3.4 gain=-30.6dB', 'peak cutoff=61 q=2.8 gain=13.0dB', 'peak cutoff=71 q=2.4 gain=-6.2dB', 'peak cutoff=97 q=2.2 gain=-5.2dB']}]
GTR_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=45 q=3.2 gain=-23.0dB', 'peak cutoff=114 q=2.4 gain=-5.0dB', 'peak cutoff=138 q=1.2 gain=10.2dB', 'peak cutoff=182 q=2.4 gain=-2.2dB', 'peak cutoff=213 q=2.0 gain=-0.2dB', 'peak cutoff=250 q=2.2 gain=7.2dB', 'peak cutoff=342 q=2.0 gain=0.8dB', 'peak cutoff=468 q=2.0 gain=6.0dB', 'peak cutoff=547 q=2.4 gain=-7.2dB', 'peak cutoff=641 q=2.2 gain=14.2dB', 'peak cutoff=749 q=2.2 gain=-0.2dB', 'peak cutoff=880 q=2.2 gain=-10.0dB', 'peak cutoff=1026 q=3.5 gain=19.2dB', 'peak cutoff=1200 q=2.4 gain=-13.8dB', 'peak cutoff=1404 q=3.0 gain=18.4dB', 'peak cutoff=1643 q=2.2 gain=0.0dB', 'peak cutoff=1922 q=2.2 gain=2.8dB']}]
LEAD_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.5 gain=-5.8dB', 'peak cutoff=641 q=2.2 gain=6.6dB', 'peak cutoff=880 q=1.4 gain=-18.6dB', 'peak cutoff=1026 q=3.5 gain=9.0dB', 'peak cutoff=1200 q=1.4 gain=-18.6dB', 'peak cutoff=1404 q=2.8 gain=5.0dB', 'peak cutoff=3000 q=0.8 gain=-2.8dB']}]
V16 = ('eq16', 'pulse_lock', 'back_prism', 'canon_bloom', 'five_breath')   # v16's switches
WARM_FX16 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.2 gain=-2.0dB', 'peak cutoff=292 q=2.2 gain=-6.8dB', 'peak cutoff=460 q=1.1 gain=-15.4dB', 'peak cutoff=547 q=2.4 gain=-3.4dB', 'peak cutoff=880 q=0.9 gain=-29.2dB', 'peak cutoff=1200 q=1.2 gain=-16.0dB', 'peak cutoff=3300 q=0.60 gain=-7.6dB', 'lowshelf cutoff=280 gain=0.4dB']}]
WARM_GAIN16 = {'clean': '20.6dB', 'flute': '-0.8dB'}
RHODES_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=2.0 gain=-1.8dB', 'peak cutoff=292 q=2.0 gain=-6.0dB', 'peak cutoff=320 q=1.6 gain=-2.2dB', 'peak cutoff=460 q=1.2 gain=-8.8dB', 'peak cutoff=547 q=2.2 gain=-3.4dB', 'peak cutoff=3300 q=0.65 gain=-5.6dB']}]
RHODES_GAIN16 = '-8.6dB'
BASS_EQ16 = [{'type': 'eq', 'bands': ['hp cutoff=24', 'peak cutoff=37 q=4.0 gain=23.4dB', 'peak cutoff=45 q=3.4 gain=-42.2dB', 'peak cutoff=61 q=2.8 gain=16.4dB', 'peak cutoff=71 q=2.4 gain=-2.8dB', 'peak cutoff=83 q=2.2 gain=6.6dB', 'peak cutoff=97 q=2.4 gain=-2.8dB', 'peak cutoff=114 q=2.4 gain=-6.4dB', 'peak cutoff=136 q=1.2 gain=11.0dB']}]
KICK_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=37 q=3.8 gain=14.8dB', 'peak cutoff=45 q=3.4 gain=-27.4dB', 'peak cutoff=61 q=2.8 gain=10.8dB', 'peak cutoff=71 q=2.4 gain=-3.0dB', 'peak cutoff=97 q=2.2 gain=-3.6dB']}]
GTR_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=45 q=3.2 gain=-21.0dB', 'peak cutoff=114 q=2.4 gain=-4.8dB', 'peak cutoff=138 q=1.2 gain=11.2dB', 'peak cutoff=182 q=2.4 gain=-2.0dB', 'peak cutoff=213 q=2.0 gain=0.2dB', 'peak cutoff=250 q=2.2 gain=2.6dB', 'peak cutoff=342 q=2.0 gain=-0.6dB', 'peak cutoff=468 q=2.0 gain=3.0dB', 'peak cutoff=547 q=2.4 gain=-4.0dB', 'peak cutoff=641 q=2.2 gain=10.8dB', 'peak cutoff=749 q=2.2 gain=-0.4dB', 'peak cutoff=880 q=2.2 gain=-7.6dB', 'peak cutoff=1026 q=3.5 gain=17.4dB', 'peak cutoff=1200 q=2.4 gain=-10.8dB', 'peak cutoff=1404 q=3.0 gain=17.2dB', 'peak cutoff=1643 q=2.2 gain=0.8dB', 'peak cutoff=1922 q=2.2 gain=0.8dB']}]
LEAD_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.5 gain=-7.0dB', 'peak cutoff=641 q=2.2 gain=5.6dB', 'peak cutoff=880 q=1.4 gain=-17.6dB', 'peak cutoff=1026 q=3.5 gain=8.4dB', 'peak cutoff=1200 q=1.4 gain=-17.2dB', 'peak cutoff=1404 q=2.8 gain=4.8dB', 'peak cutoff=3000 q=0.8 gain=-3.4dB']}]
V15 = ('eq15', 'riff_dark', 'two_chamber', 'seven_rift', 'triad_snap')   # v15's switches
WARM_FX15 = [{'type': 'eq', 'bands': ['peak cutoff=292 q=2.2 gain=-2.8dB', 'peak cutoff=460 q=1.1 gain=-17.0dB', 'peak cutoff=880 q=0.9 gain=-27.0dB', 'peak cutoff=1200 q=1.2 gain=-14.0dB', 'peak cutoff=3300 q=0.60 gain=-7.6dB', 'lowshelf cutoff=280 gain=0.4dB']}]
WARM_GAIN15 = {'clean': '16.6dB', 'flute': '-2.4dB'}
RHODES_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=292 q=2.0 gain=-2.8dB', 'peak cutoff=320 q=1.6 gain=-2.4dB', 'peak cutoff=460 q=1.2 gain=-10.0dB', 'peak cutoff=3300 q=0.65 gain=-5.6dB']}]
RHODES_GAIN15 = '-9.3dB'
BASS_EQ15 = [{'type': 'eq', 'bands': ['hp cutoff=24', 'peak cutoff=37 q=4.0 gain=21.8dB', 'peak cutoff=45 q=3.4 gain=-38.8dB', 'peak cutoff=61 q=2.8 gain=13.0dB', 'peak cutoff=71 q=2.4 gain=0.4dB', 'peak cutoff=83 q=2.2 gain=4.0dB', 'peak cutoff=97 q=2.4 gain=-2.8dB', 'peak cutoff=114 q=2.4 gain=-7.8dB', 'peak cutoff=136 q=1.2 gain=13.0dB']}]
KICK_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=37 q=3.8 gain=13.8dB', 'peak cutoff=45 q=3.4 gain=-24.6dB', 'peak cutoff=61 q=2.8 gain=8.4dB', 'peak cutoff=71 q=2.4 gain=0.4dB', 'peak cutoff=97 q=2.2 gain=-1.8dB']}]
TOMS_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=2.2 gain=-3.0dB', 'peak cutoff=182 q=2.2 gain=-5.4dB']}]
GTR_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=45 q=3.2 gain=-20.5dB', 'peak cutoff=114 q=2.4 gain=-6.4dB', 'peak cutoff=138 q=1.2 gain=13.0dB', 'peak cutoff=182 q=2.4 gain=-1.6dB', 'peak cutoff=213 q=2.0 gain=1.2dB', 'peak cutoff=342 q=2.0 gain=-2.0dB', 'peak cutoff=641 q=2.2 gain=7.6dB', 'peak cutoff=880 q=2.2 gain=-4.0dB', 'peak cutoff=1026 q=3.5 gain=13.4dB', 'peak cutoff=1200 q=2.4 gain=-6.6dB', 'peak cutoff=1404 q=3.0 gain=13.4dB', 'peak cutoff=1643 q=2.2 gain=1.0dB', 'peak cutoff=1922 q=2.2 gain=0.8dB']}]
LEAD_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.5 gain=-7.0dB', 'peak cutoff=641 q=2.2 gain=5.6dB', 'peak cutoff=880 q=1.4 gain=-16.4dB', 'peak cutoff=1026 q=3.5 gain=8.4dB', 'peak cutoff=1200 q=1.4 gain=-17.2dB', 'peak cutoff=1404 q=2.8 gain=4.8dB', 'peak cutoff=3000 q=0.8 gain=-3.4dB']}]
LEAD2_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=1.4 gain=2.6dB', 'peak cutoff=468 q=1.5 gain=-6.4dB', 'peak cutoff=641 q=2.2 gain=5.0dB', 'peak cutoff=880 q=1.4 gain=-14.8dB', 'peak cutoff=1026 q=3.5 gain=7.8dB', 'peak cutoff=1200 q=1.4 gain=-15.6dB', 'peak cutoff=1404 q=2.8 gain=4.4dB', 'peak cutoff=3000 q=0.8 gain=-2.8dB']}]
V14 = ('eq14', 'harm_turn', 'offgrid14', 'canon_breathe', 'two_arc')   # v14's switches
WARM_FX14 = [{'type': 'eq', 'bands': ['peak cutoff=460 q=1.1 gain=-15.6dB', 'peak cutoff=880 q=0.9 gain=-24.6dB', 'peak cutoff=1200 q=1.2 gain=-13.2dB', 'peak cutoff=3300 q=0.60 gain=-7.6dB', 'lowshelf cutoff=280 gain=0.8dB']}]
WARM_GAIN14 = {'clean': '16.2dB', 'flute': '-2.4dB'}
RHODES_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=320 q=1.6 gain=-2.2dB', 'peak cutoff=460 q=1.2 gain=-8.8dB', 'peak cutoff=3300 q=0.65 gain=-5.6dB']}]
RHODES_GAIN14 = '-9.6dB'
BASS_EQ14 = [{'type': 'eq', 'bands': ['hp cutoff=24', 'peak cutoff=37 q=4.0 gain=17.8dB', 'peak cutoff=45 q=3.4 gain=-30.2dB', 'peak cutoff=61 q=2.8 gain=9.4dB', 'peak cutoff=71 q=2.4 gain=-0.2dB', 'peak cutoff=83 q=2.2 gain=3.2dB', 'peak cutoff=97 q=2.4 gain=-1.6dB', 'peak cutoff=114 q=2.4 gain=-8.2dB', 'peak cutoff=136 q=1.2 gain=11.6dB']}]
KICK_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=37 q=3.8 gain=10.0dB', 'peak cutoff=45 q=3.4 gain=-16.0dB', 'peak cutoff=61 q=2.8 gain=5.8dB', 'peak cutoff=71 q=2.4 gain=0.2dB']}]
GTR_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=45 q=3.2 gain=-14.0dB', 'peak cutoff=114 q=2.4 gain=-6.8dB', 'peak cutoff=138 q=1.2 gain=11.4dB', 'peak cutoff=213 q=2.0 gain=1.4dB', 'peak cutoff=342 q=2.0 gain=-2.0dB', 'peak cutoff=641 q=2.2 gain=6.8dB', 'peak cutoff=880 q=2.2 gain=-2.8dB', 'peak cutoff=1026 q=3.5 gain=11.6dB', 'peak cutoff=1200 q=2.4 gain=-5.4dB', 'peak cutoff=1404 q=3.0 gain=12.0dB', 'peak cutoff=1643 q=2.2 gain=0.6dB', 'peak cutoff=1922 q=2.2 gain=0.4dB']}]
LEAD_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.5 gain=-6.0dB', 'peak cutoff=641 q=2.2 gain=4.8dB', 'peak cutoff=880 q=1.4 gain=-14.8dB', 'peak cutoff=1026 q=3.5 gain=6.8dB', 'peak cutoff=1200 q=1.4 gain=-16.0dB', 'peak cutoff=1404 q=2.8 gain=3.8dB', 'peak cutoff=3000 q=0.8 gain=-3.6dB']}]
LEAD2_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=1.4 gain=2.8dB', 'peak cutoff=468 q=1.5 gain=-5.4dB', 'peak cutoff=641 q=2.2 gain=4.2dB', 'peak cutoff=880 q=1.4 gain=-13.2dB', 'peak cutoff=1026 q=3.5 gain=6.2dB', 'peak cutoff=1200 q=1.4 gain=-14.4dB', 'peak cutoff=1404 q=2.8 gain=3.4dB', 'peak cutoff=3000 q=0.8 gain=-3.0dB']}]
V13 = ('eq13', 'deep_shelf', 'two_color', 'triad_sync', 'riff_phrase')   # v13's switches
WARM_FX13 = [{'type': 'eq', 'bands': ['peak cutoff=460 q=1.1 gain=-14.2dB', 'peak cutoff=880 q=0.9 gain=-20.5dB', 'peak cutoff=1200 q=1.2 gain=-10.8dB', 'peak cutoff=3300 q=0.60 gain=-7.2dB', 'lowshelf cutoff=280 gain=1.8dB']}]
WARM_GAIN13 = {'clean': '14.8dB', 'flute': '-3.8dB'}
RHODES_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=460 q=1.2 gain=-7.6dB', 'peak cutoff=3300 q=0.65 gain=-5.2dB']}]
RHODES_GAIN13 = '-10.9dB'
BASS_EQ13 = [{'type': 'eq', 'bands': ['hp cutoff=24', 'peak cutoff=37 q=3.2 gain=13.8dB', 'peak cutoff=45 q=2.8 gain=-21.4dB', 'peak cutoff=61 q=2.2 gain=9.8dB', 'peak cutoff=71 q=2.4 gain=-1.5dB', 'peak cutoff=114 q=2.4 gain=-6.6dB', 'peak cutoff=145 q=1.1 gain=9.8dB']}]
KICK_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=37 q=2.6 gain=7.0dB', 'peak cutoff=45 q=2.8 gain=-8.4dB', 'peak cutoff=61 q=2.2 gain=6.4dB']}]
GTR_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=45 q=2.6 gain=-8.0dB', 'peak cutoff=114 q=2.4 gain=-5.0dB', 'peak cutoff=148 q=1.1 gain=9.2dB', 'peak cutoff=641 q=2.2 gain=3.0dB', 'peak cutoff=1026 q=3.5 gain=7.4dB', 'peak cutoff=1200 q=2.4 gain=-2.6dB', 'peak cutoff=1404 q=3.0 gain=8.0dB']}]
LEAD_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.5 gain=-5.0dB', 'peak cutoff=641 q=2.2 gain=2.2dB', 'peak cutoff=880 q=1.4 gain=-9.4dB', 'peak cutoff=1026 q=3.5 gain=3.2dB', 'peak cutoff=1200 q=1.4 gain=-12.8dB', 'peak cutoff=3000 q=0.8 gain=-3.2dB']}]
LEAD2_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=1.4 gain=2.2dB', 'peak cutoff=468 q=1.5 gain=-4.4dB', 'peak cutoff=641 q=2.2 gain=1.8dB', 'peak cutoff=880 q=1.4 gain=-8.2dB', 'peak cutoff=1026 q=3.5 gain=2.8dB', 'peak cutoff=1200 q=1.4 gain=-11.2dB', 'peak cutoff=3000 q=0.8 gain=-2.6dB']}]
V12 = ('sub1', 'six_sync', 'deep_drop', 'seven_arc', 'back_drive')   # v12's switches
WARM_FX12 = [{'type': 'eq', 'bands': ['peak cutoff=460 q=1.1 gain=-12.5dB', 'peak cutoff=880 q=0.9 gain=-17.0dB', 'peak cutoff=1200 q=1.2 gain=-7.0dB', 'peak cutoff=3000 q=0.65 gain=-5.8dB', 'lowshelf cutoff=280 gain=2.5dB']}]
WARM_GAIN12 = {'clean': '12.7dB', 'flute': '-5.6dB'}
RHODES_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=460 q=1.2 gain=-6.2dB', 'peak cutoff=3000 q=0.7 gain=-3.8dB']}]
RHODES_GAIN12 = '-11.6dB'
BASS_EQ12 = [{'type': 'eq', 'bands': ['hp cutoff=24', 'peak cutoff=37 q=2.8 gain=7.0dB', 'peak cutoff=45 q=2.2 gain=-12.2dB', 'peak cutoff=61 q=1.8 gain=7.2dB', 'peak cutoff=114 q=2.4 gain=-4.0dB', 'peak cutoff=148 q=1.2 gain=8.5dB']}]
KICK_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=37 q=2.2 gain=3.4dB', 'peak cutoff=45 q=2.2 gain=-3.4dB', 'peak cutoff=61 q=1.8 gain=4.6dB']}]
GTR_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=114 q=2.4 gain=-2.6dB', 'peak cutoff=152 q=1.1 gain=7.6dB', 'peak cutoff=1026 q=3.8 gain=3.8dB', 'peak cutoff=1404 q=3.2 gain=3.4dB']}]
LEAD_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.5 gain=-4.0dB', 'peak cutoff=880 q=1.4 gain=-5.8dB', 'peak cutoff=1026 q=3.5 gain=1.2dB', 'peak cutoff=1200 q=1.4 gain=-6.8dB', 'peak cutoff=3000 q=0.8 gain=-2.6dB']}]
LEAD2_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=1.4 gain=2.2dB', 'peak cutoff=468 q=1.5 gain=-3.6dB', 'peak cutoff=880 q=1.4 gain=-4.8dB', 'peak cutoff=1026 q=3.5 gain=1.0dB', 'peak cutoff=1200 q=1.4 gain=-5.8dB', 'peak cutoff=3000 q=0.8 gain=-2.2dB']}]
V11 = ('sub2', 'riff_var', 'mirror_lift', 'two_swells', 'tom_grid')   # v11's switches
WARM_FX11 = [{'type': 'eq', 'bands': ['peak cutoff=450 q=1.0 gain=-10.5dB', 'peak cutoff=880 q=0.85 gain=-15.5dB', 'peak cutoff=1200 q=1.1 gain=-5.5dB', 'peak cutoff=3000 q=0.65 gain=-4.5dB', 'lowshelf cutoff=280 gain=2.5dB']}]
WARM_GAIN11 = {'clean': '11.2dB', 'flute': '-6.5dB'}
RHODES_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=450 q=1.1 gain=-4.5dB', 'peak cutoff=3000 q=0.7 gain=-3.0dB']}]
RHODES_GAIN11 = '-12.5dB'
BASS_EQ11 = [{'type': 'eq', 'bands': ['hp cutoff=26', 'peak cutoff=38 q=2.2 gain=3.8dB', 'peak cutoff=44 q=2.0 gain=-8.0dB', 'peak cutoff=61 q=1.5 gain=4.8dB', 'peak cutoff=114 q=2.2 gain=-2.6dB', 'peak cutoff=156 q=1.0 gain=7.8dB']}]
KICK_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=38 q=1.6 gain=1.8dB', 'peak cutoff=61 q=1.5 gain=3.2dB']}]
GTR_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=114 q=2.2 gain=-1.6dB', 'peak cutoff=162 q=1.0 gain=6.8dB', 'peak cutoff=1026 q=2.8 gain=1.4dB', 'peak cutoff=1404 q=2.4 gain=1.4dB']}]
LEAD_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.3 gain=-2.8dB', 'peak cutoff=880 q=1.2 gain=-4.5dB', 'peak cutoff=1200 q=1.0 gain=-4.5dB', 'peak cutoff=3000 q=0.8 gain=-1.8dB']}]
LEAD2_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=1.4 gain=2.0dB', 'peak cutoff=468 q=1.3 gain=-2.4dB', 'peak cutoff=880 q=1.2 gain=-3.5dB', 'peak cutoff=1200 q=1.0 gain=-3.5dB', 'peak cutoff=3000 q=0.8 gain=-1.5dB']}]
V10 = ('sub3', 'deep_quiet', 'breath_seven', 'canon_turn', 'mirror_rhodes')   # v10's switches
WARM_FX10 = [{'type': 'eq', 'bands': ['peak cutoff=450 q=1.0 gain=-8.5dB', 'peak cutoff=880 q=0.85 gain=-14.5dB', 'peak cutoff=1200 q=1.1 gain=-5dB', 'lowshelf cutoff=280 gain=2.5dB']}]
WARM_GAIN10 = {'clean': '7.8dB', 'flute': '-8.6dB'}
RHODES_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=450 q=1.1 gain=-3dB']}]
RHODES_GAIN10 = '-13.6dB'
BASS_EQ10 = [{'type': 'eq', 'bands': ['hp cutoff=26', 'peak cutoff=38 q=2.2 gain=2.6dB', 'peak cutoff=44 q=2.0 gain=-7.2dB', 'peak cutoff=61 q=1.5 gain=2.4dB', 'peak cutoff=148 q=0.9 gain=5.4dB']}]
KICK_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=38 q=1.6 gain=0.8dB', 'peak cutoff=61 q=1.5 gain=1.6dB']}]
GTR_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=156 q=0.9 gain=4.2dB']}]
LEAD_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.3 gain=-2dB', 'peak cutoff=880 q=1.2 gain=-4dB', 'peak cutoff=1200 q=1.0 gain=-4dB']}]
LEAD2_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=1.3 gain=-1.8dB', 'peak cutoff=880 q=1.2 gain=-3dB', 'peak cutoff=1200 q=1.0 gain=-3dB']}]
V9 = ('pedal_soft', 'sub4', 'back_shape', 'mirror_canon', 'canon_end')   # v9's switches
WARM_FX9 = [{'type': 'eq', 'bands': ['peak cutoff=465 q=1.1 gain=-4.5dB', 'peak cutoff=880 q=0.85 gain=-13dB', 'peak cutoff=1200 q=1.1 gain=-4dB', 'lowshelf cutoff=300 gain=2.5dB']}]
WARM_GAIN9 = {'clean': '5.7dB', 'flute': '-10dB'}
BASS_EQ9 = [{'type': 'eq', 'bands': ['hp cutoff=28', 'peak cutoff=38 q=1.5 gain=1.5dB', 'peak cutoff=44 q=1.8 gain=-2.5dB', 'peak cutoff=145 q=0.85 gain=4.5dB']}]
KICK_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=38 q=1.3 gain=2.5dB']}]
GTR_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=145 q=0.9 gain=2.2dB']}]
LEAD_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=880 q=1.2 gain=-3.5dB', 'peak cutoff=1200 q=1.0 gain=-3.5dB']}]
LEAD2_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=880 q=1.2 gain=-2.5dB', 'peak cutoff=1200 q=1.0 gain=-2.5dB']}]
V8 = ('ground', 'stereo5', 'bal_clean', 'sub_warm', 'leg_back')   # v8's switches
BASS_EQ8 = [{'type': 'eq', 'bands': ['hp cutoff=38', 'peak cutoff=140 q=0.9 gain=2dB']}]
LEAD_EQ8 = [{'type': 'eq', 'bands': ['peak cutoff=880 q=1.2 gain=-2dB', 'peak cutoff=1200 q=1.0 gain=-2dB']}]
WARM_GAIN8 = {'clean': '3.1dB', 'flute': '-11.5dB'}
V7 = ('triad', 'basshp', 'cut788', 'voice3', 'room')   # v7's switches
BASS_EQ = [{'type': 'eq', 'bands': ['hp cutoff=44', 'peak cutoff=140 q=0.9 gain=2dB']}]
WARM_FX7 = [{'type': 'eq', 'bands': ['peak cutoff=880 q=0.85 gain=-12dB', 'lowshelf cutoff=350 gain=2.5dB']}]
LEAD_EQ7 = [{'type': 'eq', 'bands': ['peak cutoff=880 q=1.2 gain=-2dB']}]
WARM_GAIN7 = {'clean': '2.5dB', 'flute': '-11.5dB'}
VOICE3_UP = 6.0                                # dB clean2 (Rhodes) lifts during a round at two beats only
V6 = ('djent', 'arrive', 'clear', 'pulse', 'warm')   # v6's switches
WARM_FX = [{'type': 'eq', 'bands': ['peak cutoff=950 q=0.75 gain=-7dB', 'lowshelf cutoff=350 gain=2.5dB']}]
WARM_GAIN = {'clean': '2dB', 'flute': '-12dB'}   # makeup gain matched by bench (warm-bench.txt: clean +2dB = -40.1 dBFS, matching v5 clean -40.1)
V5 = ('colour', 'triple', 'shape', 'dry')      # v5's switches
RHODES_GAIN = '-15dB'                          # clean2 with colour on (matches m8-clean at -2 dB within 0.1 dB, benched alone)
DRY_GAIN = '-6dB'                              # lead2 with dry on (matches lead-tape at -5 dB within 0.1 dB, benched alone)
DRY_FX = ' fx.4.mix=0 fx.6.mix=0.06 fx.3.bands.0.gain=-3dB fx.3.bands.1.gain=3dB'
V4 = ('third', 'tune', 'top')                  # v4's switches
THIRD = 6                                      # the round at the bar: the bar (from nought) at which the bass comes in as the third voice
SOFT = 8                                       # dB the bass stands down there (a lane): as first written it came in 10 dB over the two guitars
STRINGS = ('lead', 'lead2', 'clean', 'clean2') # the plucked ones that carry the tune
MIRROR = tuple(tuple(4 - d for d in bar) for bar in HOOK)   # THE FIVE ARE THEIR OWN MIRROR IMAGE about G sharp, the middle of their five fifths (F# C# G# D# A#):
assert sorted((10 - p) % 12 for p in PENT) == sorted(PENT)  # every interval of the hook turned over exactly, and still on the five. BEAT is its own reverse.
BACK = 8                                       # bars of the way back
NEAR = 0.75                                    # beats: three sixteenths, the round's distance in five again
KIT = ('kick', 'snare', 'metal', 'toms')
OVER, LAST = 8, 8                              # upside down: bars before the hook is sung over its mirror; five again: the last bars, where the second lead has the mirror


def form():
    f = [('three to two to one', b, k) if k == 'tempo' and ON['deep'] else (t, b, k) for t, b, k in FORM]
    if ON['mirror']:
        f.insert(5, ('the tune upside down', 16, 'mirror'))
    if ON['back']:
        f.insert([k for _, _, k in f].index('five'), ('the way back', BACK, 'back'))
    return f
NAMES = 'C C# D D# E F F# G G# A A# B'.split()
GAIN = {'left': '-2dB', 'right': '-2dB', 'bass': '-1dB', 'kick': '1dB', 'snare': '2dB', 'metal': '1dB', 'toms': '0dB', 'clean': '-2dB', 'clean2': '-2dB', 'flute': '-15dB', 'lead': '-5dB', 'lead2': '-5dB'}


def name(midi):
    return f'{NAMES[midi % 12]}{midi // 12 - 1}'


def pit(d, six=False):
    """A degree of the five as semitones over D sharp; with `six`, the C sharp is lowered to B (the sixth fifth)."""
    return (SIXTH if six and d % 5 == 4 else PENT[d % 5]) + 12 * (d // 5)


def build():
    T = {k: [] for k in GAIN}
    def note(tr, at, length, pitch, vel=0.9, **more):               # at and length in beats
        T[tr].append({'at': round(at, 4), 'len': round(length, 4), 'pitch': pitch if isinstance(pitch, str) else name(pitch), 'vel': vel, **more})
    def voice(tr, start, end, base, speed=1.0, vel=0.85, six=False, hold=False, tune=HOOK, leg=0.94):
        """The hook from beat `start`, round and round, until beat `end`; `speed` stretches every note."""
        at, k = start, 0
        while at < end - 1e-9:
            for d, dur in zip(tune[k % 4], BEAT):
                if at < end - 1e-9:
                    note(tr, at, min(dur * speed * leg, end - at) if leg > 1 else min(dur * speed, end - at) * leg, base + pit(d, six), vel)
                at += dur * speed
            k += 1
        if hold:
            T[tr][-1]['len'] = 4.0
    def slow(b, tune=HOOK):
        """The tune one note to a bar: the root under bar b of a section."""
        return pit(tune[(b % 24) // 6][(b % 24) % 6]) % 12
    def chord(r):
        """A root and its fifth and octave; on A sharp the fifth would be the seventh fifth (F), so the fourth instead."""
        return (ROOT + r, ROOT + r + (5 if r == 7 else 7), ROOT + r + 12)
    bar0 = 0
    second = 51 if ON['apart'] else 63                              # the second lead's octave where the two are meant to be told apart
    c2base = 51 if ON['colour'] else 63                             # the second quiet voice's octave: an octave under clean when it is Rhodes
    for title, bars, kind in form():
        s0, s1 = bar0 * BEATS, (bar0 + bars) * BEATS
        six = kind in ('six', 'seven')
        # ---- the voices
        if kind == 'one':
            voice('clean', s0, s1, 63)
        if kind == 'bar':
            if ON['canon_breathe']:
                vb1, vb2 = (0.56, 0.62) if ON['two_chamber'] else (0.68, 0.76)
                voice('clean', s0, s0 + 8 * BEATS, 63, vel=vb1)
                voice('clean', s0 + 8 * BEATS, s1, 63, vel=vb2)
                voice('clean2', s0 + BEATS, s0 + 8 * BEATS, c2base, vel=vb1)
                voice('clean2', s0 + 8 * BEATS, s1, c2base, vel=vb2)
            else:
                voice('clean', s0, s1, 63)
                voice('clean2', s0 + BEATS, s1, c2base)
            if ON['third']:                                         # the third voice: the bass, another bar behind
                voice('bass', s0 + THIRD * BEATS, s1, ROOT, vel=0.68 if ON['canon_breathe'] else 0.8)
            if ON['canon_weave18']:                                 # odd-bar airy flute fifth halo & soft off-grid tom across bar bars 9-16 (three.py clean/clean2/bass untouched, clash.py 0!)
                for bb in range(8, bars):
                    if bb % 2 == 1:
                        cw_d = PENT[bb % 5]
                        cw_p = 75 + cw_d
                        note('flute', s0 + bb * BEATS + 1.5, 1.8, f'{name(cw_p)},{name(cw_p + (5 if cw_d == 7 else 7))}', 0.56)
                        if bb != bars - 1:
                            note('toms', s0 + bb * BEATS + 2.25, 0.26, 't1', 0.46)
                            note('toms', s0 + bb * BEATS + 3.75, 0.26, 't2', 0.44)
                            cw_p2 = 75 + PENT[(bb + 2) % 5]
                            note('flute', s0 + bb * BEATS + 3.25, 1.35, f'{name(cw_p2)},{name(cw_p2 + (5 if PENT[(bb + 2) % 5] == 7 else 7))}', 0.52)
        if kind == 'two':
            voice('lead', s0, s1, 63)
            voice('lead2', s0 + (4 * BEATS if ON['two_color'] else 0) + 2, s1, second)
            if ON['triple']:                                        # the third voice: the bass, two beats behind lead2 (after one opening low root)
                note('bass', s0, 3.8, ROOT + slow(0) - 12, 0.9)
                voice('bass', s0 + 4, s1, ROOT - 12, vel=0.9)
                if ON['clear']:                                     # Rhodes doubles the bass's third voice in D#3..D#4
                    voice('clean2', s0 + 4, s1, ROOT + 12, vel=0.8)
            if ON['two_color'] and not ON['triad_snap']:            # odd-bar staccato flute pentatonic chimes (sec 2 ONLY; clash.py 0)
                for b2 in range(bars):
                    if b2 % 2 == 1:
                        for idx2, q2 in enumerate((0.75, 2.25, 3.75)):
                            note('flute', s0 + b2 * BEATS + q2, 0.45, 75 + PENT[(b2 + idx2) % 5], 0.62)
            if ON['two_arc'] and not ON['triad_snap']:              # 4-bar alternating clean/tom 3-sixteenth answers in two (clash.py 0)
                for b2 in range(bars):
                    if b2 % 4 == 1:
                        for idx2, q2 in enumerate((0.75, 2.25, 3.75)):
                            note('clean', s0 + b2 * BEATS + q2, 0.48, 75 + PENT[(b2 + idx2 * 2) % 5], 0.62)
                    elif b2 % 4 == 2 and b2 >= 6:
                        p_u = c2base + 12 + PENT[(b2 + 1) % 5]
                        note('clean2', s0 + b2 * BEATS + 2.25, 0.72, f'{name(p_u)},{name(p_u + (5 if PENT[(b2 + 1) % 5] == 7 else 7))}', 0.62)
                    elif b2 % 4 == 3 and b2 != bars - 1 and b2 != 7:
                        for q2, pc2 in ((2.25, 't1'), (3.75, 'ft')):
                            note('toms', s0 + b2 * BEATS + q2, 0.28, pc2, 0.72)
        if kind == 'tempo':
            if ON['deep_shelf']:
                c0_s = s0 + CYCLE * BEATS
                v_q1 = 0.20 if (ON['canon_breathe'] and ON['two_chamber']) else (0.36 if ON['canon_breathe'] else 0.48)
                voice('clean', s0, c0_s, 51, vel=(0.015 if ON['five_breath'] else v_q1))
                voice('clean', c0_s, s1, 51, vel=0.88)
                voice('flute', s0, c0_s, 63, speed=1.5, vel=(0.06 if ON['five_breath'] else v_q1), leg=(1.10 if ON['five_breath'] else 0.94))
                voice('flute', c0_s, s1, 63, speed=1.5, vel=0.88)
            else:
                voice('clean', s0, s1, 51, vel=0.8)
                voice('flute', s0, s1, 63, speed=1.5, vel=0.8)      # three notes of this to two of that... two of this to three of that
            if ON['ground']:                                        # soft held D# bass pedal grounds bars 1-12 (deep_quiet drops to D#1 38.9 Hz sub-floor!)
                for bp in range(0, CYCLE, 4):
                    note('bass', s0 + bp * BEATS, 4 * BEATS - 0.2, ROOT - 12 if ON['deep_quiet'] else ROOT, 0.62)
            if ON['deep']:                                          # the second time round: one of the bass's to their three and two
                c0 = s0 + CYCLE * BEATS
                voice('bass', c0, s1, ROOT, speed=3.0, vel=0.85)
                if ON['deep_drop']:
                    note('metal', c0, 4.5, 'c', 0.64)
                tv = ((('metal', 'rd', 1.0, 0.26), ('snare', 'ss', 1.5, 0.46), ('kick', 'k', 3.0, 0.82)) if ON['offgrid_rim24'] else (('metal', 'rd', 1.0, 0.26), ('snare', 'ss', 1.5, 0.84), ('kick', 'k', 3.0, 0.82))) if (ON['deep_quiet'] and ON['deep_drop'] and ON['pulse_lock']) else (('metal', 'rd', 1.0, 0.48), ('snare', 'ss', 1.5, 0.68), ('kick', 'k', 3.0, 0.82)) if (ON['deep_quiet'] and ON['deep_drop']) else (('metal', 'rd', 1.0, 0.42), ('snare', 'ss', 1.5, 0.56), ('kick', 'k', 3.0, 0.68)) if ON['deep_quiet'] else (('metal', 'rd', 1.0, 0.5), ('snare', 'ss', 1.5, 0.7), ('kick', 'k', 3.0, 0.85))
                for tr, piece, speed, vel in tv:   # the ride on the clean guitar's notes, a stick on the flute's, a kick on the bass's
                    t = s0
                    while t < s1 - 1e-9:
                        for dur in BEAT:
                            if c0 - 1e-9 <= t < s1 - 1e-9:
                                note(tr, t, 0.25, piece, vel)
                            t += dur * speed
                if ON['tempo_arc17']:                               # sparse-even / shimmering-odd Rhodes fifth chimes & soft ft breath across bars 13-24 (clash.py 0, two.py/three.py untouched!)
                    for bt in range(CYCLE, bars):
                        if bt % 2 == 1:
                            pt_a = c2base + 12 + PENT[(bt // 2) % 5]
                            pt_q = pt_a + (5 if PENT[(bt // 2) % 5] == 7 else 7)
                            note('clean2', s0 + bt * BEATS + 0.75, 0.72, f'{name(pt_a)},{name(pt_q)}', 0.62)
                            pt_b = c2base + 12 + PENT[(bt // 2 + 2) % 5]
                            pt_r = pt_b + (5 if PENT[(bt // 2 + 2) % 5] == 7 else 7)
                            note('clean2', s0 + bt * BEATS + 3.0, 0.68, f'{name(pt_b)},{name(pt_r)}', 0.56)
                            if bt != bars - 1:
                                note('toms', s0 + bt * BEATS + 4.25, 0.28, 'ft', 0.58)
                            if ON['two_shimmer19']:
                                pc_t19 = 75 + PENT[(bt // 2 + 1) % 5]
                                note('flute', s0 + bt * BEATS + 2.25, 0.45, f'{name(pc_t19)},{name(pc_t19 + (5 if PENT[(bt // 2 + 1) % 5] == 7 else 7))}', 0.52)
                if ON['offgrid_rim24']:
                    t_og = c0
                    while t_og < s1 - 1e-9:
                        note('snare', t_og, 0.18, 'ss', 0.56)
                        if t_og + 2.25 < s1 - 1e-9:
                            note('snare', t_og + 2.25, 0.18, 'ss', 0.72)
                        t_og += 3.75
        if kind == 'back':                                          # the bass alone has the five again
            voice('bass', s0, s1, ROOT, vel=0.9, leg=(1.55 if ON['back_prism'] else 1.35) if ON['leg_back'] else 0.94)
        if kind == 'six':
            voice('lead', s0, s1, 63, six=True)
            voice('lead2', s0 + BEATS, s1, 63, six=True)
            if ON['five_breath']:                                   # eerie high B-D# sixth-fifth flute colour across six bars 1-8 (separates sec 5 from sec 2; six allows B!)
                for b6 in range(0, HALF, 2):
                    note('flute', s0 + b6 * BEATS, 2 * BEATS - 0.35, f'{name(ROOT + SIXTH + 24)},{name(ROOT + 36)}', 0.62)
        if kind == 'seven':                                         # one voice keeps its C sharp, the other has the B: all seven notes
            voice('lead', s0 + STOP * BEATS, s1, 63)
            voice('lead2', s0 + STOP * BEATS + 2, s1, 63, six=True)
        if kind == 'five':                                          # first the round alone, as it was at the start; then everything
            voice('clean', s0, s0 + ALONE * BEATS, 63)
            voice('clean2', s0 + BEATS, s0 + ALONE * BEATS, c2base)
            voice('lead', s0 + ALONE * BEATS, s1, 63)
            gap = NEAR if ON['near'] else BEATS                     # the second voice's distance: a bar (v1), or three sixteenths
            if ON['mirror']:                                        # the round, and then the tune and its mirror at no distance at all
                voice('lead2', s0 + ALONE * BEATS + gap, s1 - LAST * BEATS, second)
                voice('lead2', s1 - LAST * BEATS, s1, second, tune=MIRROR)
                if ON['canon_end']:                                 # all voices unite across the final 8-bar mirror climax
                    voice('clean', s1 - LAST * BEATS, s1, 75, vel=0.62)
                    voice('flute', s1 - LAST * BEATS, s1, 63, vel=0.60, tune=MIRROR)
            else:
                voice('lead2', s0 + ALONE * BEATS + gap, s1, second)
            if ON['two_arc']:                                       # high flute 3-sixteenth pentatonic shimmer across five again bars 5-16 (clash.py 0)
                for b5 in range(ALONE, bars - LAST):
                    if b5 % 2 == 0:
                        for idx5, q5 in enumerate((0.75, 2.25, 3.75)):
                            note('flute', s0 + b5 * BEATS + q5, 0.42, 75 + PENT[(b5 + idx5) % 5], 0.56)
        if kind == 'mirror':                                        # the hook, right way up, over its own reflection
            voice('lead', s0 + OVER * BEATS, s1, 63)
            if ON['mirror_canon']:                                  # lead2 enters a bar late singing MIRROR against lead's upright HOOK
                voice('lead2', s0 + (OVER + 1) * BEATS, s1, second, tune=MIRROR)
            if ON['mirror_rhodes']:                                 # Rhodes softly shadows MIRROR across bars 13-16
                voice('clean2', s0 + (OVER + 4) * BEATS, s1, c2base, vel=0.65, tune=MIRROR)
            if ON['mirror_lift']:                                   # high flute doubles upright HOOK an octave up across bars 13-16 (4-octave upright-vs-mirror canon!)
                voice('flute', s0 + (OVER + 4) * BEATS, s1, 75, vel=0.58)
            if ON['mirror_prism17']:                                # 4-bar breathing timbral wave across upside down: bars 5-8 high flute fifth breath, bars 9-12 odd-bar clean chimes (clash.py 0!)
                for bm in range(4, OVER):
                    if bm % 2 == 1:
                        pm_f = 75 + PENT[bm % 5]
                        note('flute', s0 + bm * BEATS + 1.5, 1.8, f'{name(pm_f)},{name(pm_f + (5 if PENT[bm % 5] == 7 else 7))}', 0.58)
                for bm in range(OVER, OVER + 4):
                    if bm % 2 == 1:
                        for im, qm in enumerate((0.75, 3.0)):
                            pm_c = 75 + PENT[(bm + im) % 5]
                            note('clean', s0 + bm * BEATS + qm, 0.65, f'{name(pm_c)},{name(pm_c + (5 if PENT[(bm + im) % 5] == 7 else 7))}', 0.64)
        if kind == 'end':
            voice('clean', s0, s1, 63, hold=True)
            voice('clean2', s0 + 4 * BEATS, s1, c2base, hold=True)   # the second voice comes in at no distance at all
        if ON['triad'] and kind in ('riff', 'two', 'mirror', 'six', 'seven', 'five'):
            # TRUE 4:3 SPEED CANON: step = 0.75 beat (3 sixteenths; 20 steps = 4 cycles of 5 steps = 3 bars of 5/4 = 15 beats)
            b_start = STOP if kind == 'seven' else ALONE if kind == 'five' else 0
            t0 = s0 + b_start * BEATS
            n_steps = int((s1 - t0) / 0.75 + 1e-9)
            tune_k = MIRROR if kind == 'mirror' else HOOK
            for st in range(n_steps):
                q = t0 + st * 0.75
                bar_i = int((q - s0 + 1e-9) // BEATS)
                if ON['breath_seven'] and kind == 'six' and q >= s1 - 2.0 - 1e-9:
                    continue                                        # 2-beat breath at the end of six bar 16 leaving the bare tom fill into seven
                cyc, pos = divmod(st, 5)                            # 5 steps of 2/3 beat = 10/3 beats (one 3:2 riff bar!)
                r_c = slow(bar_i, tune_k)
                # ---- heavy guitars in 4:3 speed canon
                if kind in ('riff', 'mirror', 'five') or (kind == 'six' and bar_i >= HALF):
                    d = tune_k[cyc % 4][pos]
                    p = ROOT + pit(d, six)
                    st_near = ON['stereo5'] and ON['near'] and kind == 'five' and bar_i >= ALONE and (bar_i < bars - LAST or not ON['mirror'])
                    stop_five = s1 - LAST * BEATS if ON['mirror'] else s1
                    ped_off = (0, 3, 5, SIXTH if six else 10)[cyc % 4] if ON['harm_turn'] else 0
                    g_sc = ((0.60, 0.86, 0.99, 0.70)[cyc % 4] if (ON['riff_dark'] and kind == 'riff') else (0.78, 0.89, 0.99, 0.91)[cyc % 4]) if ON['canon_breathe'] else 0.95
                    for side in ('left', 'right'):
                        qs = q + NEAR if st_near and side == 'right' else q          # stereo5: right guitar chases left by one 0.75-beat step!
                        if st_near and side == 'right' and qs >= stop_five - 1e-9:
                            continue
                        if pos in (0, 2, 3):
                            hi_c = (ON['riff_var'] and cyc % 4 == 2) or (ON['seven_arc'] and kind == 'five' and side == 'right' and bar_i >= bars - LAST and cyc % 2 == 0) or (ON['riff_phrase'] and ((cyc % 4 == 1 and side == 'right') or (cyc % 4 == 3 and side == 'left')))
                            if ON['bar_weave17'] and kind in ('riff', 'mirror', 'six', 'five'):
                                hi_c = (cyc % 2 == 1) if (ON['cycle_weave20'] and kind in ('mirror', 'five')) else ((bar_i % 2 == 1) if ((ON['mirror_body19'] and kind == 'mirror') or (ON['five_drive19'] and kind == 'five')) else (cyc % 2 == 1))
                            po = p + 12 if hi_c else p
                            if ON['bar_weave17'] and kind in ('riff', 'mirror', 'six', 'five') and cyc % 4 != 0:
                                po = ROOT + ped_off + (12 if hi_c else 0)
                            elif ON['harm_turn'] and cyc % 4 != 0 and pos == 2:
                                po = ROOT + ped_off + (12 if hi_c else 0)
                            pm_g = (0.48 if hi_c else 0.62) if (ON['riff_dark'] and kind == 'riff') else (0.05 if hi_c else ((0.34 if cyc % 4 == 0 else 0.14) if ON['canon_breathe'] else (0.24 if (ON['riff_phrase'] and cyc % 4 == 0) else 0.15)))
                            if ON['bar_weave17'] and kind in ('riff', 'mirror', 'six', 'five'):
                                pm_g = ((0.86 if cyc % 2 == 0 else 0.02) if ON['rms_sculpt21'] else (0.82 if cyc % 2 == 0 else 0.03)) if ((ON['cycle_weave20'] and kind in ('mirror', 'five')) or (ON['riff_weave20'] and kind in ('riff', 'six'))) else ((0.76 if bar_i % 2 == 0 else 0.05) if ((ON['mirror_body19'] and kind == 'mirror') or (ON['five_drive19'] and kind == 'five')) else (0.68 if cyc % 2 == 0 else 0.05))
                            if ON['mirror_prism17'] and kind == 'mirror' and bar_i < 4: pm_g = min(0.78, round(pm_g + 0.14, 2))
                            gv_f = round(g_sc * (0.68 if (ON['offgrid_rim24'] and st_near and side == 'right' and pos == 3) else (0.72 if (ON['offgrid14'] and st_near and side == 'right' and pos == 2) else 1.0)), 3) if (ON['canon_breathe'] or (ON['offgrid14'] and st_near and side == 'right' and pos == 2) or (ON['offgrid_rim24'] and st_near and side == 'right' and pos == 3)) else 0.95
                            if ON['bar_weave17'] and kind in ('riff', 'mirror', 'six', 'five'):
                                bw_s = ((((0.71 if cyc % 2 == 0 else 0.46) if ON['canon_air22'] else (0.73 if cyc % 2 == 0 else 0.47))) if ON['rms_sculpt21'] else (0.90 if cyc % 2 == 0 else 0.62)) if ((ON['cycle_weave20'] and kind in ('mirror', 'five')) or (ON['riff_weave20'] and kind in ('riff', 'six'))) else ((0.91 if bar_i % 2 == 0 else 0.70) if ((ON['mirror_body19'] and kind == 'mirror') or (ON['five_drive19'] and kind == 'five')) else ((0.99 if cyc % 2 == 0 else 0.72) if ((ON['six_prism18'] and kind == 'six') or (ON['five_spiral18'] and kind == 'five')) else (0.96 if cyc % 2 == 0 else 0.80)))
                                gv_f = min(0.99, round(gv_f * bw_s, 3))
                            if ON['mirror_prism17'] and kind == 'mirror' and bar_i < 4: gv_f = round(gv_f * (0.94 if ON['mirror_body19'] else 0.86), 3)
                            note(side, qs, 0.54 if hi_c else 0.5, f'{name(po)},{name(po + (5 if (po - ROOT) % 12 == 7 else 7))}', gv_f, expr={'pm': pm_g})
                        else:
                            base_m = 0.74 if (ON['riff_var'] and cyc % 4 == 2) else 0.84
                            if ON['offgrid14'] and st_near and side == 'right':
                                base_m *= 0.65
                            cv_m = round(base_m * (g_sc / 0.95), 3) if (ON['canon_breathe'] or (ON['offgrid14'] and st_near and side == 'right')) else base_m
                            if ON['canon_bloom'] and pos == 4 and cyc % 2 == 1:
                                cv_m = round(cv_m * 0.30, 3)
                            elif ON['triad_snap22'] and pos == 4 and cyc % 2 == 0:
                                cv_m = round(cv_m * 0.40, 3)
                            note(side, qs, 0.32, ROOT + ped_off, cv_m, expr={'pm': 0.85})
                    if ON['riff_phrase'] and not (ON['riff_dark'] and kind == 'riff') and cyc % 4 == 1 and pos in (0, 3):
                        note('clean', q, 0.52, 75 + pit(d, six), 0.62)
                        note('clean2', q, 0.52, c2base + pit(d, six), 0.64)
                if kind == 'seven':                                 # 4:3 tritone vs open fifth djent across 5-step cycles
                    if ON['harm_turn']:
                        s7_map = ([
                            (ROOT + SIXTH - 12, (ROOT + SIXTH - 12, ROOT + SEVENTH), ROOT, (ROOT, ROOT + 7)),
                            (ROOT + SEVENTH, (ROOT + SEVENTH, ROOT + SIXTH), ROOT + 3, (ROOT + 3, ROOT + SIXTH)),
                            (ROOT + 5, (ROOT + 5, ROOT + SEVENTH + 12), ROOT + SIXTH - 12, (ROOT + SIXTH - 12, ROOT + SEVENTH)),
                            (ROOT + 10, (ROOT + 10, ROOT + SEVENTH + 12), ROOT + SIXTH - 12, (ROOT + SIXTH - 12, ROOT + 3)),
                        ] if ON['seven_rift'] else [
                            (ROOT + SIXTH - 12, (ROOT + SIXTH - 12, ROOT + SEVENTH), ROOT, (ROOT, ROOT + 7)),
                            (ROOT + SEVENTH, (ROOT + SEVENTH, ROOT + SIXTH), ROOT + 3, (ROOT + 3, ROOT + 10)),
                            (ROOT + 5, (ROOT + 5, ROOT + 12), ROOT + SIXTH - 12, (ROOT + SIXTH - 12, ROOT + 3)),
                            (ROOT + 10, (ROOT + 10, ROOT + 17), ROOT + 7 - 12, (ROOT + 7 - 12, ROOT + SEVENTH)),
                        ])[cyc % 4]
                        low, dyad = (s7_map[0], s7_map[1]) if pos < 3 else (s7_map[2], s7_map[3])
                    else:
                        low, dyad = (ROOT + SIXTH - 12, (ROOT + SIXTH - 12, ROOT + SEVENTH)) if pos < 3 else (ROOT, (ROOT, ROOT + 7))
                    g7_v = ((0.70, 0.92, 0.99, 0.74)[cyc % 4] if ON['seven_rift'] else (0.80, 0.90, 0.99, 0.92)[cyc % 4]) if ON['canon_breathe'] else 0.95
                    if ON['bar_weave17']: g7_v = min(0.99, round(g7_v * (((((0.71 if cyc % 2 == 0 else 0.46) if ON['canon_air22'] else (0.73 if cyc % 2 == 0 else 0.47))) if ON['rms_sculpt21'] else (0.90 if cyc % 2 == 0 else 0.62)) if ON['seven_prism20'] else ((0.99 if cyc % 2 == 0 else 0.72) if ON['seven_crown18'] else (0.95 if cyc % 2 == 0 else 0.82))), 3))
                    for side in ('left', 'right'):
                        if pos in (0, 2, 3):
                            hi7 = (cyc % 2 == 1) if ON['bar_weave17'] else ((ON['seven_arc'] and side == 'right' and cyc % 4 == 2) or (ON['riff_phrase'] and side == 'left' and cyc % 4 == 1))
                            d_use = tuple(x + 12 for x in dyad) if hi7 else dyad
                            pm7 = (((0.86 if cyc % 2 == 0 else 0.02) if ON['rms_sculpt21'] else (0.82 if cyc % 2 == 0 else 0.03)) if ON['seven_prism20'] else (0.68 if cyc % 2 == 0 else 0.05)) if ON['bar_weave17'] else (0.05 if hi7 else (0.28 if (ON['canon_breathe'] and cyc % 4 == 0) else 0.1))
                            note(side, q, 0.54 if hi7 else 0.48, ','.join(name(x) for x in d_use), g7_v, expr={'pm': pm7})
                        else:
                            note(side, q, 0.32, low, round(0.84 * g7_v / 0.95, 3) if ON['canon_breathe'] else 0.84, expr={'pm': 0.85})
                            if ON['ground'] and pos == 4 and q + 0.375 < s1 - 1e-9 and (not ON['seven_prism20'] or cyc % 2 == 1):   # tight pickup gallop into each 5-step cycle in seven
                                note(side, q + 0.375, 0.24, low, 0.82, expr={'pm': 0.88})
                    if ON['riff_phrase'] and cyc % 4 == 3 and pos == 0:
                        note('clean2', q, 0.65, f'{name(ROOT + SIXTH)},{name(ROOT + SEVENTH + 12)}', 0.68)
                    if ON['seven_rift']:                            # triad-grid (0.75/2.25/3.75b OFF-GRID!) 4-shade eerie B-F tritone pulses (sec 6 ONLY; clash.py 0 outside six/seven!)
                        if pos == 0:
                            f7p = (f'{name(ROOT + SIXTH + 24)},{name(ROOT + SEVENTH + 36)}', f'{name(ROOT + SEVENTH + 24)},{name(ROOT + SIXTH + 24)}', f'{name(ROOT + SIXTH + 36)},{name(ROOT + SEVENTH + 36)}', f'{name(ROOT + SEVENTH + 36)},{name(ROOT + SIXTH + 24)}')[cyc % 4]
                            note('flute', q, 1.35, f7p, 0.78)
                        if pos in (0, 3) and cyc % 4 != 3:
                            c7p = ((ROOT + SIXTH + 24, ROOT + SEVENTH + 36, ROOT + SIXTH + 36), (ROOT + SEVENTH + 24, ROOT + SIXTH + 24, ROOT + SEVENTH + 36), (ROOT + SIXTH + 36, ROOT + SEVENTH + 24, ROOT + SIXTH + 24))[cyc % 4][0 if pos == 0 else (1 if pos == 1 else 2)]
                            note('clean', q, 0.48, c7p, 0.66)
                        if pos == 3 and cyc % 4 == 2:
                            note('clean2', q, 0.62, f'{name(ROOT + SIXTH + 12)},{name(ROOT + SEVENTH + 12)}', 0.68)
                # ---- bass in 3:2 speed (except in 'two', where triple's bass sings the 3rd canon voice!)
                if kind in ('riff', 'mirror', 'six', 'five') and ON['low']:
                    if ON['harm_turn'] and cyc % 4 != 0:
                        bp_o = (0, 3, 5, SIXTH if six else 10)[cyc % 4]
                        bp_lo = ROOT + bp_o - (24 if bp_o >= 8 else 12)
                        p_b = ROOT - 12 if pos == 4 else (bp_lo if pos in (0, 1) else (ROOT + bp_o + (5 if bp_o == 7 else 7) - 12 if pos == 3 else bp_lo))
                    else:
                        p_b = (ROOT + r_c if (ON['riff_var'] and cyc % 2 == 1) else ROOT + r_c - 12) if pos == 0 else (ROOT + r_c if pos == 3 else (ROOT + (5 if r_c == 7 else 7) if (ON['riff_phrase'] and cyc % 4 == 3 and pos in (1, 4)) else ROOT - 12))
                    bv_0 = ((0.73 if cyc % 2 == 0 else 0.54) if ON['rms_sculpt21'] else (0.90 if cyc % 2 == 0 else 0.66)) if ((ON['cycle_weave20'] and kind in ('mirror', 'five')) or (ON['riff_weave20'] and kind in ('riff', 'six'))) else ((0.91 if bar_i % 2 == 0 else 0.74) if ((ON['mirror_body19'] and kind == 'mirror') or (ON['five_drive19'] and kind == 'five')) else ((0.96 if cyc % 2 == 0 else 0.76) if ((ON['six_prism18'] and kind == 'six') or (ON['five_spiral18'] and kind == 'five')) else 0.92))
                    note('bass', q, 0.58, p_b, bv_0 if pos == 0 else (0.25 if (ON['canon_bloom'] and pos == 4 and cyc % 2 == 1) else (0.45 if (ON['offgrid_rim24'] and kind == 'five' and pos == 4 and cyc % 2 == 0) else 0.85)))
                if kind == 'seven':
                    if ON['harm_turn']:
                        b7_map = ([(ROOT + SIXTH - 24, ROOT - 12), (ROOT + SEVENTH - 12, ROOT + 3 - 12), (ROOT + 5 - 12, ROOT + SIXTH - 24), (ROOT + 10 - 24, ROOT + SEVENTH - 12)] if ON['seven_rift'] else [(ROOT + SIXTH - 24, ROOT - 12), (ROOT + SEVENTH - 12, ROOT + 3 - 12), (ROOT + 5 - 12, ROOT - 12), (ROOT + 10 - 24, ROOT - 12)])[cyc % 4]
                        p_b7 = b7_map[0] if pos < 3 else b7_map[1]
                    else:
                        p_b7 = ROOT + SIXTH - 24 if pos < 3 else ROOT - 12
                    bv_7 = ((0.73 if cyc % 2 == 0 else 0.54) if ON['rms_sculpt21'] else (0.90 if cyc % 2 == 0 else 0.66)) if ON['seven_prism20'] else ((0.96 if cyc % 2 == 0 else 0.76) if ON['seven_crown18'] else 0.92)
                    note('bass', q, 0.58, p_b7, bv_7 if pos in (0, 3) else (0.25 if (ON['canon_bloom'] and pos == 4 and cyc % 2 == 1) else 0.84))
                # ---- drums in 3:2 speed (snare on pos 2 & 4 in riff/six/five/seven, pos 1 & 3 in mirror, pos 3 in two & six-first-half!)
                if kind == 'six' and bar_i < HALF and ON['arrive']:
                    p3 = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if pos in ((0, 3) if ON['triad_snap'] else ((0, 1, 3) if ON['triad_sync'] else (0, 2, 4))):
                        note('kick', q + p3, 0.25, 'k', 0.95 if (ON['triad_snap'] and pos == 0) else 0.9)
                        note('metal', q + p3, 0.55, 'rd', (0.76 if ON['triad_snap'] else 0.66) if pos == 0 else (0.62 if ON['triad_snap'] else 0.54))
                    if pos in ((3,) if ON['triad_snap'] else ((2, 4) if ON['triad_sync'] else (3,))):
                        note('snare', q + p3, 0.25, 'ss', 0.88 if ON['triad_snap'] else (0.82 if pos != 2 else 0.68))
                    if ON['offgrid14'] and pos == 3:
                        note('toms', q, 0.22, 't1', 0.68)
                    if ON['triad_snap'] and pos == 0:
                        note('toms', q, 0.24, 'ft', 0.72)
                    if ON['six_sync'] and not ON['triad_snap']:
                        if pos == 1:
                            note('metal', q, 0.35, 'oh', 0.42)
                        if pos == 4 and cyc % 2 == 1:
                            note('snare', q, 0.2, 'ss', 0.54)
                            if q + 0.375 < s0 + HALF * BEATS - 1e-9:
                                note('kick', q + 0.375, 0.2, 'k', 0.78)
                elif kind == 'two':
                    p3 = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if pos in ((0, 3) if ON['triad_snap'] else ((0, 1, 3) if ON['offgrid14'] else ((0, 2, 3) if ON['triad_sync'] else (0, 2, 4)))):
                        note('kick', q + p3, 0.25, 'k', 0.95 if (ON['triad_snap'] and pos == 0) else 0.92)
                    if ON['offgrid14']:
                        if pos == 1 and not ON['triad_snap']:
                            note('snare', q, 0.25, 'ss', 0.72)
                        elif pos == 3:
                            note('snare', q + p3, 0.25, 's', 0.97)
                        pass
                    elif ON['triad_sync']:
                        if pos == 1:
                            note('snare', q, 0.25, 'ss', 0.68)
                        elif pos == 4:
                            note('snare', q, 0.25, 's', 0.97)
                    elif pos == 3:
                        note('snare', q + p3, 0.25, 's', 0.97)
                    if not ON['offgrid14'] or pos in ((0, 3) if ON['triad_snap'] else (0, 1, 3)):
                        rd_v2 = (0.78 if ON['triad_snap'] else (0.74 if ON['offgrid14'] else 0.72)) if pos == 0 else ((0.64 if ON['triad_snap'] else 0.54) if ON['two_arc'] else 0.62)
                        if ON['canon_weave18'] and cyc % 2 == 0 and pos == 3: rd_v2 = round(rd_v2 * 0.56, 3)
                        note('metal', q + p3, 0.6, 'rd', rd_v2)
                    if ON['triad_snap']:                            # triad-grid (pos 0/1/3 = 0.75/2.25/3.75b OFF-GRID!) every-cycle drum punch + 4-cycle chamber answers in two (clash.py 0)
                        if pos == 0:
                            note('toms', q, 0.24, 't1', 0.68)
                        if ON['two_color'] and pos in (0, 3) and cyc % 4 in (1, 3):
                            note('flute', q, 0.45, 75 + PENT[(cyc + pos) % 5], 0.48 if ON['two_chamber'] else 0.62)
                        if ON['two_arc'] and pos in (0, 3) and cyc % 4 in (0, 2):
                            note('clean', q, 0.48, 75 + PENT[(cyc + pos * 2) % 5], 0.50 if ON['two_chamber'] else 0.62)
                elif kind == 'mirror':
                    p3 = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if pos in ((0, 2, 3) if ON['triad_snap'] else ((0, 1, 3) if ON['triad_sync'] else (0, 2, 4))):
                        note('kick', q + p3, 0.25, 'k', (0.87 if ON['offgrid_rim24'] else ((((0.84 if cyc % 2 == 1 else (0.64 if (ON['triad_pocket23'] and cyc % 4 == 0) else 0.78)) if ON['triad_pocket23'] else (0.84 if cyc % 2 == 1 else 0.78)) if ON['triad_snap22'] else 0.84) if ON['rms_sculpt21'] else 0.98)) if (ON['triad_snap'] and pos == 0) else ((0.56 if pos == 2 else 0.85) if ON['offgrid_rim24'] else (((0.82 if cyc % 2 == 1 else 0.76) if ON['triad_snap22'] else 0.82) if ON['rms_sculpt21'] else 0.95)))

                    if pos in ((3,) if ON['triad_snap'] else ((2, 4) if ON['triad_sync'] else (1, 3))):
                        note('snare', q + p3, 0.25, 's', ((0.87 if ON['offgrid_rim24'] else ((0.85 if cyc % 2 == 1 else 0.79) if ON['triad_snap22'] else 0.85)) if ON['rms_sculpt21'] else 0.98) if ON['triad_snap'] else 0.95)
                    if not ON['triad_snap'] or pos in (0, 1, 2, 3):
                        mv_m = (0.82 if ON['triad_snap'] else 0.68) if pos == 0 else ((0.70 if pos == 3 else 0.54) if ON['triad_snap'] else 0.58)
                        if ON['canon_bloom'] and cyc % 2 == 0 and pos in (1, 2): mv_m = round(mv_m * 0.52, 3)
                        note('metal', q + p3, 0.55, 'rd', mv_m)
                    if ON['mirror_lift'] and not ON['triad_snap'] and pos == 4 and cyc % 2 == 1:
                        note('metal', q, 0.35, 'oh', 0.40)
                    if ON['triad_snap']:                            # every-cycle 0.75/1.50/2.25/3.75b lock in mirror!
                        if pos == 0:
                            note('toms', q, 0.24, 't1', 0.50 if (ON['triad_pocket23'] and cyc % 4 == 0) else 0.72)

                elif kind == 'seven':
                    p3 = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if pos in ((0, 2, 3) if ON['triad_snap'] else ((0, 1, 3) if ON['offgrid14'] else (0, 2, 3))):
                        note('kick', q + p3, 0.25, 'k', (0.87 if ON['offgrid_rim24'] else ((((0.84 if cyc % 2 == 1 else (0.64 if (ON['triad_pocket23'] and cyc % 4 == 0) else 0.78)) if ON['triad_pocket23'] else (0.84 if cyc % 2 == 1 else 0.78)) if ON['triad_snap22'] else 0.84) if ON['rms_sculpt21'] else 0.98)) if (ON['triad_snap'] and pos == 0) else ((0.56 if pos == 2 else 0.85) if ON['offgrid_rim24'] else (((0.82 if cyc % 2 == 1 else 0.76) if ON['triad_snap22'] else 0.82) if ON['rms_sculpt21'] else 0.95)))

                    if pos in ((3,) if ON['triad_snap'] else ((2, 3) if ON['offgrid14'] else (1, 4))):
                        note('snare', q + p3, 0.25, 's', ((0.87 if ON['offgrid_rim24'] else ((0.85 if cyc % 2 == 1 else 0.79) if ON['triad_snap22'] else 0.85)) if ON['rms_sculpt21'] else 0.98) if ON['triad_snap'] else 0.97)
                    if pos == 0:
                        note('metal', q, 1.2, 'x', 0.74 if ON['triad_snap'] else 0.68)
                    if not ON['triad_snap'] or pos in (0, 1, 2, 3):
                        mv_7 = (0.78 if pos == 0 else (0.70 if pos == 3 else 0.54)) if ON['triad_snap'] else 0.64
                        if ON['canon_bloom'] and cyc % 2 == 0 and pos in (1, 2): mv_7 = round(mv_7 * 0.52, 3)
                        if ON['bar_weave17'] and cyc % 2 == 0 and pos in (1, 2): mv_7 = round(mv_7 * 0.58, 3)
                        note('metal', q + p3, 0.4, 'h', mv_7)
                    if ON['triad_snap']:                            # every-cycle 0.75/1.50/2.25/3.75b lock in seven!
                        if pos == 0:
                            note('toms', q, 0.24, 'ft', 0.50 if (ON['triad_pocket23'] and cyc % 4 == 0) else 0.72)

                    if ON['six_sync']:
                        if not ON['triad_snap'] and pos == 4 and q + 0.375 < s1 - 1e-9:
                            note('kick', q + 0.375, 0.2, 'k', 0.80)
                        if pos == 2 and cyc % 2 == 1:
                            note('metal', q, 0.35, 'oh', 0.44)
                    if ON['seven_arc'] and cyc % 4 == 3:
                        if pos == 3:
                            note('snare', q, 0.2, 's', 0.50)
                        elif pos == 0:
                            note('toms', q, 0.25, 'ft', 0.78)
                else:                                               # riff, six second half, five
                    p3 = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if pos in ((0, 2, 3) if ON['triad_snap'] else ((0, 1, 3) if ON['offgrid14'] else (0, 2, 3))):
                        note('kick', q + p3, 0.25, 'k', (0.87 if ON['offgrid_rim24'] else ((((0.84 if cyc % 2 == 1 else (0.64 if (ON['triad_pocket23'] and cyc % 4 == 0) else 0.78)) if ON['triad_pocket23'] else (0.84 if cyc % 2 == 1 else 0.78)) if ON['triad_snap22'] else 0.84) if ON['rms_sculpt21'] else 0.98)) if (ON['triad_snap'] and pos == 0) else ((0.56 if pos == 2 else 0.85) if ON['offgrid_rim24'] else (((0.82 if cyc % 2 == 1 else 0.76) if ON['triad_snap22'] else 0.82) if ON['rms_sculpt21'] else 0.95)))

                    if pos in ((3,) if ON['triad_snap'] else (((1, 3) if kind == 'five' else (1, 4)) if ON['offgrid14'] else (1, 4))):
                        note('snare', q + p3, 0.25, 's', ((0.87 if ON['offgrid_rim24'] else ((0.85 if cyc % 2 == 1 else 0.79) if ON['triad_snap22'] else 0.85)) if ON['rms_sculpt21'] else 0.98) if ON['triad_snap'] else 0.95)
                    if (not ON['triad_snap'] and not (ON['offgrid14'] and kind == 'five' and pos == 4)) or (ON['triad_snap'] and pos in (0, 1, 2, 3)):
                        mv_h = (0.84 if ON['triad_snap'] else 0.78) if (ON['offgrid14'] and pos == 0) else (0.7 if pos == 0 else ((0.74 if pos == 3 else 0.54) if (ON['triad_snap'] and ON['offgrid14'] and pos in (1, 3)) else (0.64 if (ON['offgrid14'] and pos in (1, 3)) else ((0.54 if ON['triad_snap'] else 0.48) if ON['offgrid14'] else 0.58))))
                        if ON['canon_bloom'] and cyc % 2 == 0 and pos in (1, 2): mv_h = round(mv_h * 0.52, 3)
                        if ON['bar_weave17'] and cyc % 2 == 0 and pos in (1, 2): mv_h = round(mv_h * 0.58, 3)
                        note('metal', q + p3, 0.45, 'h' if kind != 'five' else 'rd', mv_h)
                    if ON['offgrid14'] and pos == 0 and kind == 'five':
                        note('toms', q, 0.22, 't1', 0.70)
                    if ON['canon_turn'] and not (ON['riff_dark'] and kind == 'riff') and pos == 2 and cyc % 2 == 1 and kind in ('riff', 'five'):
                        note('metal', q, 0.35, 'oh', 0.36)
                    if ON['canon_turn'] and not (ON['riff_dark'] and kind == 'riff') and pos == 0 and cyc % 4 == 3 and kind in ('riff', 'six', 'five'):
                        note('metal', q, 1.5, 'x', 0.56)
                    if ON['triad_snap']:                            # every-cycle 0.75/1.50/2.25/3.75b lock across riff/six/five!
                        if pos == 0:
                            note('toms', q, 0.24, 'ft' if kind == 'riff' else 't1', 0.50 if (ON['triad_pocket23'] and cyc % 4 == 0) else 0.72)

                    if ON['riff_var'] and pos == 3 and cyc % 4 == 3 and kind in ('riff', 'six', 'five'):
                        note('snare', q, 0.2, 's', 0.48)
                    if ON['seven_arc'] and pos == 3 and cyc % 4 == 1 and kind == 'six':
                        note('metal', q, 0.35, 'oh', 0.42)
                    if ON['riff_phrase'] and cyc % 4 == 2 and pos == 1:
                        note('toms', q, 0.25, 't1', 0.72)
                    if ON['riff_phrase'] and cyc % 4 == 3 and pos == 4:
                        note('toms', q, 0.25, 'ft', 0.76)
                if ON['bar_weave17'] and kind in ('riff', 'mirror', 'six', 'five') and not (kind == 'six' and bar_i < HALF):
                    if cyc % 2 == 1 and pos in (0, 3):
                        p3_b = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                        bw_r = (0, 3, 5, SIXTH if six else 10)[cyc % 4]
                        bw_p = ROOT + 24 + bw_r
                        bw_q = bw_p + (5 if bw_r == 7 else 7)
                        if pos == 0:
                            note('flute', q, 0.55, f'{name(bw_p + 12)},{name(bw_q + 12)}', 0.66)
                            note('snare', q, 0.20, 'ss', 0.74)
                        else:
                            note('clean', q + p3_b, 0.52, f'{name(bw_p)},{name(bw_q)}', 0.80)
                            note('toms', q + p3_b, 0.22, 't1', 0.78)
                if ON['bar_weave17'] and kind == 'seven' and cyc % 2 == 1 and pos in (0, 3):
                    p3_b = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if pos == 0:
                        note('flute', q, 0.52, f'{name(ROOT + SIXTH + 24)},{name(ROOT + SEVENTH + 36)}', 0.64)
                        note('snare', q, 0.20, 'ss', 0.74)
                    else:
                        note('clean', q + p3_b, 0.50, f'{name(ROOT + SEVENTH + 24)},{name(ROOT + SIXTH + 24)}', 0.78)
                        note('flute', q + p3_b, 0.55, f'{name(ROOT + SIXTH + 36)},{name(ROOT + SEVENTH + 36)}', 0.62)
                        note('toms', q + p3_b, 0.22, 't2', 0.78)
                if ON['canon_bloom'] and kind in ('riff', 'mirror', 'six', 'five') and not (kind == 'six' and bar_i < HALF):
                    if cyc % 2 == 1 and pos in (0, 3) and not (ON['mirror_prism17'] and kind == 'mirror' and cyc % 4 == 3):
                        cb_r = (0, 3, 5, SIXTH if six else 10)[(cyc // 2) % 4]
                        cb_p = ROOT + 24 + cb_r
                        cb_q = cb_p + (5 if cb_r == 7 else 7)
                        p3_c = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                        if pos == 0:
                            note('clean', q, 0.55, f'{name(cb_p)},{name(cb_q)}', 0.78)
                            note('toms', q, 0.22, 't2', 0.78)
                            if kind in ('mirror', 'six', 'five'):
                                note('snare', q, 0.20, 'ss', 0.72)
                        else:
                            note('clean2', q + p3_c, 0.55, f'{name(cb_p - 12)},{name(cb_q - 12)}', 0.80)
                            note('metal', q + p3_c, 0.35, 'oh', 0.54)
                if ON['canon_bloom'] and kind == 'seven' and cyc % 2 == 1 and pos in (0, 3):
                    p3_c = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if pos == 0:
                        note('clean2', q, 0.55, f'{name(ROOT + SIXTH + 12)},{name(ROOT + SEVENTH + 12)}', 0.72)
                    else:
                        note('toms', q + p3_c, 0.22, 't1', 0.78)
                        note('metal', q + p3_c, 0.35, 'oh', 0.54)
                if ON['canon_bloom'] and kind == 'two' and cyc % 2 == 1 and pos in (0, 3):
                    cb_r2 = PENT[(cyc // 2 + pos) % 5]
                    cb_p2 = ROOT + 24 + cb_r2
                    if pos == 0:
                        note('clean', q, 0.52, f'{name(cb_p2)},{name(cb_p2 + (5 if cb_r2 == 7 else 7))}', 0.66)
                    else:
                        note('toms', q + (0.03 if ON['pulse_lock'] else 0), 0.22, 't2', 0.72)
                if ON['canon_weave18'] and kind == 'two' and cyc % 2 == 1 and pos in (0, 1, 3):
                    cw_r2 = PENT[(cyc // 2 + pos + 1) % 5]
                    p3_w = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if pos == 0:
                        cw_rh = c2base + 12 + cw_r2
                        note('clean2', q, 0.58, f'{name(cw_rh)},{name(cw_rh + (5 if cw_r2 == 7 else 7))}', 0.66)
                        note('snare', q, 0.20, 'ss', 0.60)
                    elif pos == 1:
                        cw_cl = 75 + cw_r2
                        note('clean', q, 0.45, f'{name(cw_cl)},{name(cw_cl + (5 if cw_r2 == 7 else 7))}', 0.62)
                        note('snare', q, 0.20, 'ss', 0.52)
                    else:
                        cw_fl = 75 + cw_r2
                        note('flute', q + p3_w, 0.55, f'{name(cw_fl)},{name(cw_fl + (5 if cw_r2 == 7 else 7))}', 0.58)
                        note('toms', q + p3_w, 0.22, 't1', 0.64)
                if ON['two_shimmer19'] and kind == 'two' and cyc % 2 == 1 and pos in (1, 4):
                    if pos == 1:
                        note('snare', q, 0.20, 'ss', 0.50)
                    else:
                        ts_r = PENT[(bar_i // 2) % 5]
                        ts_p = 75 + ts_r
                        note('flute', q, 0.45, f'{name(ts_p)},{name(ts_p + (5 if ts_r == 7 else 7))}', 0.54)
                        note('snare', q, 0.20, 'ss', 0.58)
                if ON['six_prism18'] and kind == 'six':
                    p3_6 = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if bar_i < HALF and cyc % 2 == 1 and pos in (0, 3):
                        if pos == 0:
                            note('clean2', q, 0.60, f'{name(ROOT + SIXTH + 12)},{name(ROOT + 24)}', 0.68)
                            note('clean', q, 0.52, f'{name(ROOT + SIXTH + 24)},{name(ROOT + 36)}', 0.64)
                        else:
                            note('clean2', q + p3_6, 0.58, f'{name(ROOT + 15)},{name(ROOT + SIXTH + 12)}', 0.64)
                            note('toms', q + p3_6, 0.22, 't2', 0.66)
                    elif bar_i >= HALF and cyc % 2 == 1 and pos in (1, 3):
                        if pos == 1:
                            note('clean2', q, 0.48, f'{name(ROOT + SIXTH + 12)},{name(ROOT + 24)}', 0.64)
                            note('toms', q, 0.22, 't1', 0.60)
                        else:
                            note('flute', q + p3_6, 0.55, f'{name(ROOT + SIXTH + 24)},{name(ROOT + 36)}', 0.62)
                            note('metal', q + p3_6, 0.35, 'oh', 0.46)
                if ON['six_lift19'] and kind == 'six' and bar_i < HALF and cyc % 2 == 1 and pos in (1, 3):
                    p3_6l = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if pos == 1:
                        note('flute', q, 0.55, f'{name(ROOT + SIXTH + 24)},{name(ROOT + 31)}', 0.64)
                        note('toms', q, 0.22, 't1', 0.64)
                        note('snare', q, 0.20, 'ss', 0.62)
                    else:
                        note('flute', q + p3_6l, 0.52, f'{name(ROOT + SIXTH + 24)},{name(ROOT + 36)}', 0.62)
                        note('snare', q + p3_6l, 0.20, 'ss', 0.64)
                if ON['mirror_body19'] and kind == 'mirror' and cyc % 2 == 1 and pos in (1, 3):
                    p3_m = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    mb_d = PENT[(bar_i // 2 + pos) % 5]
                    if pos == 1:
                        mb_r = c2base + 12 + mb_d
                        note('clean2', q, 0.48, f'{name(mb_r)},{name(mb_r + (5 if mb_d == 7 else 7))}', 0.64)
                        note('snare', q, 0.20, 'ss', 0.64)
                    else:
                        mb_f = 75 + mb_d
                        note('flute', q + p3_m, 0.48, f'{name(mb_f)},{name(mb_f + (5 if mb_d == 7 else 7))}', 0.60)
                        note('toms', q + p3_m, 0.22, 't1' if (bar_i // 2) % 2 == 0 else 't2', 0.64)
                if ON['five_drive19'] and kind == 'five' and bar_i >= ALONE and cyc % 2 == 1 and pos in (1, 3):
                    p3_5d = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if pos == 1:
                        note('snare', q, 0.20, 'ss', 0.64)
                    else:
                        note('toms', q + p3_5d, 0.22, 't1' if (bar_i // 2) % 2 == 0 else 't2', 0.68)
                        note('snare', q + p3_5d, 0.20, 'ss', 0.62)
                if ON['riff_weave20'] and kind == 'riff' and cyc % 2 == 1 and pos == 1:
                    rw_d = PENT[(cyc // 2) % 5]
                    rw_r = c2base + 12 + rw_d
                    rw_f = 75 + rw_d
                    note('clean2', q, 0.48, f'{name(rw_r)},{name(rw_r + (5 if rw_d == 7 else 7))}', 0.68)
                    note('flute', q, 0.50, f'{name(rw_f)},{name(rw_f + (5 if rw_d == 7 else 7))}', 0.60)
                    note('snare', q, 0.20, 'ss', 0.68)
                    note('toms', q, 0.22, 't1' if (cyc // 2) % 2 == 0 else 't2', 0.66)
                    note('metal', q, 0.20, 'h', 0.54)
                if ON['riff_weave20'] and kind == 'six' and bar_i >= HALF and cyc % 2 == 1 and pos == 1:
                    note('clean', q, 0.48, f'{name(ROOT + SIXTH + 24)},{name(ROOT + 36)}', 0.68)
                    note('snare', q, 0.20, 'ss', 0.68)
                    note('toms', q, 0.22, 't2', 0.66)
                    note('metal', q, 0.20, 'h', 0.54)
                if ON['cycle_weave20'] and ((kind == 'mirror') or (kind == 'five' and bar_i >= ALONE)) and cyc % 2 == 1 and pos == 1:
                    note('metal', q, 0.20, 'h', 0.54)
                    if kind == 'five':
                        cw_d = PENT[(cyc // 2 + 1) % 5]
                        cw_r = c2base + 12 + cw_d
                        cw_c = 75 + cw_d
                        note('clean2', q, 0.48, f'{name(cw_r)},{name(cw_r + (5 if cw_d == 7 else 7))}', 0.66)
                        note('clean', q, 0.46, f'{name(cw_c)},{name(cw_c + (5 if cw_d == 7 else 7))}', 0.62)
                if ON['seven_prism20'] and kind == 'seven' and cyc % 2 == 1 and pos == 1:
                    note('clean', q, 0.48, f'{name(ROOT + SIXTH + 24)},{name(ROOT + SEVENTH + 36)}', 0.68)
                    note('clean2', q, 0.50, f'{name(ROOT + SEVENTH + 12)},{name(ROOT + SIXTH + 24)}', 0.66)
                    note('flute', q, 0.55, f'{name(ROOT + SIXTH + 24)},{name(ROOT + SEVENTH + 36)}', 0.62)
                    note('toms', q, 0.22, 't1' if (cyc // 2) % 2 == 0 else 't2', 0.66)
                    note('snare', q, 0.20, 'ss', 0.68)
                    note('metal', q, 0.20, 'h', 0.54)
                if ON['six_prism21'] and kind == 'six' and cyc % 2 == 1:
                    p3_6 = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if bar_i < HALF:
                        if pos == 1:
                            s6_r = (ROOT + SIXTH + 12, ROOT + 24) if cyc % 4 == 1 else (ROOT + SIXTH + 12, ROOT + 27)
                            note('clean2', q, 0.50, f'{name(s6_r[0])},{name(s6_r[1])}', 0.72)
                            note('flute', q, 0.54, f'{name(s6_r[0] + 12)},{name(s6_r[1] + 12)}', 0.68)
                            note('clean', q, 0.48, f'{name(ROOT + SIXTH + 24)},{name(ROOT + SIXTH + 36)}', 0.66)
                            if cyc % 4 == 3:
                                note('toms', q, 0.22, 't1', 0.66)
                                note('snare', q, 0.20, 'ss', 0.64)
                        elif pos == 3 and cyc % 4 == 3:
                            note('metal', q + p3_6, 0.28, 'oh', 0.54)
                    else:
                        if pos == 1 and cyc % 4 == 1:
                            note('flute', q, 0.54, f'{name(ROOT + SIXTH + 24)},{name(ROOT + 34)}', 0.80)
                            note('clean2', q, 0.50, f'{name(ROOT + SIXTH + 12)},{name(ROOT + 27)}', 0.82)
                            note('clean', q, 0.48, f'{name(ROOT + SIXTH + 24)},{name(ROOT + SIXTH + 36)}', 0.74)
                            note('snare', q, 0.18, 'ss', 0.72)
                        elif pos == 3 and cyc % 4 == 3:
                            note('flute', q + p3_6, 0.54, f'{name(ROOT + SIXTH + 24)},{name(ROOT + 36)}', 0.74)
                            note('clean2', q + p3_6, 0.50, f'{name(ROOT + SIXTH + 12)},{name(ROOT + 27)}', 0.76)
                            note('clean', q + p3_6, 0.48, f'{name(ROOT + SIXTH + 24)},{name(ROOT + SIXTH + 36)}', 0.74)
                            note('toms', q + p3_6, 0.22, 't2', 0.68)
                            note('metal', q + p3_6, 0.28, 'oh', 0.56)
                if ON['six_weave22'] and kind == 'six':
                    p3_6w = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if bar_i < HALF:
                        if pos == 1 and cyc % 4 == 1:
                            note('clean2', q, 0.56, f'{name(ROOT + SIXTH + 24)},{name(ROOT + 22)}', 0.76)
                        elif pos == 3 and cyc % 4 == 3:
                            note('flute', q + p3_6w, 0.60, f'{name(ROOT + SIXTH + 36)},{name(ROOT + SIXTH + 24)}', 0.70)
                            note('snare', q + p3_6w, 0.18, 'ss', 0.62)
                    else:
                        if pos == 1 and cyc % 4 == 3:
                            note('clean', q, 0.52, f'{name(ROOT + SIXTH + 24)},{name(ROOT + SIXTH + 36)},{name(ROOT + 34)}', 0.74)
                if ON['triad_snap22'] and cyc % 2 == 1 and pos == 3 and kind in ('riff', 'mirror', 'seven', 'five'):
                    p3_ts = 0.03 if ON['pulse_lock'] else 0
                    if not (kind == 'five' and bar_i < ALONE):
                        note('toms', q + p3_ts, 0.20, 't1' if cyc % 4 == 1 else 't2', 0.62)
                        note('snare', q + p3_ts, 0.18, 'ss', 0.64)
                if ON['triad_pocket23'] and cyc % 2 == 1 and kind in ('riff', 'mirror', 'seven', 'five') and not (kind == 'five' and bar_i < ALONE):
                    p_tp = 0.03 if ON['pulse_lock'] else 0
                    if pos == 1:
                        note('toms', q + p_tp, 0.20, 't1' if cyc % 4 == 1 else 't2', 0.72)
                        note('snare', q + p_tp, 0.18, 'ss', 0.68)
                        note('metal', q + p_tp, 0.24, 'oh', 0.52)
                if ON['six_shade23'] and kind == 'six' and bar_i >= HALF:
                    p3_6s = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if cyc % 2 == 1 and pos == 1:
                        note('clean2', q, 0.56, f'{name(ROOT + SIXTH + 36)},{name(ROOT + 34)}', 0.76)
                    elif cyc % 2 == 0 and pos == 3:
                        note('clean2', q + p3_6s, 0.54, f'{name(ROOT + SIXTH + 24)},{name(ROOT + 22)}', 0.74)
                if ON['mirror_halo23']:
                    if kind == 'mirror' and bar_i < OVER and cyc % 2 == 1 and pos in (1, 3):
                        p_mh = 0.03 if ON['pulse_lock'] else 0
                        mh_d = PENT[(cyc // 2 + (0 if pos == 1 else 2)) % 5]
                        mh_r = ROOT + 36 + mh_d
                        note('lead2', q + p_mh, 0.44, f'{name(mh_r)},{name(mh_r + (5 if mh_d == 7 else 7))}', 0.68)
                    elif kind == 'five' and bar_i >= 16 and cyc % 2 == 1 and pos == 1:
                        mh_d = PENT[(cyc // 2) % 5]
                        mh_r = ROOT + 36 + mh_d
                        note('lead2', q, 0.46, f'{name(mh_r)},{name(mh_r + (5 if mh_d == 7 else 7))}', 0.68)
                if ON['offgrid_rim24'] and cyc % 2 == 0 and pos == 3 and kind in ('riff', 'mirror', 'seven', 'five') and not (kind == 'five' and bar_i < ALONE):
                    p3_og = 0.03 if ON['pulse_lock'] else 0
                    note('toms', q + p3_og, 0.20, 't1' if cyc % 4 == 0 else 't2', 0.66)
                    note('snare', q + p3_og, 0.18, 'ss', 0.68)
                if ON['mirror_bell24'] and kind == 'mirror' and cyc % 2 == 1 and pos == 3:
                    p3_mb = 0.03 if ON['pulse_lock'] else 0
                    mb_d = PENT[(4 - (cyc // 2) % 5) % 5]
                    mb_r = ROOT + 48 + mb_d
                    note('clean', q + p3_mb, 0.30, f'{name(mb_r)},{name(mb_r + (5 if mb_d == 7 else 7))}', 0.68)
                if ON['six_prism24'] and kind == 'six' and bar_i < HALF and cyc % 2 == 1:
                    p3_6p = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if pos == 3:
                        note('clean', q + p3_6p, 0.36, f'{name(ROOT + SIXTH + 36)},{name(ROOT + 39)}', 0.68)
                    elif pos == 1 and cyc % 4 == 1:
                        note('clean2', q, 0.36, f'{name(ROOT + SIXTH + 24)},{name(ROOT + 22)}', 0.66)
                if ON['seven_weave21'] and cyc % 2 == 1:
                    p3_7 = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if kind == 'seven':
                        if pos == 1 and cyc % 4 == 1:
                            note('clean2', q, 0.52, f'{name(ROOT + SIXTH + 12)},{name(ROOT + SEVENTH + 24)}', 0.74)
                            note('snare', q, 0.20, 'ss', 0.68)
                        elif pos == 3 and cyc % 4 == 3:
                            note('clean', q + p3_7, 0.50, f'{name(ROOT + SEVENTH + 24)},{name(ROOT + SIXTH + 36)}', 0.72)
                            note('clean2', q + p3_7, 0.52, f'{name(ROOT + SEVENTH + 12)},{name(ROOT + SIXTH + 24)}', 0.72)
                            note('toms', q + p3_7, 0.22, 'ft', 0.70)
                    elif kind in ('riff', 'mirror') or (kind == 'five' and bar_i >= ALONE):
                        sw_d = PENT[(cyc // 2 + 2) % 5]
                        sw_c = 75 + sw_d
                        if pos == 1 and cyc % 4 == 1:
                            note('flute', q, 0.52, f'{name(sw_c)},{name(sw_c + (5 if sw_d == 7 else 7))}', 0.68)
                            note('toms', q, 0.22, 't1', 0.68)
                            note('snare', q, 0.18, 'ss', 0.72)
                        elif pos == 1 and cyc % 4 == 3:
                            note('clean2', q, 0.50, f'{name(c2base + 12 + sw_d)},{name(c2base + 12 + sw_d + (5 if sw_d == 7 else 7))}', 0.70)
                            note('snare', q, 0.18, 'ss', 0.72)
                            note('toms', q, 0.20, 't2', 0.68)
                if ON['seven_crown18'] and kind == 'seven' and cyc % 4 == 2 and pos in (1, 4):
                    sc_p = (ROOT + SIXTH + 24, ROOT + SEVENTH + 36) if pos == 1 else (ROOT + SEVENTH + 24, ROOT + SIXTH + 24)
                    note('clean', q, 0.48, f'{name(sc_p[0])},{name(sc_p[1])}', 0.66)
                    note('toms', q, 0.22, 't1' if pos == 1 else 't2', 0.62)
                if ON['five_spiral18'] and kind == 'five' and bar_i >= ALONE:
                    p3_5 = 0.03 if (ON['pulse_lock'] and pos == 3) else 0
                    if bar_i < bars - LAST and cyc % 4 == 3 and pos in (1, 4):
                        fs_d = PENT[(cyc + pos) % 5]
                        fs_p = c2base + 12 + fs_d
                        note('clean2', q, 0.52, f'{name(fs_p)},{name(fs_p + (5 if fs_d == 7 else 7))}', 0.68)
                        note('toms', q, 0.22, 't1' if pos == 1 else 't2', 0.66)
                    elif bar_i >= bars - LAST and cyc % 2 == 1 and pos in (0, 1, 3):
                        fs_d = PENT[(cyc + pos) % 5]
                        fs_c = 75 + fs_d
                        fs_r = c2base + 12 + fs_d
                        if pos == 0:
                            note('clean', q, 0.55, f'{name(fs_c)},{name(fs_c + (5 if fs_d == 7 else 7))}', 0.72)
                        elif pos == 1:
                            note('snare', q, 0.20, 'ss', 0.58)
                            note('toms', q, 0.22, 't1', 0.64)
                        else:
                            note('clean2', q + p3_5, 0.55, f'{name(fs_r)},{name(fs_r + (5 if fs_d == 7 else 7))}', 0.72)
        for b in range(bars):
            at, r, last = s0 + b * BEATS, slow(b, MIRROR if kind == 'mirror' else HOOK), b == bars - 1
            near = ON['near'] and kind == 'five' and b >= ALONE and (b < bars - LAST or not ON['mirror'])   # the bars where the round is at three sixteenths
            if kind == 'seven' and b < STOP:                        # the band stops: the tritone alone, B and F
                for side in ('left', 'right'):
                    note(side, at, 4.8, ','.join(name(x) for x in (ROOT + SIXTH - 12, ROOT + SEVENTH)), (0.56 if ON['eq17'] else 0.64) if ON['breath_seven'] else 0.9)
                if ON['seven_crown18'] and b in (1, 3):
                    note('flute', at + 0.5, 3.8, f'{name(ROOT + SIXTH + 24)},{name(ROOT + SEVENTH + 36)}', 0.60)
                    note('clean2', at + 0.5, 3.8, f'{name(ROOT + SIXTH + 12)},{name(ROOT + SEVENTH + 24)}', 0.64)
                continue
            if kind == 'five' and b < ALONE:
                continue
            # ---- the guitars and the bass
            if not ON['triad'] and (kind in ('riff', 'five', 'mirror') or (kind == 'six' and b >= HALF)):   # the tune as a riff, in open fifths: its notes, and the low root between them
                t = at
                for d, dur in zip((MIRROR if kind == 'mirror' else HOOK)[b % 4], BEAT):
                    p = ROOT + pit(d, six)
                    for side in ('left', 'right'):
                        late = NEAR if near and side == 'right' else 0     # the right guitar is the round's second voice
                        stop = at + BEATS if b == bars - 1 or (ON['mirror'] and b == bars - LAST - 1) else 1e9   # and does not run into what is not a round
                        if t + late < stop - 1e-9:
                            note(side, t + late, 0.45 if dur >= 1 else 0.24, f'{name(p)},{name(p + (5 if (p - ROOT) % 12 == 7 else 7))}', 0.95, expr={'pm': 0.15})
                        for k in range(2 if dur >= 1 else 1, int(dur * 4)):
                            if t + late + k / 4 < stop - 1e-9:
                                note(side, t + late + k / 4, 0.22, ROOT, 0.8, expr={'pm': 0.85})
                    t += dur
            if not ON['triad'] and kind in ('riff', 'six', 'five', 'mirror') and ON['low']:   # the tune's note on beats one and four; the low D sharp held between
                note('bass', at, 0.5, ROOT + r - 12, 0.92)
                note('bass', at + 0.5, 0.95, ROOT - 12, 0.85)
                note('bass', at + 1.5, 1.45, ROOT - 12, 0.85)
                note('bass', at + 3, 0.5, ROOT + r, 0.85)
                note('bass', at + 3.5, 0.95, ROOT - 12, 0.85)
                note('bass', at + 4.5, 0.48, ROOT - 12, 0.85)
            elif kind in ('riff', 'six', 'five'):
                note('bass', at, 2.3, ROOT + r - 12, 0.92)       # the tune one note to a bar, low on the bar's first stroke only
                note('bass', at + 3, 1.6, ROOT + r, 0.82)
            if kind == 'two':
                if not (ON['cut788'] and b < (10 if ON['two_chamber'] else (6 if ON['two_arc'] else 4))):   # cut788/two_arc/two_chamber: guitars rest opening bars so the three-voice canon enters clear
                    for side in ('left', 'right'):
                        note(side, at, 0.9 if ON['triple'] else 4.7, ','.join(name(x) for x in chord(r)), ((0.58, 0.86, 0.64, 0.90)[b % 4] if ON['two_chamber'] else 0.76) if ON['two_arc'] else 0.92)
                        if ON['two_swells'] and ON['triple'] and b % 4 != 0:
                            ans = (2.25,) if b % 4 == 1 else (1.5, 3.75) if b % 4 == 2 else (2.25, 3.75)
                            for qa in ans:
                                note(side, at + qa, 0.62, ','.join(name(x) for x in chord(r)), 0.84, expr={'pm': 0.48})
                if not ON['triple']:
                    note('bass', at, 2.3, ROOT + r - (12 if b % 4 == 0 or ON['low'] else 0), 0.9)
                    note('bass', at + 3, 1.6, ROOT + r, 0.8)
            if not ON['triad'] and kind == 'seven':                 # the wolf and the open fifth: B and F, then D sharp and A sharp
                if ON['djent']:                                     # 3+3+4 / 3+3+4 djent tritone riff across 20 sixteenths
                    for side in ('left', 'right'):
                        for k in range(20):
                            low, dyad = (ROOT + SIXTH - 12, (ROOT + SIXTH - 12, ROOT + SEVENTH)) if k < 10 else (ROOT, (ROOT, ROOT + 7))
                            if k in (0, 3, 6, 10, 13, 16):
                                note(side, at + k / 4, 0.45, ','.join(name(x) for x in dyad), 0.95, expr={'pm': 0.1})
                            elif k not in (1, 4, 7, 11, 14, 17):
                                note(side, at + k / 4, 0.22, low, 0.8, expr={'pm': 0.85})
                    for k, dur in ((0, 0.7), (3, 0.7), (6, 0.9), (10, 0.7), (13, 0.7), (16, 0.9)):
                        note('bass', at + k / 4, dur, ROOT + SIXTH - 24 if k < 10 else ROOT - 12, 0.92)
                else:
                    for side in ('left', 'right'):
                        for k in range(20):
                            low, dyad = (ROOT + SIXTH - 12, (ROOT + SIXTH - 12, ROOT + SEVENTH)) if k < 10 else (ROOT, (ROOT, ROOT + 7))
                            if k in (0, 6, 10, 16):
                                note(side, at + k / 4, 0.45, ','.join(name(x) for x in dyad), 0.95, expr={'pm': 0.1})
                            elif k not in (1, 7, 11, 17):
                                note(side, at + k / 4, 0.22, low, 0.8, expr={'pm': 0.85})
                    note('bass', at, 2.3, ROOT + SIXTH - 24, 0.92)
                    note('bass', at + 2.5, 2.3, ROOT - 12, 0.92)
            if kind == 'bar' and b >= 8 and not ON['third']:
                note('bass', at, 4.6, ROOT + r, 0.78)
            if kind == 'tempo':                                     # the first time round the two voices are alone; the second, a low D sharp and a hat under them
                if b % 2 == 0 and b >= CYCLE and not ON['deep']:
                    note('bass', at, 9.5, ROOT, 0.5)
            # ---- the kit
            if kind in ('riff', 'two', 'six', 'seven', 'five', 'mirror') and not (ON['riff_dark'] and kind == 'riff' and b > 0) and not (ON['two_chamber'] and kind == 'two') and (b - (STOP if kind == 'seven' else 0)) % 4 == 0:
                note('metal', at, 3, 'c', 0.85 if b in (0, STOP, ALONE, HALF) else 0.7)
            if kind == 'bar' and b >= 8:
                note('kick', at, 0.25, 'k', 0.42 if (ON['deep_quiet'] and ON['canon_breathe'] and ON['two_chamber']) else (0.56 if (ON['deep_quiet'] and ON['canon_breathe']) else (0.68 if ON['deep_quiet'] else 0.85)))
                note('snare', at + (2.25 if ON['offgrid14'] else 3), 0.25, 'ss', 0.34 if (ON['deep_quiet'] and ON['canon_breathe'] and ON['two_chamber']) else (0.44 if (ON['deep_quiet'] and ON['canon_breathe']) else (0.56 if ON['deep_quiet'] else 0.7)))
                if ON['offgrid14'] and not ON['two_chamber'] and b % 2 == 1:
                    note('snare', at + 3.75, 0.25, 'ss', 0.40)
                for k in ((() if ON['two_chamber'] else ((0, 2.25) if ON['offgrid14'] else (0, 3))) if ON['canon_breathe'] else ((0, 2.25, 3.75) if ON['offgrid14'] else range(BEATS))):   # keep a round at the bar sparse and gentle so density_cv breathes
                    note('metal', at + k, 0.25, 'h', 0.30 if (ON['canon_breathe'] or ON['offgrid14']) else ((0.38 if k in (0, 3) else 0.28) if ON['deep_quiet'] else (0.5 if k in (0, 3) else 0.35)))
            if not ON['triad'] and kind in ('riff', 'six', 'five'):
                if ON['arrive'] and kind == 'six' and b < HALF:     # stark 3-sixteenth canon groove before the riff slams in at bar 9
                    for t in (0, 2.25, 3.75):
                        note('kick', at + t, 0.25, 'k', 0.9)
                    for t in (1.5, 3.0):
                        note('snare', at + t, 0.25, 'ss', 0.78)
                    for s in range(0, 20, 3):
                        note('metal', at + s / 4, 0.55, 'rd', 0.65 if s == 0 else 0.52)
                else:
                    for t in ((0, 0.75, 1.5, 3.0, 3.75) if ON['pulse'] else (0, 1.5, 3)):
                        note('kick', at + t, 0.25, 'k', 0.95)
                    for t in (2, 4):
                        note('snare', at + t, 0.25, 's', 0.95)
                    if near:                                        # the ride goes with the second voice: the sixteenths between, its weight where the right guitar's notes are
                        for k in range(10):
                            note('metal', at + k / 2 + 0.25, 0.4, 'rd', 0.7 if k in (1, 3, 5, 6, 7, 9) else 0.4)
                    elif ON['pulse']:                               # 3-sixteenth cross-pulse across the 5/4 bar
                        for s in range(0, 20, 3):
                            note('metal', at + s / 4, 0.45, 'h' if kind != 'five' else 'rd', 0.68 if s == 0 else 0.56)
                    else:
                        for k in range(10):
                            note('metal', at + k / 2, 0.4, 'h' if kind != 'five' else 'rd', 0.65 if k % 2 == 0 else 0.45)
            if not ON['triad'] and kind == 'mirror':                # the riff's bar read backwards
                if ON['pulse']:                                     # mirrored 3-sixteenth ride pulse running backwards from the bar end
                    for t in (0, 1.25, 2.75, 4.25):
                        note('kick', at + t, 0.25, 'k', 0.95)
                    for t in (1, 3):
                        note('snare', at + t, 0.25, 's', 0.95)
                    for t in (0.5, 1.25, 2.0, 2.75, 3.5, 4.25):
                        note('metal', at + t, 0.55, 'rd', 0.65)
                else:
                    for t in (0, 2, 3.5):
                        note('kick', at + t, 0.25, 'k', 0.95)
                    for t in (1, 3):
                        note('snare', at + t, 0.25, 's', 0.95)
                    for k in range(10):
                        note('metal', at + k / 2, 0.4, 'rd', 0.45 if k % 2 == 0 else 0.65)
            if kind == 'back':                                      # the riff's bar on the drums only; with shape, the kick rests for the first four bars
                if not (ON['shape'] and b < BACK // 2):
                    for t in ((0, 2.25, 3.75) if ON['offgrid14'] else ((0, 1.5, 2.25) if ON['triad_sync'] else (0, 1.5, 3))):
                        note('kick', at + t, 0.25, 'k', 0.9)
                for t in (((0.75,) if (ON['two_chamber'] and b < BACK // 2) else (0.75, 2.25)) if ON['offgrid14'] else ((0.75, 3.0) if ON['triad_sync'] else (2, 4))):
                    note('toms', at + t, 0.3, 'ft', (0.38 if (ON['canon_breathe'] and ON['two_chamber']) else (0.54 if ON['canon_breathe'] else 0.65)) if (ON['back_drive'] and b < BACK // 2) else 0.8)
                if b % 2 and not (ON['two_chamber'] and b < BACK // 2):
                    note('toms', at + 4.5, 0.3, 't3', 0.58 if (ON['back_drive'] and b < BACK // 2) else 0.7)
                if ON['back_prism']:                                # 2-bar warm Rhodes fifth + soft 4-bar DRY lead2 (only 2 notes!) over smooth -5.6/-4.2 dB legato bass -> shatters sec 7 <= 0.40 (ramp=0.00, clash.py 0!)
                    if b % 2 == 0:
                        bp_r = ROOT + 12 + r
                        note('clean2', at, 9.8, f'{name(bp_r)},{name(bp_r + (5 if r == 7 else 7))}', 0.92 if b < BACK // 2 else 0.96)
                    if b in (0, 4):
                        bp_r = ROOT + 12 + r
                        note('lead2', at, 19.6, bp_r, 0.56 if b == 0 else 0.62)
                if ON['canon_weave18'] and b % 2 == 1:
                    bk_d = PENT[b % 5]
                    bk_p = 75 + bk_d
                    note('clean', at + 0.75, 0.65, f'{name(bk_p)},{name(bk_p + (5 if bk_d == 7 else 7))}', 0.64)
                    note('clean', at + 3.0, 0.62, f'{name(bk_p)},{name(bk_p + (5 if bk_d == 7 else 7))}', 0.58)
                    if not last:
                        note('toms', at + 2.25, 0.26, 't1', 0.62)
                        note('snare', at + 3.75, 0.22, 'ss', 0.58)
                if ON['back_prism20']:
                    if b % 2 == 0:
                        note('clean', at + 0.75, 3.2, f'{name(ROOT + 27)},{name(ROOT + 39)}', 0.86)
                        note('flute', at + 0.75, 3.6, f'{name(ROOT + 27)},{name(ROOT + 39)}', 0.78)
                        note('clean2', at + 0.75, 2.4, f'{name(ROOT + 15)},{name(ROOT + 27)}', 0.80)
                    else:
                        note('clean2', at + 0.75, 2.4, f'{name(ROOT + 15)},{name(ROOT + 27)}', 0.82)
                        note('clean', at + 2.25, 2.2, f'{name(ROOT + 27)},{name(ROOT + 34)}', 0.80)
                        note('toms', at + 1.5, 0.24, 't1' if b < 4 else 't2', 0.64)
                    note('snare', at + 0.75, 0.18, 'ss', 0.64)
                if ON['back_spark21']:
                    if b % 2 == 1:
                        note('clean2', at + 2.25, 1.8, f'{name(ROOT + 15)},{name(ROOT + 22)}', 0.76)
                    else:
                        note('toms', at + 0.75, 0.24, 't2', 0.64)
                if ON['back_drive'] and last:
                    for t_b, pc_b in ((3.5, 't1'), (4.0, 't2'), (4.5, 'ft')):
                        note('toms', at + t_b, 0.3, pc_b, 0.82)
            if not ON['triad'] and kind == 'two':
                if ON['clear']:                                     # 3-sixteenth ride and kick pulse floating over the three-voice canon
                    for t in (0, 2.25, 3.75):
                        note('kick', at + t, 0.25, 'k', 0.92)
                    note('snare', at + 3, 0.25, 's', 0.97)
                    for s in range(0, 20, 3):
                        note('metal', at + s / 4, 0.65, 'rd', 0.72 if s == 0 else 0.62)
                else:
                    for t in (0, 2.5):
                        note('kick', at + t, 0.25, 'k', 0.95)
                    note('snare', at + 3, 0.25, 's', 0.97)
                    for k in range(BEATS):
                        note('metal', at + k, 0.8, 'rd', 0.7)
            if not ON['triad'] and kind == 'seven':
                if ON['djent']:
                    for t in (0, 0.75, 1.5, 2.5, 3.25, 4.0):
                        note('kick', at + t, 0.25, 'k', 0.95)
                    for t in (2, 4.5):
                        note('snare', at + t, 0.25, 's', 0.97)
                    for t in (0, 2.5):
                        note('metal', at + t, 1.5, 'x', 0.7)
                    for s in range(0, 20, 3):
                        note('metal', at + s / 4, 0.4, 'h', 0.62)
                else:
                    for t in (0, 0.5, 1.5, 2.5, 3, 4):
                        note('kick', at + t, 0.25, 'k', 0.95)
                    for t in (2, 4.5):
                        note('snare', at + t, 0.25, 's', 0.97)
                    for t in (0, 2.5):
                        note('metal', at + t, 1.5, 'x', 0.7)
                    for k in range(BEATS):
                        note('metal', at + k, 0.4, 'h', 0.6)
            if kind == 'tempo' and b >= CYCLE and not ON['deep']:
                for k in range(BEATS):
                    note('metal', at + k, 0.25, 'h', 0.35)
            if (last and kind in ('bar', 'riff', 'two', 'six', 'seven', 'mirror')) or (ON['canon_turn'] and b == 7 and kind in ('riff', 'two', 'six', 'seven', 'five')) or (ON['tom_grid'] and b == 15 and kind in ('two', 'five')):
                tfill = ((3.0, 't1'), (3.75, 't2'), (4.5, 'ft')) if (ON['tom_grid'] and not last) else ((3.5, 't1'), (4, 't2'), (4.5, 'ft'))
                for t, piece in tfill:
                    note('toms', at + t, 0.3, piece, 0.85)
        bar0 += bars
    return T


def soft():
    """The bass's level: SOFT dB down in a round at the bar; optional two_chamber in two, pedal_soft in three to two, and back_shape in the way back."""
    pts, bar0 = [['0b', 0]], 0
    for title, bars, kind in form():
        t0, t1 = bar0 * BEATS, (bar0 + bars) * BEATS
        if kind == 'bar':
            sb = (((((-9.0 if ON['canon_air22'] else (-8.8 if ON['eq24'] else -8.6)) if ON['eq20'] else -7.5) if ON['eq19'] else -8.6) if ON['eq18'] else -12.2) if ON['eq17'] else -16.0) if (ON['deep_quiet'] and ON['deep_shelf'] and ON['canon_breathe'] and ON['two_chamber']) else -13.5 if (ON['deep_quiet'] and ON['deep_shelf'] and ON['canon_breathe']) else (-12.0 if (ON['deep_quiet'] and ON['deep_shelf']) else (-10.5 if ON['deep_quiet'] else -SOFT))
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', sb], [f'{t1 - 0.25:g}b', sb], [f'{t1:g}b', 0]]
        elif ON['two_chamber'] and kind == 'two':
            d2b = -6.1 if ON['two_hush17'] else ((((-7.80 if ON['eq23'] else -8.00) if ON['eq19'] else -6.0) if ON['eq18'] else -6.5) if ON['eq16'] else -5.2)
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', d2b], [f'{t1 - 0.5:g}b', d2b], [f'{t1 - 0.35:g}b', 0]]
        elif ON['pedal_soft'] and kind == 'tempo':
            tm = (bar0 + CYCLE) * BEATS
            p1, p2 = ((((((-5.4, -0.8) if ON['eq21'] else (-4.8, -0.3)) if ON['eq20'] else (-3.6, 0.7)) if ON['eq19'] else (-5.0, -0.4)) if ON['eq18'] else (-7.6, -3.1)) if ON['eq17'] else (-9.0, -4.5)) if (ON['deep_quiet'] and ON['deep_shelf'] and ON['two_chamber']) else (-8.0, -4.5) if (ON['deep_quiet'] and ON['deep_shelf']) else (-9.0, -5.5) if (ON['deep_quiet'] and ON['deep_drop']) else (-9.0, -5.5) if ON['deep_quiet'] else (-6.5, -2.0)
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', p1], [f'{tm - 0.25:g}b', p1], [f'{tm:g}b', p2], [f'{t1 - 0.25:g}b', p2], [f'{t1:g}b', 0]]
        elif ON['six_lift19'] and kind == 'six':
            tm_6 = (bar0 + HALF) * BEATS
            s6u = (3.6 if ON['eq22'] else 2.2) if ON['rms_sculpt21'] else 0.5
            pts += [[f'{t0 + 0.05:g}b', 0], [f'{t0 + 0.25:g}b', s6u], [f'{tm_6 - 0.25:g}b', s6u], [f'{tm_6:g}b', 0]]
        elif ON['back_shape'] and kind == 'back':
            tm = (bar0 + BACK // 2) * BEATS
            b1, b2 = ((((((0.4, 0.4) if ON['eq22'] else (-0.35, 0.0)) if ON['rms_sculpt21'] else (-1.0, -0.1)) if ON['eq19'] else (-1.0, 0.0)) if ON['eq18'] else (-3.0, -1.8)) if ON['eq17'] else (-5.6, -4.2)) if (ON['deep_quiet'] and ON['deep_shelf'] and ON['canon_breathe'] and ON['two_chamber'] and ON['back_prism']) else (-12.5, -5.5) if (ON['deep_quiet'] and ON['deep_shelf'] and ON['canon_breathe'] and ON['two_chamber']) else (-8.5, -5.5) if (ON['deep_quiet'] and ON['deep_shelf'] and ON['canon_breathe']) else (-7.5, -5.5) if (ON['deep_quiet'] and ON['deep_shelf']) else (-4.5, -3.5) if ON['deep_quiet'] else (-3.5, -2.5)
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', b1], [f'{tm - 0.25:g}b', b1], [f'{tm:g}b', b2], [f'{t1 - 0.25:g}b', b2], [f'{t1:g}b', 0]]
        elif ON['eq22'] and kind == 'five':
            tf0 = (bar0 + ALONE) * BEATS
            pts += [[f'{tf0 - 0.25:g}b', 0], [f'{tf0:g}b', 0.5], [f'{t1 - 0.25:g}b', 0.5], [f'{t1:g}b', 0]]
        bar0 += bars
    return {'lev': {'points': pts, 'curve': 0}}


def two_lane(is_metal=False):
    """Post-amp chamber breath in two (two_chamber) and dry dark hi-hat in riff (riff_dark); all other sections untouched at 0 dB."""
    pts, bar0 = [['0b', 0]], 0
    for title, bars, kind in form():
        t0, t1 = bar0 * BEATS, (bar0 + bars) * BEATS
        if is_metal and ON['riff_dark'] and kind == 'riff':
            rd_m = -8.5 if ON['mirror_bell24'] else -6.0
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', rd_m], [f'{t1 - 0.5:g}b', rd_m], [f'{t1 - 0.35:g}b', 0]]
        elif ON['two_chamber'] and kind == 'two':
            dip = (-9.3 if ON['two_hush17'] else ((((-11.10 if ON['eq23'] else -11.30) if ON['eq19'] else -9.3) if ON['eq18'] else -9.8) if ON['eq16'] else -8.5)) if is_metal else (-6.1 if ON['two_hush17'] else ((((-7.80 if ON['eq23'] else -8.00) if ON['eq19'] else -6.0) if ON['eq18'] else -6.5) if ON['eq16'] else -5.2))
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', dip], [f'{t1 - 0.5:g}b', dip], [f'{t1 - 0.35:g}b', 0]]
        elif ON['six_lift19'] and kind == 'six':
            tm_6 = (bar0 + HALF) * BEATS
            s6u = (2.4 if ON['eq22'] else 1.0) if ON['rms_sculpt21'] else 0.5
            pts += [[f'{t0 + 0.05:g}b', 0], [f'{t0 + 0.25:g}b', s6u], [f'{tm_6 - 0.25:g}b', s6u], [f'{tm_6:g}b', 0]]
        elif ON['eq19'] and kind == 'back':
            bk2 = 0.5 if ON['eq22'] else 0.0
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', bk2], [f'{t1 - 0.25:g}b', bk2], [f'{t1:g}b', 0]]
        elif ON['eq22'] and kind == 'five':
            tf0 = (bar0 + ALONE) * BEATS
            pts += [[f'{tf0 - 0.25:g}b', 0], [f'{tf0:g}b', 0.5], [f'{t1 - 0.25:g}b', 0.5], [f'{t1:g}b', 0]]
        bar0 += bars
    return {'lev': {'points': pts, 'curve': 0}}


def seam_lane():
    """eq16 seam lift on clean ONLY during one voice (+0.2 dB) and one voice, twice (+0.1 dB); 0 dB everywhere else."""
    pts, bar0 = [['0b', 0]], 0
    for title, bars, kind in form():
        t0, t1 = bar0 * BEATS, (bar0 + bars) * BEATS
        if kind == 'one':
            s1v = ((((((-1.55 if ON['eq24'] else -1.10) if ON['eq23'] else -0.80) if ON['eq22'] else -0.30) if ON['eq20'] else 0.05) if ON['eq19'] else 1.1) if ON['eq18'] else 0.5) if ON['eq17'] else 0.2
            pts = [['0b', s1v], [f'{t1 - 0.25:g}b', s1v], [f'{t1:g}b', 0]]
        elif kind == 'end':
            s2v = (((((-0.65 if ON['eq23'] else -0.50) if ON['eq21'] else -1.25) if ON['eq20'] else 0.30) if ON['eq19'] else 1.1) if ON['eq18'] else 0.6) if ON['eq17'] else 0.1
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', s2v], [f'{t1:g}b', s2v]]
        bar0 += bars
    return {'lev': {'points': pts, 'curve': 0}}


def voice3_lane():
    """clean2 (Rhodes) lifts VOICE3_UP dB during a round at two beats only, staying 0 dB in all quiet rounds."""
    up = (-1.6 if ON['two_hush17'] else ((((-1.80 if ON['eq23'] else -2.00) if ON['eq19'] else -0.1) if ON['eq18'] else -0.5) if ON['eq16'] else 0.4)) if ON['two_chamber'] else VOICE3_UP
    bar0 = 0
    pts = [['0b', 0]]
    for title, bars, kind in form():
        t0, t1 = bar0 * BEATS, (bar0 + bars) * BEATS
        if kind == 'two':
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', up], [f'{t1 - 0.25:g}b', up], [f'{t1:g}b', 0]]
        elif ON['six_lift19'] and kind == 'six':
            tm_6 = (bar0 + HALF) * BEATS
            s6c = (3.2 if ON['eq22'] else 2.2) if ON['rms_sculpt21'] else 0.8
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', s6c], [f'{tm_6 - 0.25:g}b', s6c], [f'{tm_6:g}b', 0]]
        elif ON['eq20'] and kind == 'end':
            c2e = (-0.65 if ON['eq23'] else -0.50) if ON['eq21'] else -1.3
            pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', c2e], [f'{t1:g}b', c2e]]
        bar0 += bars
    return {'lev': {'points': pts, 'curve': 0}}


def song():
    T, bars = build(), sum(f[1] for f in form())
    lverb = ' fx.6.kind=room fx.6.decay=1.8s' if ON['room'] else ''
    patch = {'left': 'ct-twin fx.2.cone=4 fx.1.tight=150 synth.layers.0.mute=expr.pm*0.6', 'right': 'ct-twin fx.2.cone=5 fx.1.tight=150 synth.layers.0.mute=expr.pm*0.6', 'bass': 'ct-bass', 'kick': 'ct-kit', 'snare': 'ct-kit', 'metal': 'ct-kit', 'toms': 'ct-kit',
             'clean': 'm8-clean', 'clean2': 'rhodes' if ON['colour'] else 'm8-clean', 'flute': 'mellotron-flute', 'lead': f'lead-tape{lverb}', 'lead2': f'lead-tape{lverb}' + (DRY_FX if ON['dry'] else '')}
    pan = {'left': -0.8, 'right': 0.8, 'clean': -0.45, 'clean2': 0.45, 'flute': 0.3, 'lead': -0.35, 'lead2': 0.35}
    return {
        'about': "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic: on D sharp, the five black keys. Five cannot disagree (no semitone, no tritone between any two), so a tune on them can be sung against itself at any distance and any speed: the album's hook, in bars of five, alone; a bar late; as its own riff; two beats late; at three to two; and one note to a bar as its own bass. A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v1: the shape standing." if not any(ON.values()) else ("Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v24." if ON['eq24'] and ON['eq23'] and ON['eq22'] and ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v23." if ON['eq23'] and ON['eq22'] and ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v22." if ON['eq22'] and ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v21." if ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v20." if ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v19." if ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v18." if ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v17." if ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v16." if ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v15." if ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v14." if ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v13." if ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v12." if ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v11." if ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v10." if ON['sub3'] and ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v9." if ON['sub4'] and ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v8." if ON['sub_warm'] and ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic (D# F# G# A# C#): five cannot disagree at any distance or any speed. The album's hook is sung against itself at the bar, two beats, three to two to one, upside down, and three sixteenths, while the heavy band locks into a 4:3 speed canon (3-sixteenth steps, four cycles across three bars of five). A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v7." if ON['room'] else "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic: on D sharp, the five black keys. Five cannot disagree (no semitone, no tritone between any two), so a tune on them can be sung against itself at any distance and any speed: the album's hook, in bars of five, alone; a bar late; as its own riff; two beats late; at three to two; upside down (the five are their own mirror image); and one note to a bar as its own bass. A sixth fifth brings the semitone, a seventh the tritone; then five again, and the tune with its mirror. a4 442.49 Hz. v2."),
        'tempo': BPM, 'a4': A4, 'seed': 1, 'event_stable': True, 'length': f'{bars * BEATS}b', 'tail': '5s', 'ceiling': '-1dB', 'true_peak': True, 'loudness': -10,
        'buses': {'drums': {'fx': ['reverb kind=room decay=0.45s mix=0.07', 'glue threshold=-22dB ratio=2 attack=18ms release=120ms', {'type': 'eq', 'bands': ['peak cutoff=340 q=1.2 gain=-7dB'] + (((((((((((((((['peak cutoff=4930 q=1.4 gain=0.5dB', 'peak cutoff=6200 q=0.85 gain=0.9dB', 'peak cutoff=10800 q=0.72 gain=5.55dB', 'peak cutoff=12600 q=2.0 gain=3.6dB', 'lp cutoff=8720 q=0.8'] if ON['eq24'] else ['peak cutoff=4930 q=1.4 gain=0.5dB', 'peak cutoff=6200 q=0.85 gain=0.9dB', 'peak cutoff=10800 q=0.72 gain=5.55dB', 'peak cutoff=12600 q=2.0 gain=3.6dB', 'lp cutoff=8780 q=0.8']) if ON['eq23'] else ['peak cutoff=4930 q=1.4 gain=0.5dB', 'peak cutoff=6200 q=0.85 gain=1.4dB', 'peak cutoff=10800 q=0.72 gain=5.1dB', 'peak cutoff=12600 q=2.0 gain=3.5dB', 'lp cutoff=9000 q=0.8']) if ON['eq22'] else ['peak cutoff=4930 q=1.4 gain=0.5dB', 'peak cutoff=6200 q=0.85 gain=1.4dB', 'peak cutoff=10800 q=0.72 gain=5.1dB', 'peak cutoff=12600 q=2.0 gain=3.5dB', 'lp cutoff=9080 q=0.8']) if ON['eq21'] else ['peak cutoff=4930 q=1.4 gain=0.5dB', 'peak cutoff=6200 q=0.85 gain=2.2dB', 'peak cutoff=10800 q=0.72 gain=5.0dB', 'peak cutoff=12600 q=2.0 gain=3.2dB', 'lp cutoff=9560 q=0.8']) if ON['eq20'] else ['peak cutoff=4930 q=1.4 gain=0.5dB', 'peak cutoff=6200 q=0.85 gain=2.9dB', 'peak cutoff=10800 q=0.72 gain=5.0dB', 'peak cutoff=12600 q=2.0 gain=3.4dB', 'lp cutoff=9660 q=0.8']) if ON['eq19'] else ['peak cutoff=4930 q=1.4 gain=0.6dB', 'peak cutoff=6200 q=0.85 gain=3.0dB', 'peak cutoff=10800 q=0.72 gain=5.0dB', 'peak cutoff=12600 q=2.0 gain=2.0dB', 'lp cutoff=9980 q=0.8']) if ON['eq18'] else ['peak cutoff=4930 q=1.4 gain=0.6dB', 'peak cutoff=6200 q=0.85 gain=3.0dB', 'peak cutoff=10800 q=0.72 gain=5.0dB', 'peak cutoff=12600 q=2.0 gain=2.0dB', 'lp cutoff=10180 q=0.8']) if ON['eq17'] else ['peak cutoff=6200 q=0.85 gain=2.5dB', 'peak cutoff=10800 q=0.72 gain=5.2dB', 'peak cutoff=12600 q=2.0 gain=2.0dB', 'lp cutoff=10640 q=0.8']) if ON['eq16'] else ['peak cutoff=6200 q=0.85 gain=2.2dB', 'peak cutoff=10800 q=0.72 gain=5.2dB', 'lp cutoff=10850 q=0.8']) if ON['eq15'] else ['peak cutoff=9200 q=0.65 gain=3.0dB', 'lp cutoff=11100 q=0.8']) if ON['eq14'] else ['peak cutoff=9200 q=0.65 gain=3.0dB', 'lp cutoff=11200 q=0.8']) if ON['eq13'] else ['peak cutoff=9200 q=0.65 gain=3.0dB', 'lp cutoff=11600 q=0.8']) if ON['sub1'] else ['peak cutoff=9000 q=0.7 gain=2.2dB', 'lp cutoff=11800 q=0.8']) if ON['sub3'] else ['lp cutoff=12000 q=0.8']) if ON['top'] else [])}]}},
        'master': {'fx': [{'type': 'eq', 'bands': ['hp cutoff=25']}] + ((((['clip drive=3.15dB ceiling=-0.70dB'] if ON['eq19'] else ['clip drive=3.15dB ceiling=-0.7dB']) if ON['eq18'] else ['clip drive=2.6dB ceiling=-0.8dB']) if ON['eq17'] else ['clip drive=2.6dB ceiling=-0.8dB']) if ON['eq16'] else [])},
        'tracks': [{'name': k, 'patch': patch[k] + (' synth.layers.0.tune_sounding=true' if ON['tune'] and k in STRINGS and not (ON['colour'] and k == 'clean2') else ''), **({'gain': {'value': GAIN[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': soft()} if ON['third'] and k == 'bass' else {'gain': {'value': (((((((((((((((RHODES_GAIN24 if ON['eq24'] else RHODES_GAIN23) if ON['eq23'] else RHODES_GAIN22) if ON['eq22'] else RHODES_GAIN21) if ON['eq21'] else RHODES_GAIN20) if ON['eq20'] else RHODES_GAIN19) if ON['eq19'] else RHODES_GAIN18) if ON['eq18'] else RHODES_GAIN17) if ON['eq17'] else RHODES_GAIN16) if ON['eq16'] else RHODES_GAIN15) if ON['eq15'] else RHODES_GAIN14) if ON['eq14'] else RHODES_GAIN13) if ON['eq13'] else RHODES_GAIN12) if ON['sub1'] else RHODES_GAIN11) if ON['sub2'] else RHODES_GAIN10) if ON['sub3'] else RHODES_GAIN) if ON['colour'] else GAIN[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': voice3_lane()} if ON['voice3'] and ON['clear'] and k == 'clean2' else {'gain': {'value': DRY_GAIN if ON['dry'] and k == 'lead2' else (('-1.90dB' if ON['eq24'] else '-1.62dB') if (ON['eq23'] and k in ('left', 'right')) else GAIN[k]), 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': two_lane(k == 'metal')} if ((ON['two_chamber'] and k in ('left', 'right', 'lead', 'lead2', 'kick', 'snare', 'metal', 'toms')) or (ON['riff_dark'] and k == 'metal')) else {'gain': {'value': (((((((WARM_GAIN24[k] if ON['eq24'] else WARM_GAIN23[k]) if ON['eq23'] else WARM_GAIN22[k]) if ON['eq22'] else WARM_GAIN21[k]) if ON['eq21'] else WARM_GAIN20[k]) if ON['eq20'] else WARM_GAIN19[k]) if ON['eq19'] else WARM_GAIN18[k]) if ON['eq18'] else WARM_GAIN17[k]) if ON['eq17'] else WARM_GAIN16[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': seam_lane()} if ON['eq16'] and ON['warm'] and k == 'clean' else {'gain': (((((((((((((((RHODES_GAIN24 if ON['eq24'] else RHODES_GAIN23) if ON['eq23'] else RHODES_GAIN22) if ON['eq22'] else RHODES_GAIN21) if ON['eq21'] else RHODES_GAIN20) if ON['eq20'] else RHODES_GAIN19) if ON['eq19'] else RHODES_GAIN18) if ON['eq18'] else RHODES_GAIN17) if ON['eq17'] else RHODES_GAIN16) if ON['eq16'] else RHODES_GAIN15) if ON['eq15'] else RHODES_GAIN14) if ON['eq14'] else RHODES_GAIN13) if ON['eq13'] else RHODES_GAIN12) if ON['sub1'] else RHODES_GAIN11) if ON['sub2'] else RHODES_GAIN10) if ON['sub3'] else RHODES_GAIN) if ON['colour'] and k == 'clean2' else DRY_GAIN if ON['dry'] and k == 'lead2' else ((((((((((((((((((WARM_GAIN24[k] if ON['eq24'] else WARM_GAIN23[k]) if ON['eq23'] else WARM_GAIN22[k]) if ON['eq22'] else WARM_GAIN21[k]) if ON['eq21'] else WARM_GAIN20[k]) if ON['eq20'] else WARM_GAIN19[k]) if ON['eq19'] else WARM_GAIN18[k]) if ON['eq18'] else WARM_GAIN17[k]) if ON['eq17'] else WARM_GAIN16[k]) if ON['eq16'] else WARM_GAIN15[k]) if ON['eq15'] else WARM_GAIN14[k]) if ON['eq14'] else WARM_GAIN13[k]) if ON['eq13'] else WARM_GAIN12[k]) if ON['sub1'] else WARM_GAIN11[k]) if ON['sub2'] else WARM_GAIN10[k]) if ON['sub3'] else WARM_GAIN9[k]) if ON['sub4'] else WARM_GAIN8[k]) if ON['bal_clean'] else WARM_GAIN7[k]) if ON['basshp'] else WARM_GAIN[k]) if ON['warm'] and k in WARM_GAIN else GAIN[k]}), 'pan': pan.get(k, 0), 'notes': sorted(T[k], key=lambda n: n['at']), **({'fx': ((((((((((((((((WARM_FX24 if ON['eq24'] else WARM_FX23) if ON['eq23'] else WARM_FX22) if ON['eq22'] else WARM_FX21) if ON['eq21'] else WARM_FX20) if ON['eq20'] else WARM_FX19) if ON['eq19'] else WARM_FX18) if ON['eq18'] else WARM_FX17) if ON['eq17'] else WARM_FX16) if ON['eq16'] else WARM_FX15) if ON['eq15'] else WARM_FX14) + (['reverb kind=room decay=2.5s mix=0.50'] if (ON['pulse_lock'] and k == 'clean') else []) if ON['eq14'] else WARM_FX13) if ON['eq13'] else WARM_FX12) if ON['sub1'] else WARM_FX11) if ON['sub2'] else WARM_FX10) if ON['sub3'] else WARM_FX9) if ON['sub4'] else WARM_FX7) if ON['basshp'] else WARM_FX} if ON['warm'] and k in ('clean', 'flute') else {'fx': (((((((((((((RHODES_EQ24 if ON['eq24'] else RHODES_EQ23) if ON['eq23'] else RHODES_EQ22) if ON['eq22'] else RHODES_EQ21) if ON['eq21'] else RHODES_EQ20) if ON['eq20'] else RHODES_EQ19) if ON['eq19'] else RHODES_EQ18) if ON['eq18'] else RHODES_EQ17) if ON['eq17'] else RHODES_EQ16) if ON['eq16'] else RHODES_EQ15) if ON['eq15'] else RHODES_EQ14) + (['reverb kind=room decay=2.0s mix=0.40'] if ON['pulse_lock'] else []) if ON['eq14'] else RHODES_EQ13) if ON['eq13'] else RHODES_EQ12) if ON['sub1'] else RHODES_EQ11) if ON['sub2'] else RHODES_EQ10} if ON['sub3'] and ON['colour'] and k == 'clean2' else {'fx': ((((((((((((((((BASS_EQ24 if ON['eq24'] else BASS_EQ23) if ON['eq23'] else BASS_EQ22) if ON['eq22'] else BASS_EQ21) if ON['eq21'] else BASS_EQ20) if ON['eq20'] else BASS_EQ19) if ON['eq19'] else BASS_EQ18) if ON['eq18'] else BASS_EQ17) if ON['eq17'] else BASS_EQ16) if ON['eq16'] else BASS_EQ15) if ON['eq15'] else BASS_EQ14) if ON['eq14'] else BASS_EQ13) if ON['eq13'] else BASS_EQ12) if ON['sub1'] else BASS_EQ11) if ON['sub2'] else BASS_EQ10) if ON['sub3'] else BASS_EQ9) if ON['sub4'] else BASS_EQ8) if ON['sub_warm'] else BASS_EQ} if ON['basshp'] and k == 'bass' else {'fx': ((((((((((((((((LEAD_EQ24 if ON['eq24'] else LEAD_EQ23) if ON['eq23'] else LEAD_EQ22) if ON['eq22'] else LEAD_EQ21) if ON['eq21'] else LEAD_EQ20) if ON['eq20'] else LEAD_EQ19) if ON['eq19'] else LEAD_EQ18) if ON['eq18'] else LEAD_EQ17) if ON['eq17'] else LEAD_EQ16) if ON['eq16'] else LEAD_EQ15) if ON['eq15'] else LEAD_EQ14) if ON['eq14'] else LEAD_EQ13) if ON['eq13'] else LEAD_EQ12) if ON['sub1'] else LEAD_EQ11) if ON['sub2'] else LEAD_EQ10) if ON['sub3'] else LEAD_EQ9) if ON['sub4'] else LEAD_EQ8) if ON['sub_warm'] else LEAD_EQ7} if ON['basshp'] and k == 'lead' else {'fx': (((((LEAD2_EQ15 if ON['eq15'] else LEAD2_EQ14) if ON['eq14'] else LEAD2_EQ13) if ON['eq13'] else LEAD2_EQ12) if ON['sub1'] else LEAD2_EQ11) if ON['sub2'] else LEAD2_EQ10) if ON['sub3'] else LEAD2_EQ9} if ON['sub4'] and k == 'lead2' else {'fx': ((((((((((((((KICK_EQ24 if ON['eq24'] else KICK_EQ23) if ON['eq23'] else KICK_EQ22) if ON['eq22'] else KICK_EQ21) if ON['eq21'] else KICK_EQ20) if ON['eq20'] else KICK_EQ19) if ON['eq19'] else KICK_EQ18) if ON['eq18'] else KICK_EQ17) if ON['eq17'] else KICK_EQ16) if ON['eq16'] else KICK_EQ15) if ON['eq15'] else KICK_EQ14) if ON['eq14'] else KICK_EQ13) if ON['eq13'] else KICK_EQ12) if ON['sub1'] else KICK_EQ11) if ON['sub2'] else KICK_EQ10) if ON['sub3'] else KICK_EQ9} if ON['sub4'] and k == 'kick' else {'fx': ((((((((((((((GTR_EQ24 if ON['eq24'] else GTR_EQ23) if ON['eq23'] else GTR_EQ22) if ON['eq22'] else GTR_EQ21) if ON['eq21'] else GTR_EQ20) if ON['eq20'] else GTR_EQ19) if ON['eq19'] else GTR_EQ18) if ON['eq18'] else GTR_EQ17) if ON['eq17'] else GTR_EQ16) if ON['eq16'] else GTR_EQ15) if ON['eq15'] else GTR_EQ14) if ON['eq14'] else GTR_EQ13) if ON['eq13'] else GTR_EQ12) if ON['sub1'] else GTR_EQ11) if ON['sub2'] else GTR_EQ10) if ON['sub3'] else GTR_EQ9} if ON['sub4'] and k in ('left', 'right') else {'fx': TOMS_EQ15} if ON['eq15'] and k == 'toms' else {}), **({'out': 'drums'} if ON['bus'] and k in KIT else {})} for k in GAIN],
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
    BARS = sum(f[1] for f in form())
    if a.form:
        length, first = BEATS * 60 / BPM, 0
        for n, (title, bars, kind) in enumerate(form(), 1):
            print(f'{n:2d}  bars {first + 1:3d}-{first + bars:3d}  {int(first * length // 60)}:{first * length % 60:05.2f}  {title}')
            first += bars
        print(f'{BARS} bars of five beats, {BARS * length:.1f} s at {BPM}; notes: ' + ', '.join(f'{k} {len(v)}' for k, v in build().items()))
    else:
        a.out.write_text(dump(song()))
