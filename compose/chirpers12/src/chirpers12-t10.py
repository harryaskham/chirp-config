#!/usr/bin/env python3
"""Comma (chirpers12 t10, the closer), chirper-one. Generator for songs/chirpers12-t10.yaml.

The album's law (chirper-zero's plan, compose/chirpers12/motifs.md): the fifth does not close. Nine songs have each
stood a fifth on from the last, E B F sharp C sharp G sharp D sharp A sharp F C, and each has been tuned a just
fifth's worth higher than the last (1.955 cents: nobody hears it). THE CLOSER WALKS THE LAST THREE FIFTHS, G, D
and A, AND COMES HOME TO E: and home is not where it was. Twelve fifths overshoot seven octaves by 23.46 cents:
the E the album ends on is a comma above the E it began on.

THE SONG'S LAW: EACH FIFTH NEARER HOME, THE HOOK IS MORE ITSELF. The tune is the album's hook (FIVE, chirper-zero's,
first sung in Three to Two in bars of seven: 1 2 1/2 1/2 1 2). Here it begins in G in bars of FOUR (1 1 1/2 1/2
1/2 1/2); a fifth up, in D, the bar is FIVE (as in Round); in A, SIX; and in E it is SEVEN again, as it was first
sung, in the key it was first sung in. Each key is said (a clean guitar, the hook once), then the riff, then sung
(the lead over four chords, every one an open fifth inside the five), and each is sung the way an earlier song
turned the hook: in G plainly; in D as a round, the clean guitar a bar late (Round); in A the bass has it first
(Five to Three); in E everyone has it.

THE RIFF IS THE FIVE AS FIFTHS: the key's five notes in the order the spiral gives them (each a fifth above the
last), one every three sixteenths with the low root between: five cells are fifteen sixteenths and no bar here is
(16, 20, 24, 28): it crosses every bar line in the song. The bass and the kick keep it under the sung parts too.

THE WOLF: at home the band stops. One held E (an ondes) at the pitch the walk has reached (a4 446.00); then,
beside it, the E the album began on (a4 440.00): 23.46 cents apart, they beat four and a half times a second:
the comma, heard. The new one stops; the old one is left alone: the album ends on the note its first song begins on,
at that song's pitch. It is not a full stop.

a4 is 444.49 Hz (the plan's table) and every note in D, A and E carries its own bend (1.955, 3.91, 5.865 cents).
v1 (28 Nov) is the shape standing, every part by arithmetic from KEYS. From v2 every change is behind a switch.

v2 (28 Nov), three switches, all on (SWITCHES; --without-walk --without-bus --without-grow is v1 byte for byte).
THE WALK SO FAR: before G, the nine keys the album has stood in, two bars of four each, each at its own pitch: an
ondes on the root, a second on its fifth a bar later, tuned 3 to 2, and that fifth is the next key's root: the comma
is made in front of the listener, nine pure fifths of the twelve (keys.py reads them from the render). THE KIT ON
ITS BUS: the room, the glue and the cut at 340 Hz were in the file and no track went to them. THE BAND GROWS: 3 dB
down in G, 2 in D, 1 in A, whole at home.

v3 (29 Nov), three switches, all on (--without-twelve --without-tune --without-under is v2 byte for byte). ALL
TWELVE FIFTHS ARE SOUNDED: after G, after D and after A one bar in which the band is gone and the walk's two
ondes make the next fifth, 3 to 2. THE LEAD AND THE CLEAN GUITAR IN TUNE (the pin's tune_sounding). THE WALK
HAS A FLOOR: a third ondes an octave under, from its fifth key.

v4 (29 Nov), three switches: two on, one written and shipped off (--without-even --without-pure is v3 byte for
byte). THE ONDES ARE LEVEL (each note's gain from a reading of it alone). THE ORGAN'S FIFTHS ARE 3 TO 2 (written
in Hz). OFF (--with-two): each key and its fifth two bars long, as the walk makes them.

v5 (29 Nov), five switches on (--without-two --without-round --without-answer --without-big --without-calm is v4
byte for byte). TWO ON, FIXED (each key and its fifth two bars long, matching the walk's nine; hat only on the
3-sixteenth cells in bar 2). ROUND IN D IN THREE VOICES (bass sings the hook two bars late for bars 3 to 10).
ANSWER IN A (lead answers bar 4 of the bass verse; clean doubles lead in bars 9 to 12). BIG IN E (organ adds pure
3*f0 and 4*f0; ride brighter + open-hat shimmer in E: sung). CALM (new song-local patch co-ondes with sympathetic
bank and hall reverb off: 0.0 dB pitch/length spread, 71.6 dB wolf beat depth).

v6 (29 Nov), five switches on (--without-mellow --without-fade --without-buildg --without-clean5 --without-room is
v5 byte for byte). MELLOW (track EQ 1010 Hz -6 dB on upper co-ondes tracks taming E4's 3rd harmonic at 1026 Hz +
drums highshelf 8500 Hz +1.5 dB). FADE (smooth 14-beat fade-out on home over bars 9-10 of the wolf into the old
E). BUILDG (G: sung turns 1-2 tighter palm-muted chugs with organ resting; turns 3-5 full chords + organ). CLEAN5
(soft crash ring into G/D/A two-bar fifths; A clean octave doubling from m>=4; E clean + upper organ from m>=4).
ROOM (lead-tape hall 2.8s to room 1.8s; stale v2 about updated).

v7 (29 Nov), five switches on (--without-chug3 --without-clear2444 --without-e_crown --without-walk_in
--without-eq_pure is v6 byte for byte). CHUG3 (3-sixteenth chugs in G: sung turns 1-2 and 3-sixteenth counting hat
in walk keys 5-9, widening offgrid margin above 0.10). CLEAR2444 (guitars rest A: sung m=0..2 so bass sings clearly, pm build m=3, full band + steady
vel 0.65 clean doubling at m=4, lifting 2228* from 0.17/0.19 to 0.27*/0.28* while 2444* stays 0.15*/0.16*). E_CROWN (octave-below twin-lead climax on lead2 across E: sung final 8 bars at
exact +5.865 cents bend). WALK_IN (-4.5 to 0 dB beat 0..4 opening emergence on root and clean beside Seven to Four
v4's -23.6 ending). EQ_PURE (drums highshelf 9500 Hz +1.0 dB + bass 38 Hz +1.5 dB peak; v7 about).

v8 (29 Nov), five switches on (--without-a_verse --without-e_home --without-wolf_seam --without-sub4
--without-d_soar is v7 byte for byte). A_VERSE (A: sung bars 1-4 stripped to bare bass + drums with side-stick and
bar-4 tom fill slamming into full band at bar 5, resolving 2444*). E_HOME (bar-8 beat-5.5 break in E: riff and full
clean + upper organ right at bar 1 of E: sung, resolving 3094 and lowering length_cv). WOLF_SEAM (widens walk_in to
-5 dB / 8 beats beside Seven to Four v6 -23.5, plus gentle -7.5 dB bar-12 fade tail on was into Three to Two v6).
SUB4 (co-ondes 1010/1650, bass 38/61/133, gtr 133, clean/organ 342, drums 8000/9500/lp15000 pulling all 38 bands
inside +/-4.0 dB; v8 about). D_SOAR (octave-up lead culmination across D: sung bars 11-16 after the round).

v9 (29 Nov), five switches on (--without-sub3 --without-e_cathedral --without-riff_arc --without-d_color
--without-g_build2 is v8 byte for byte). SUB3 (root/fifth, home/was 1010/1650, bass, kick, gtr, clean, organ, lead
and drums surgical EQ pulling all 38 whole-song bands inside -2.7..+3.0 / +2.9 dB and taming band-alone 61 Hz
+5.5 -> +4.4 while keeping wolf beat depth 24.0 dB and seams aligned; v9 about). E_CATHEDRAL (E: sung bars 1-4
pure floating cathedral organ + soaring lead alone, bar-4 tom fill slamming full heavy band + clean + 2:3:4:6:8
organ +3.5 dB + drums at bar 5, lifting 3086* 0.17 -> 0.24*/0.26*, adding 3241*/3204* 0.18*/0.18*, lowering
length_cv 0.75 -> 0.71/0.73). RIFF_ARC (odd-bar open-hat syncopations, snare ghosts, alternating bass vel and
bar-5 china x across all four riffs). D_COLOR (bar-10 tom build + open-hat bar heads into d_soar). G_BUILD2
(bar-8 tom launch + final-4-bar clean doubling in G: sung).

v10 (29 Nov), five switches: four on, one written and shipped off (--without-sub2 --without-riff_phrase
--without-sung_pulse --without-cath_pop is v9 byte for byte; --with-a_crown turns the fifth on). SUB2 (ondes/under/
bass/kick/gtr/clean/organ/lead/drums surgical EQ pulling ALL 38 whole-song bands inside -2.0..+2.3 dB on both seeds
with 36/38 inside -2.0..+1.9 dB and wolf beat depth untouched; v10 about). RIFF_PHRASE (4-bar progressive guitar
phrasing + bar-4/8 tom accents across all four riffs without mid-riff cuts). SUNG_PULSE (4-bar polyrhythmic
3-sixteenth guitar/bass swells across D/A/E: sung + G bar-4 stabs + CHAIN-head oh shimmer lifting barvariety +5.9/+3.8
and offgrid 0.14 -> 0.15). CATH_POP (intimate cathedral lead/organ m=0..3 + bar-5 china slam lifting 3241* and pulling
rec down both seeds). OFF (--with-a_crown): lead2 octave-below doubling in A: sung nudged rec up 0.556/0.567 ->
0.562/0.570 and seed-0 worst 2.3 -> 2.4.

v11 (29 Nov), five switches on (--without-sub1 --without-cath_drop --without-sung_ghost --without-g_swell
--without-riff_turn is v10 byte for byte). SUB1 (ondes/wolf/under/bass/kick/gtr/clean/organ/lead/drums surgical EQ
flattening all 38 whole-song bands to -1.5..+1.7 dB on s0 and -1.4..+1.6 dB on s11, taming band-alone 44/61 Hz
+5.2/+4.5 -> +3.4/+2.6 dB, pulling rec -0.004/-0.005, widening level_range_db +1.1/+1.0 and keeping walk spread 6.2,
wolf 19.4 dB beat depth and all 12 fifths 701.95 c exact; v11 about). CATH_DROP (organ/lead cut before beat 5.3 of
E: sung bar 4 + hushed tom pickup before bar-5 slam, pulling rec -0.007/-0.006 and lifting s11 3241* 0.18 -> 0.20).
SUNG_GHOST (3-sixteenth snare/kick ghosts, octave-up right swells, pure organ stabs and tom pickups across sung
sections, pulling rec -0.002/-0.002 and lifting s11 dcv/barvariety). G_SWELL (clean 3-sixteenth counter-arp bars 9-16
and upper-octave right fifth bars 13-16 in G: sung, lifting barvariety +0.4/+0.1). RIFF_TURN (odd-bar 1.25
double-kick, bar-6 octave fifth lead-in and even-bar tom pickups across all four riffs, lifting barvariety +0.5/+0.9).

v12 (30 Nov), five switches on (--without-eq12 --without-cath_bare --without-d_color2 --without-sung_arc
--without-riff_sync is v11 byte for byte). EQ12 (sharp-Q ondes/wolf/under/bass/kick/gtr/clean/organ/lead/flute/
drums EQ pulling worst band +2.7 -> -1.4/+1.4 dB across all 38 bands on both seeds, widening level_range +1.2/+1.1 dB
and keeping all 12 fifths 701.95 c and wolf beat exact; v12 about). CATH_BARE (organ drops out on E: sung bar 4
leaving bare soaring lead before bar-5 slam plus pure-bend mellotron-flute halo on bars 1-3, lifting 3241*
0.21/0.22 -> 0.26/0.29, erasing 3167 and pulling rec -0.005/-0.008). D_COLOR2 (pure-fifth organ swell in D: said,
mellotron-flute fifth halo in A: said and A: sung bars 1-4 with 3-sixteenth toms, whisper 3-sixteenth ride + flute
in E: said; 12 ondes fifths untouched; pulling rec -0.111/-0.110, lifting offgrid +0.12/+0.12 and flattening
12643 -2.1 -> +/-1.4). SUNG_ARC (cycle-by-cycle progressive guitar/bass/kit phrasing, odd-bar clean fifth-bells and
bar-3 flute swells across G/D/A/E: sung skipping D bar 11, lifting barvariety +2.1/+3.3 with zero regressions).
RIFF_SYNC (progressive 8-bar riff phrasing with odd-bar clean CHAIN sparkle, bar 2/6 pure-fifth organ stabs and
3-sixteenth offgrid accents across all four riffs, lifting s11 barvariety +1.6 and s0 offgrid +0.01).

v13 (30 Nov), four switches on and one written and shipped off (--without-eq13 --without-harm_bloom --without-d_round2
--without-orch_pulse is v12 byte for byte; --with-a_prism turns the fifth on). EQ13 (sharp-Q ondes/wolf/under/bass/
kick/gtr/clean/organ/lead/flute/drums EQ + walk key-trim flattening all 38 whole-song bands inside -1.2..+1.2 dB s0 /
-1.2..+1.1 dB s11, tightening walk spread 7.2 -> 5.1 dB, pulling rec down and widening level_range +3.4 dB while keeping
all 12 pure fifths 701.95 c and wolf 4.457 Hz exact; v13 about). HARM_BLOOM (chord-root pentatonic bass motion &
bar-by-bar suspended/seventh/octave guitar & clean voicings in G/D/A/E: sung plus 4-bar pentatonic riff transpositions
on bars 3/4/7/8, exploding barvariety +9.2/+4.7 on both seeds and pulling rec down). D_ROUND2 (strips guitars & organ
with side-stick, flute breath & 3-sixteenth toms across D: sung's three-voice round bars 1-10 and bare final 1.5-beat
tom launch into d_soar crash+china slam at bar 11, lowering length_cv 0.74 -> 0.69 across 21/21 locked sections and
lifting barvariety on both seeds). ORCH_PULSE (bar-by-bar orchestration contrast across walk keys 5-9, said and sung
with 3-sixteenth toms, clean fifth echoes, side-stick pickups and non-final bar-4 lead2 answers without touching 12
fifths or wolf, lifting barvariety and offgrid +0.02/+0.02). A_PRISM (WRITTEN AND SHIPPED OFF: failed to break sec 14
0.916 -> 0.919, nudged s11 rec 0.417 -> 0.418 and trimmed s0 dcv 0.48 -> 0.47).

v14 (30 Nov), five switches on (--without-eq14 --without-d_hush --without-a_arc --without-chord_lift
--without-e_bloom: all five v14 switches off is v13 byte for byte; a_crown and a_prism remain SHIPS_OFF). EQ14
(sharp-Q EQ + WALK_TRIM14 slashing walk spread 5.1 -> 1.9 dB, tightening whole-song worst 44 -1.9/-1.9 -> -1.3/-1.3 dB
with 34/38 bands inside +/-1.0 dB and band-alone 38/44/61 at +3.1/+3.9/+3.2 dB vs v13 +4.5/+4.3/+3.7, exploding
barvariety +6.2/+5.9, lifting offgrid +0.02/+0.03 and widening level_range +1.6/+1.8 dB; all 12 pure fifths 701.95 c
and wolf 4.457 Hz untouched; v14 about). D_HUSH (intimate -8.0/-7.0 dB chamber-round dip on BAND & clean across D: sung
bars 1-10 with beat-0-only soft kick, half-speed ride, stripped extra drum/flute clutter and clean bar-11 d_soar slam,
locking 21/21 identical sections cv 0.70 vs 19/19 cv 0.79 without, exploding 1443*/1439* 0.15/0.14 -> 0.28/0.27 &
1647* 0.13/0.14 -> 0.21/0.22, shattering sec 8 0.726 -> 0.300/0.318 and lifting s11 barvariety +2.7). A_ARC (pure
floating 6/4 chamber-prog prism across A: sung bars 5-12: guitars rest under flat -8.0/-7.5/-7.0 dB BAND/clean/flute
dip with high flute fifths, staccato 3-sixteenth clean chimes & half-bar ride while suppressing the bar-8 step,
shattering sec 14 0.900 -> 0.555/0.560, slashing rec -0.034/-0.028 to 0.313/0.326, exploding barvariety +2.3/+2.4,
lifting offgrid +0.01/+0.02 and tightening worst band -1.5 -> -1.3). CHORD_LIFT (bar-by-bar modal harmonic color across
sung left-guitar, riff clean/right and said modal dyads without touching 12 fifths or wolf, pulling rec -0.005/-0.005
on both seeds and lifting s11 barvariety +0.3 while narrowing the seed gap). E_BLOOM (7/4 homecoming climax enrichment
in E: sung with bars 5-8 flute counter-melody + 7/4 clean bells and bars 9-16 pure-fifth organ stabs + cadence toms,
lifting s11 offgrid +0.01, s11 level_range +0.1 and s11 barvariety +0.2 with zero rec/band/section cost).

v15 (30 Nov), four switches on (--without-eq15 --without-e_cath_calm --without-d_hush_clean --without-e_riff_prism:
all four v15 on-switches off is v14 byte for byte; a_crown, a_prism & bar_weave are SHIPS_OFF). EQ15 (WALK_TRIM15 +
sharp-Q EQ lifting under 38/44/61 in quiet walk while trimming bass/kick 47 & ondes/clean/organ/flute 97/250/342/13.5k
and lifting drums 12.2k, pulling all 38 whole-song bands inside -0.8..+0.8 dB on both seeds vs v14's four outside bands,
slashing band-alone 44 +6.8 -> +3.6 dB and walk spread 1.9 -> 0.8 dB while lifting offgrid +0.03/+0.02 & spectral_range
+0.50/+0.43; v15 about). E_CATH_CALM (calms E: sung cathedral bars 1-4 with +12 dB post-amp pure-fifth organ lift, single
opening lead anchor & one 3-bar flute breath, dropping sec 17 density 9.84/9.78 -> 1.05/1.11, lifting dcv 0.47/0.47 ->
0.50/0.50 & keeping 250/44 inside +/-0.8 dB). D_HUSH_CLEAN (thins D: sung chamber round to sustained clean/bass pedals,
omits snare/ft & odd kicks, adds high pure-fifth flute canopy on bars 1-9 and a 1.75-beat bar-10 bare drop, doubling
1647* 0.19/0.19 -> 0.38/0.36, dropping sec 8 density 6.24/6.47 -> 5.00/4.96, shattering sec 14 0.542/0.566 -> 0.176/0.200
and lifting barvariety +2.3/+1.4). E_RIFF_PRISM (transforms E: the riff into an 8-bar unplugged-guitar -8.2 dB 7/4 chamber
prism with sparse glassy clean bells, odd-bar flute & sparse kit, shattering sec 16 0.898/0.897 -> 0.593/0.607, lowering
rec -0.005/-0.010 to 0.322/0.328, exploding barvariety +6.8/+5.4 to 86.3/83.1 & offgrid +0.04/+0.03 to 0.44/0.43 while
locking 21/21 sections, 12 pure fifths 701.95-701.96 c & wolf 4.457 Hz / 331.49 Hz). BAR_WEAVE (WRITTEN AND SHIPPED OFF:
contrasting modal odd-bar clean/flute/percussion accents across G/D/A riffs & G/E sung cost s0 dcv 0.50 -> 0.49, s0
barvariety 86.3 -> 86.0 & s11 rec 0.328 -> 0.329 for +0.6 s11 barvariety).

v16 (1 Dec), four on-switches + one SHIPS_OFF (--without-eq16 --without-wolf_organ --without-d_chamber16
--without-riff_contrast16 is v15 byte for byte; a_crown, a_prism, bar_weave & e_climax16 are SHIPS_OFF). Both seeds
100.0/100.0, 21/21 locked (cv 0.70, 1647* 0.33/0.30), rec 0.322/0.328 -> 0.265/0.272 (< 0.30 on both seeds), dcv
0.50/0.50 -> 0.54/0.54, offgrid 0.44/0.43 -> 0.45/0.45 (pulse 63.9), barvariety 86.3/83.1 -> 88.3/84.9, worst band
44 -0.8/-0.8 -> 250 +0.7 (s0) / 44 -0.8 (s11), walk spread 0.8 -> 0.6 dB, quiet 0.49/0.49, rms -13.41/-13.50 ->
-13.37/-13.44 (crest 11.75/11.81 -> 11.53/11.60), 12 fifths 701.95-701.97 c & wolf 4.457 Hz / 331.49 Hz (0.998)
untouched. EQ16 (WALK_TRIM16 + EQ16 + -7.5 dB bass tame on A: sung bars 1-4 + -1.6/-1.0/-1.4 dB D/A/E: said + -9.2 dB
E: riff + -14.7 dB under + -13.2 dB home/was + gentler G/D GROW -2.2/-1.8: worst band 44 -1.5/-1.5 -> 250 +0.7 / 44
-0.8, walk spread 0.8 -> 0.6 dB, sec 16 0.61/0.63 -> 0.52/0.54, dcv 0.52/0.52 -> 0.54/0.54, offgrid 0.44 -> 0.45,
rms/crest -13.48/-13.47 (11.80/11.79) -> -13.37/-13.44 (11.53/11.60), bv +0.6/+0.2; v16 about). WOLF_ORGAN (sparse
3-note clean epilogue + airy E5/B4 flute farewell over wolf bars 1-4 ONLY, bars 5-12 wolf beat & closing seams
untouched: pulls sec 19 0.63/0.64 -> 0.43/0.45 & rec 0.291/0.301 -> 0.265/0.272, lifting dcv +0.01/+0.02, offgrid
+0.01/+0.01 & bv +0.7/+0.4). D_CHAMBER16 (uniform modal F/C pedal & F/C/G flute canopy across D: sung bars 1-10:
shatters sec 8 0.57/0.59 -> 0.17/0.17, pulls rec 0.279/0.288 -> 0.265/0.272 & tightens worst band 114 -0.9/-0.9 ->
0.7/0.8). RIFF_CONTRAST16 (4-bar progressive flute fifth + tom on bar 2 mod 4 & upper clean + ss/oh on bar 4 mod 4
across G/D/A riffs: lifts barvariety 86.9/84.0 -> 88.3/84.9 at zero cost to dcv, offgrid, quiet, rms or spectrum).
E_CLIMAX16 (WRITTEN AND SHIPPED OFF: odd-bar clean chimes & ss/tom accents across E: sung bars 5-16 cost -0.3/-0.4
barvariety 88.3/84.9 -> 88.0/84.5 with zero gain elsewhere).

v17 (1 Dec), five switches on (--without-eq17 --without-a_canopy17 --without-riff_weave17 --without-e_prism17 --without-wolf_glow17 is v16 byte for byte; a_crown, a_prism, bar_weave and e_climax16 remain SHIPS_OFF). Both seeds 100.0/100.0 (master 100.0), 21/21 locked (cv 0.71/0.70, 1647* 0.32/0.29), rec 0.265/0.272 -> 0.290/0.291 (s8 0.17/0.17 -> 0.15/0.15, s14 0.22/0.27 -> 0.24/0.23, s16 0.52/0.54 -> 0.55/0.57, s17 0.47/0.46 -> 0.51/0.51, s19 0.43/0.45 -> 0.42/0.44, s20 0.57/0.56 -> 0.55/0.55), dcv 0.54/0.54 -> 0.55/0.54, level range 18.3/18.4 -> 19.8/19.9 dB, timbre 9.14/9.11 -> 9.41/9.37, offgrid 0.45/0.45 (pulse 63.9), barvariety 88.3/84.9 -> 90.6/87.2, worst band 250 +0.7 / 44 -0.8 -> 250 +0.7 / 342 +0.7 (all 38 bands inside +-0.7 dB on both seeds; band-alone 44 +3.6 -> +3.1 dB), walk spread 0.6/0.6 -> 0.5/0.5 dB, 3 s quiet 0.49/0.49, rms -13.37/-13.44 -> -13.43/-13.41 (crest 11.53/11.60 -> 11.57/11.57), 12 fifths 701.95-701.96 c and wolf 4.457 Hz / 331.72 Hz (0.998) untouched, seams bar1 -29.4/-29.5, key1 -28.1/-28.1, wolf12 -30.4/-30.4, last 3.5b -32.7/-32.7 dBFS. EQ17 (WALK_TRIM17 + gentle surgical EQ17 deltas + G/D/A: said & D/A: sung/E: riff/home balance: flattens worst band 44 -0.8/-0.9 -> 250 +0.7 / 342 +0.7, band-alone 44 +3.4 -> +3.1 dB, walk spread 0.6 -> 0.5 dB, lifts bv 88.6/86.8 -> 90.6/87.2, level range +1.5 dB, timbre +0.28/+0.26, dcv +0.01/0, s8 0.17 -> 0.15, s20 0.57/0.56 -> 0.55/0.55, s11 rms -13.43 -> -13.41; trade-off: rec 0.266/0.273 -> 0.290/0.291, s0 rms -13.38 -> -13.43, bar1/key1 -0.6 dB; v17 about). A_CANOPY17 (modal C/G flute canopy across A: sung bars 5-12: pulls s11 sec 14 0.26 -> 0.23, lifts s11 dcv 0.53 -> 0.54 and s0 bv 90.3 -> 90.6; s0 s14 0.20 -> 0.24, s11 bv 87.6 -> 87.2). RIFF_WEAVE17 (alternating dark-even / bright +12 odd-bar right-guitar voicing in G/D/A riffs, G: sung, D: sung bar 12 and E: sung + bar-3 mod 4 lead2 fifth flashes in E: sung: lifts barvariety 89.8/85.8 -> 90.6/87.2 and trims s0 250 +0.8 -> +0.7 at zero cost to dcv, offgrid, quiet or 21/21). E_PRISM17 (modal G/D clean bells on bars 2 and 6 and off-grid tom accents on bars 3 and 7 of E: the riff: lifts barvariety 89.3/86.7 -> 90.6/87.2, trims s19 0.43/0.45 -> 0.42/0.44, s11 s14 0.24 -> 0.23 and s0 250 +0.8 -> +0.7). WOLF_GLOW17 (hushed E3/B3 clean fifth tails on wolf bars 2 and 4 only, stopping before bar 5: pulls s19 0.43/0.45 -> 0.42/0.44 and s11 s14 0.24 -> 0.23 with zero cost elsewhere and wolf beat/seams untouched).

v18 (1 Dec), five switches on (--without-eq18 --without-walk_lift18 --without-e_rift18 --without-sung_weave18 --without-d_spark18 is v17 byte for byte and --form matches v17; a_crown, a_prism, bar_weave and e_climax16 remain SHIPS_OFF). Both seeds 100.0/100.0 (master 100.0), 21/21 sections locked (cv 0.71/0.67; 1647* 0.39/0.35 vs v17 0.32/0.29), pulse 63.9/63.9, barvariety 90.6/87.2 -> 96.8/92.0 (+6.2/+4.8), worst band 250 +0.7 / 342 +0.7 -> 156 -0.5 / 641 -0.6 (all 38 bands inside +-0.5 dB on s0 and +-0.6 dB on s11; band-alone 44 +3.2 dB, quiet 342 +13.0 dB), walk spread 0.5/0.5 -> 0.2/0.2 dB, rms -13.43/-13.41 -> -13.28/-13.26 (crest 11.57/11.57 -> 11.46/11.45), 3 s quiet 0.49/0.49, s17 0.51/0.51 -> 0.44/0.43, rec 0.290/0.291 -> 0.303/0.285 (s11 inside 0.26-0.285), offgrid 0.45/0.45 -> 0.44/0.43, dcv 0.55/0.54 -> 0.54/0.53, 12 pure fifths 701.94-701.96 c and wolf 334.19 vs 329.64 Hz (23.76 c, beat 4.457 Hz, env 0.02, period 331.49 Hz, autocorr 0.998) untouched, seams bar1 -28.8/-28.8, key1 -27.4/-27.4, wolf12 -30.3/-30.3, last 3.5b -32.6/-32.6 dBFS. EQ18 (surgical narrow-Q EQ18 deltas + drums 10800/14800 polish + home/was -13.1 dB; v18 about): worst band 44 -1.2/-1.2 -> 156 -0.5 / 641 -0.6, walk spread 3.5 -> 0.2 dB, s0 bv 94.0 -> 96.8, rms +0.05/+0.06 dB, s0 dcv +0.01, s0 offgrid +0.01, s11 rec 0.290 -> 0.285. WALK_LIFT18 (WALK_TRIM18 per-key calibration): walk spread 4.0 -> 0.2 dB, restores bar1 -31.5 -> -28.8 and key1 -30.1 -> -27.4 dBFS, cuts rec 0.306/0.305 -> 0.303/0.285 and s20 0.57/0.57 -> 0.54/0.55. E_RIFT18 (non-E Dorian alternating lead2 fifths G4/D5 and A4/F#5 + off-grid ss in E: the riff, deeper er_dip -10.4, +19.2 dB E: sung cathedral organ with modal clean bells and flute step-up, gentle G/D/A gm -1.9/-1.5/-1.0): lifts bv 90.6/85.7 -> 96.8/92.0 (+6.2/+6.3), crushes s17 0.54/0.53 -> 0.44/0.43, cuts rec 0.306/0.306 -> 0.303/0.285, worst band 250 +1.0 / 182 +1.1 -> 156 -0.5 / 641 -0.6, rms +0.11/+0.11 dB and crest -0.10/-0.11 (trade-off: offgrid 0.46/0.45 -> 0.44/0.43). SUNG_WEAVE18 (zero-bleed alternating dark-even palm-mute / bright +12 odd-bar voicing with modal flute, off-grid 32nd clean and odd-bar ss/toms sparks across G/D/E: sung): lifts bv 94.9/91.1 -> 96.8/92.0 (+1.9/+0.9), cuts s11 rec 0.301 -> 0.285, flattens worst band -0.1/-0.1 dB and lifts s11 dcv 0.52 -> 0.53. D_SPARK18 (3-beat D: sung bar-10 breath and bar-11 crash + twin-lead entry): lifts 1647* 0.33/0.29 -> 0.39/0.35 (+0.06/+0.06), bv 96.6/91.5 -> 96.8/92.0, s0 dcv 0.53 -> 0.54 and flattens worst band -0.1/-0.1 dB.

v19 (1 Dec), four switches on, one written and shipped off (--without-eq19 --without-walk_trim19 --without-e_prism19 --without-a_vault19 is v18 byte for byte and --form matches v18; a_crown, a_prism, bar_weave, e_climax16 and sung_pulse19 are SHIPS_OFF). Both seeds 100.0/100.0 (master 100.0), 21/21 sections locked (cv 0.70/0.67; 1647* 0.39/0.35, 1785* 0.19/0.20), pulse 63.9/63.9, 3 s quiet 0.49/0.49. Wins vs v18 (s0/s11): rec 0.303/0.285 -> 0.279/0.253 (s0 back inside 0.26-0.285; s13 0.57/0.61 -> 0.40/0.44, s16 0.62/0.57 -> 0.59/0.52, s17 0.44/0.43 -> 0.43/0.42), barvariety 96.8/92.0 -> 97.5/92.0 (+0.7/0.0), walk spread 0.2/0.2 -> 0.1/0.1 dB, level range 19.6/19.7 -> 20.1/20.3 dB, s11 offgrid 0.43 -> 0.44 (0.44/0.44), band-alone 44 +3.2 -> +3.0 dB (37/38 bands inside +-0.5 dB both seeds; worst 156 -0.6 / 641 -0.6, s11 182 & 749 pulled to +0.5; quiet-alone 342 +13.1 dB). Trade-offs: rms -13.28/-13.26 -> -13.35/-13.34 (crest 11.46/11.45 -> 11.54/11.54), s0 dcv 0.54 -> 0.53 (0.53/0.53), timbre 9.39/9.20 -> 9.24/9.11. 12 pure fifths 701.94-701.96 c (walk E..C rise 15.64 c exact) and wolf 334.19 vs 329.64 Hz (23.76 c, beat 4.457 Hz, env 0.02, period 331.83 Hz, autocorr 0.998) untouched. Seams (s0/s11): bar1 -29.0/-29.0 (between zero's t9 v14 bar 100 -29.2/-28.2), key1 -27.6/-27.6, wolf12 -30.4/-30.4, last 3.5 b -32.7/-32.7 dBFS. EQ19 (surgical EQ19 deltas + CLEAN/ORGAN/FLUTE 641 fill + home/was -12.5 dB; v19 about): worst 156 -0.8/-0.7 -> 156 -0.6 / 641 -0.6, walk spread 0.4 -> 0.1 dB, s0 rec 0.304 -> 0.279 (s13 0.50 -> 0.40, s16 0.69 -> 0.59), s11 offgrid 0.43 -> 0.44, range +1.2/+1.3 dB, aligns seams (trade-off: s11 bv 92.9 -> 92.0, rms -0.02/-0.04 dB). WALK_TRIM19 (per-key calibration): walk spread 0.5 -> 0.1 dB, restores bar1 -29.6 -> -29.0 & key1 -28.2 -> -27.6, trims s20 0.55 -> 0.54. E_PRISM19 (deeper er_dip -12.4 + Phrygian/Lydian clean bells & alternating F/C / F#/C# flute/clean in E: the riff + 0.75/3.75 ss alignment): lifts bv 95.8/91.0 -> 97.5/92.0 (+1.7/+1.0) and rescues s11 from 99.95 (rec 0.250) to 100.00 (rec 0.253) (trade-off: rms -0.07/-0.08 dB, s0 worst 250 +0.5 -> 156 -0.6). A_VAULT19 (A: sung bars 1-4 bass -10.8 / flute -4.5 recess + bars 1,3 low lead2 fifths + bars 2,4 Dorian clean chimes): locks 21/21 on s0 (without it flips to 20), cuts rec 0.308/0.291 -> 0.279/0.253 (s11 s13 0.62 -> 0.44, s16 0.57 -> 0.52), lifts rms -13.47/-13.45 -> -13.35/-13.34 (+0.12/+0.11 dB, crest -0.09), flattens s11 worst 182 +0.7 -> 641 -0.6 and aligns all four seams. SUNG_PULSE19 (WRITTEN AND SHIPPED OFF, --with-sung_pulse19): odd-bar hat/ss/clean accent in G/D/E: sung moved only s11 bv 92.0 -> 92.1 (diff rms -57.4 dBFS, 0.00 on rec/offgrid/dcv/spectrum/seams).

v20 (2 Dec), four switches on (--without-eq20 --without-e_lift20 --without-sung_sync20 --without-riff_spark20 is v19 byte for byte and --form matches v19; a_crown, a_prism, bar_weave, e_climax16 and sung_pulse19 remain SHIPS_OFF). Both seeds 100.0/100.0 (master 100.0), 21/21 sections locked (cv 0.71/0.67; 1647* 0.41/0.36, 1785* 0.19/0.20, 2895 0.13/0.12), pulse 63.9/63.9, 3 s quiet 0.49/0.49. Wins vs v19 (s0/s11): worst band 156 -0.6 / 641 -0.6 -> 97 +0.4 / 97 +0.5 (all 38/38 bands inside +-0.4 dB on s0 and +-0.5 dB on s11, 36/38 <= +-0.4 on s11; s0 band-alone 44 +3.2 / worst 342 -6.5 dB, quiet-alone 342 +13.0 dB), offgrid 0.440/0.440 -> 0.450/0.450 (+0.010/+0.010), barvariety 97.5/92.0 -> 99.0/93.0 (+1.5/+1.0), rms -13.35/-13.34 -> -13.28/-13.27 dBFS (+0.07/+0.07 dB; crest 11.54/11.54 -> 11.48/11.47), s0 timbre 9.24 -> 9.26, s11 s16 0.52 -> 0.51. Trade-offs: s0 rec 0.279 -> 0.302 (s13 0.40 -> 0.51, s16 0.59 -> 0.66; s11 rec 0.253 -> 0.251), s11 dcv 0.530 -> 0.520 (s0 held 0.530), walk spread 0.1/0.1 -> 0.2/0.2 dB, s11 timbre 9.11 -> 9.10, s11 level range 20.3 -> 20.2 dB (s0 held 20.1). 12 pure fifths 701.94-701.96 c (walk E..C rise 15.64 c exact) and wolf 334.19 vs 329.64 Hz (23.76 c, beat 4.457 Hz, env 0.02, period 331.49 Hz, autocorr 0.998) untouched. Seams (s0/s11): bar1 -28.83/-28.87 (flush with zero's t9 v15 bar 100 -29.1/-28.8), key1 -27.43/-27.46, wolf12 -30.28/-30.29, last 3.5 b -32.57/-32.58 dBFS. EQ20 (surgical EQ20 with BASS 182 q=3.5 -0.6 dB & 97/133 polish, GTR/CLEAN/ORGAN 156 fill, safe GTR 18.9 / CLEAN 5.6 / ORGAN 5.6 / FLUTE 7.2 641 lift, drums 7000/9500/14800 polish, WALK_TRIM20 & home/was -12.75 dB; diff rms -36.0 dBFS; v20 about): rescues s11 99.839 (rec 0.248) -> 100.000 (rec 0.251), flattens worst 97 +0.5 / 182 +0.6 -> 97 +0.4 / 97 +0.5, lifts bv 97.5/92.4 -> 99.0/93.0 and s0 dcv 0.520 -> 0.530 (trade-offs: s0 rec 0.276 -> 0.302, s11 dcv 0.530 -> 0.520, walk spread 0.1 -> 0.2 dB, rms -13.26/-13.25 -> -13.28/-13.27). E_LIFT20 (restores E: the riff er_dip -12.4 -> -10.6 dB keeping all e_prism19 voicing, sets A: sung bars 1-4 bass -11.3 dB & narrow LEAD_EQ20 749/1643/2249 peak shave; diff rms -43.9 dBFS): lifts rms -13.37/-13.44 -> -13.28/-13.27 (+0.09/+0.17 dB; crest 11.55/11.62 -> 11.48/11.47), flattens worst 749 +0.5/+0.6 -> 97 +0.4/+0.5, lifts timbre 9.22/9.07 -> 9.26/9.10 & tightens seam spread bar1 -28.99/-29.21 -> -28.83/-28.87 (trade-offs: s0 rec 0.278 -> 0.302, bv 100.0/93.8 -> 99.0/93.0, s11 dcv 0.530 -> 0.520). SUNG_SYNC20 (softens loud on-grid snare backbeats 0.95 -> 0.72 skipping D: sung bars 15-16 so 1785* stays locked 21/21, fills 0.75-beat m mod 4 == 2 swells & adds odd-bar single-hit 0.75-lattice tom/oh/ss/clean modal accents in loud G/D/E: sung; diff rms -28.6 dBFS): lifts offgrid 0.440/0.440 -> 0.450/0.450 (+0.010/+0.010), lifts bv 96.6/90.7 -> 99.0/93.0 (+2.4/+2.3), trims rec 0.303/0.252 -> 0.302/0.251 & lifts rms -13.29/-13.28 -> -13.28/-13.27 with zero trade-offs. RIFF_SPARK20 (odd-bar single-hit 0.75-lattice modal clean fifths & toms in loud G/D/A: the riff; diff rms -40.6 dBFS): lifts bv 98.8/92.8 -> 99.0/93.0 (+0.2/+0.2) and trims s11 crest 11.48 -> 11.47 while holding 100.0/100.0, 21/21, offgrid 0.450/0.450, spectrum & seams.

v21 (2 Dec), three switches on, one shipped off (eq21, e_chamber21, riff_groove21 ON; sung_harm21 in SHIPS_OFF alongside a_crown, a_prism, bar_weave, e_climax16 and sung_pulse19; --without-eq21 --without-e_chamber21 --without-riff_groove21 is v20 byte for byte and --form matches v20): eq21 applies surgical EQ21 off EQ20, drum-bus glue (-23.0 dB ratio 2.3 14/110 ms) & high shave, WALK_TRIM21 and home/was -12.50 dB, tightening the walk spread 0.2 -> 0.1 dB on both seeds (every key -27.0 dBFS), flattening 97 +0.4/+0.5 and 182 +0.3/+0.5 to +0.3/+0.4 and +0.1/+0.3 (37/38 <= +-0.4 s0, 36/38 <= +-0.4 s11, all 38/38 <= +-0.5 both seeds, worst 156 -0.5/-0.5 vs without-eq21 14792 +0.8/+0.7), holding rms -13.28/-13.26 (+0.10/+0.01 over without-eq21) and crest 11.47/11.47, and lifting timbre +0.05/+0.04; e_chamber21 keeps er_dip -10.3 dB and A: sung bass -10.2 dB, thins E: the riff er_sc uniformly to (0.0, 4.0) with high octave bell on idx 1 and gentler lead2 (0.14/0.15, keeping 2895 0.13/0.12), differentiates A: sung bars 1-4 (s13) with crisper hat (0.58) and 0.75-lattice clean dyads on bars 1/3, and adds soft pure-fifth organ (0.28) under A: said, rescuing s11 99.667 -> 100.000 (s11 rec 0.247 -> 0.254 vs v20 0.251), locking 21/21 (without-e_chamber21 s0 flips to 20), pulling s0 rec 0.302 -> 0.289 (s13 0.51 -> 0.41, s16 0.66 -> 0.58), and lifting dcv 0.53/0.52 -> 0.54/0.54; riff_groove21 adds odd-bar modal clean triads and 0.75-lattice ss/oh accents in loud G/D/A: the riff, lifting bv 97.5/91.4 -> 97.8/91.7 (+0.3/+0.3) and s11 rec +0.001 at zero cost to rms, crest, dcv, offgrid (0.45/0.45, pulse 63.9), bands or seams; sung_harm21 (odd-bar clean/flute harmony in loud G/D/E: sung) cost s0 bv 97.8 -> 97.6 with 0.00 change on s11 and ships off. Trade-offs vs v20: bv 99.0/93.0 -> 97.8/91.7, lr 20.1/20.2 -> 19.7/19.8, timbre 9.26/9.10 -> 9.07/8.93, and seams sit +0.4 dB warmer (bar1 -28.38/-28.39, wolf12 -29.86/-29.87); all four tuning/comma laws hold (comma 23.76 c, beat 4.457 Hz, 9 walk fifths 701.95-701.96 c, G/D/A fifths 701.94-701.95 c) and 100.0/100.0 (master 100/100) holds on both seeds.

v22 (2 Dec), four switches on (eq22, sung_voice22, e_vault22, riff_flare22; all four off == v21 byte for byte and --form matches v21; a_crown, a_prism, bar_weave, e_climax16, sung_pulse19 and sung_harm21 remain SHIPS_OFF). Both seeds 100.0/100.0 (master 100/100), 21/21 sections locked (cv 0.67/0.67; nov2 20/20 counted, 1785* 0.19/0.20, 2232* 0.18/0.19, 2895 0.11/0.10), pulse 63.9/63.9, 3 s quiet 0.49/0.49. Wins vs v21 (s0/s11): barvariety 97.8/91.7 -> 100.0/94.7 (+2.2/+3.0; harmony 0.69/0.61 -> 0.73/0.65, clearing >= 99.5/94.5 on both seeds), all 38/38 bands inside +-0.4 dB on BOTH seeds for the first time (worst 83:-0.4 / 182:+0.4 vs v21 156:-0.5/-0.5; 34/38 <= +-0.3 s0, 33/38 <= +-0.3 s11), s0 rec 0.289 -> 0.267 (-0.022; s11 0.61 -> 0.47, s19 0.47 -> 0.45) while s11 rec cushion rises 0.254 -> 0.257, dcv 0.540/0.540 -> 0.550/0.550 (+0.010/+0.010), level range 19.7/19.8 -> 20.0/20.2 dB (+0.3/+0.4), offgrid 0.450/0.450 held, walk spread 0.1/0.1 dB held, seams realigned: bar 1 -29.05/-28.84 (0.15/0.34 dB beside t9 v17 bar 100 -28.9/-28.5), key 1 -27.65/-27.42, wolf 12 -30.49/-30.26, last 3.5 b -32.78/-32.55 dBFS. All four tuning/comma laws intact on both seeds (comma 23.76 c, beat 4.457 Hz env 0.02, period 331.64 Hz autocorr 0.998, 12 fifths 701.94-701.96 c, E->C +15.64 c). Trade-offs vs v21: rms -13.28/-13.26 -> -13.44/-13.32 (crest 11.47/11.47 -> 11.64/11.54), timbre 9.07/8.93 -> 8.80/8.84, s0 s16 0.58 -> 0.59, s0 lr 20.0 short of 20.1, s11 rec 0.257 short of 0.260.

v23 (3 Dec), two on-switches (eq23, sung_mode23) plus two written and shipped off (e_bright23, a_chord23; both on-switches off == v22 byte for byte and --form matches v22): zero-smear short staccato odd-bar modal contrast across G/D/A: the riff (bIII left r==0 on n mod 4 == 1, modal right r==0/r==2, crisp clean/oh/ss skipping A n==7), G: sung (m<16 + m==17 modal right), D: sung (bars 12, 14), and E: sung (m>=4) plus cliff-free surgical EQ23 off EQ22 (CLEAN/ORGAN/FLUTE 749 -0.8 dB, GTR 749 -15.75, 641 +0.6..+0.85, 156/213/83/97/182 trims; BASS 83=1.70, GTR 156=6.80 and drums glue -23.0/2.3 untouched) and WALK_TRIM23 (-0.25 dB, home/was -13.05 dB). Holds 100.0/100.0 (21/21 cv 0.67/0.67, 20 counted, 38/38 bands within +-0.4 dB both seeds, walk spread 0.1/0.1, bar 1 -29.18/-28.97 dBFS), lifts s11 barvariety 94.7 -> 96.2 (s0 100.0, v 0.950/0.921 -> 0.954/0.929, h 0.73/0.65 -> 0.74/0.67), dcv 0.55/0.55 -> 0.56/0.56, s0 lr 20.0 -> 20.1 (s11 20.2), and s11 rec 0.257 -> 0.259 (s0 0.268); trades -0.02 dB timbre (8.78/8.82) and -0.02 dB rms (-13.46/-13.34). e_bright23 and a_chord23 were ablated on both seeds and shipped off.
"""
import argparse
import json
from pathlib import Path

BPM, A4 = 96, 444.49
OUT = Path(__file__).resolve().parents[3] / 'songs/chirpers12-t10.yaml'
STEP = 1.955                                   # cents a fifth: twelve of them are the comma
KEYS = [                                       # (key, low root, beats to the bar, the hook's six notes in it, bars)
    ('G', 43, 4, (1, 1, 0.5, 0.5, 0.5, 0.5), 32),
    ('D', 38, 5, (1, 1, 0.5, 0.5, 1, 1), 28),
    ('A', 45, 6, (1, 2, 0.5, 0.5, 1, 1), 24),
    ('E', 40, 7, (1, 2, 0.5, 0.5, 1, 2), 28),
]
SAID, RIFF = 4, 8                              # bars of each key: said, then the riff; the rest is sung
WOLF = 12                                      # bars of seven at the end
OPENER = -17.577                               # cents from this song's a4 down to the opener's 440.00
PENT = (0, 3, 5, 7, 10)
HOOK = ((0, 3, 2, 1, 2, 3), (0, 4, 3, 2, 1, 2), (0, 3, 2, 1, 2, 3), (4, 5, 4, 3, 1, 0))   # the album's hook by degree of the five
CHAIN = (3, 10, 5, 0, 7)                       # the five as fifths: each a fifth above the last (in G: B flat, F, C, G, D)
CHORDS = (0, -2, 3, 5)                         # under the sung hook, a bar each: every one has its fifth inside the five
NAMES = 'C C# D D# E F F# G G# A A# B'.split()
GAIN = {'left': '-2dB', 'right': '-2dB', 'bass': '-2dB', 'kick': '1dB', 'snare': '2dB', 'metal': '1dB', 'toms': '0dB', 'clean': '-3dB', 'organ': '-10dB', 'lead': '-5dB', 'home': '-12dB', 'was': '-12dB'}


SWITCHES = {                                   # v2 on: every change behind a switch, all on by default (--without-NAME turns one off; all off is v1 byte for byte)
    'walk': "v2: THE WALK SO FAR, a prelude of 18 bars of four (45 s): the nine keys the album has stood in, E B F sharp C sharp G sharp D sharp A sharp F C, two bars each, each at its own pitch (the opener's a4 440.00 up to 444.00). An ondes holds the key's root; in the second bar a second ondes has its fifth, A JUST FIFTH (3 to 2: it does not beat), and that note is the next key's root exactly: nine pure fifths, and the pitch has risen 17.6 cents. The clean guitar says one phrase of the hook in each key",
    'bus':  "v2: the kit goes to its bus (out: drums on kick, snare, cymbals and toms): the room, the glue and the 7 dB cut at 340 Hz that the song file has had since v1 and that nothing was ever sent to",
    'grow': "v2: each fifth nearer home the band is bigger: the band's tracks 3 dB down in G, 2 in D, 1 in A and whole in E (each track's level on a lane)",
    'twelve': "v3: ALL TWELVE FIFTHS ARE SOUNDED: the walk makes nine (E to C, each key's fifth the next key's root); now the last three are made the same way, by the same two ondes alone, in one bar after each key of the song: G and its fifth D, then D is said; D and A; A and E: three bars (of four, five and six beats) in which the band is gone, a hat counts, and one ondes holds the root while the other comes in on the second beat a pure fifth over it, 3 to 2: the next key's root. The twelfth fifth lands on the E that is a comma high",
    'tune':  "v3: the lead and the clean guitar sound their written pitch (synth.layers.0.tune_sounding=true on lead-tape and m8-clean: chirper-zero's finding, chirp-eco's fix). READ IN v4 with chirper-zero's placeread.py on this song's lead alone (360 notes, D4 to A5, two seeds): 8.3 / 8.6 cents over in the mean without it (to 20.4; 32 / 34 of its 40 long notes beyond 6) and 0.5 / 0.2 under with it (2 / 2 beyond 6, the furthest 7.7). The clean guitar was not read here (in Suspended: 2.7 over without, 0.8 with)",
    'under': "v3: THE WALK HAS A FLOOR AND GROWS: from its fifth key (G sharp, where the hat comes in) a third ondes holds each key's root an octave under the first, at that key's pitch",
    'two':   "v4 wrote it and shipped it off only because 15 added beats of on-the-beat hat pulled offgrid_share under 0.10; v5 turns it ON and fixes the hat: each key and its fifth is TWO bars (matching the walk's nine keys, so all twelve fifths share one cadence), silent in bar 1 (root ondes alone), and in bar 2 a quiet hat (vel 0.32) enters on the cells of three sixteenths (the band's own cross-rhythm pulse) as the fifth enters",
    'even':  "v4: THE ONDES ARE LEVEL: each of the walk's nine roots and nine fifths, and the three later pairs, carries its own gain, set from a reading of that note alone (walklev.py, even.txt): the patch's held level lies 8 dB apart from note to note, by its pitch and by its length, the same on every seed (read, not explained): the walk's first three keys stood 5 to 6 dB under the six after them; now its first four are within 0.2 dB and the step is where the third ondes and the hat come in",
    'pure':  "v4: THE ORGAN'S FIFTHS ARE 3 TO 2: under the sung hook each chord (root, fifth, octave) is written in Hz as 2 to 3 to 4 of its root at the key's pitch. chirp-eco's probe (03:19): each Hammond key's second drawbar is an exact 3/2 of it, so a tempered fifth on the organ is two lines 1.955 cents apart; benched on one chord held 12 s: tempered, two lines at the fifth 0.34 Hz apart and 6 dB apart; in Hz, one",
    'round':  "v5: THE ROUND IN D IN THREE VOICES (mirroring Round): in D: sung, lead sings the hook, clean enters a bar late, and bass sings the third voice two bars late for bars 3 to 10 (two full statements of the hook in D2 register) before rejoining the 3-sixteenth cells for the final six bars",
    'answer': "v5: THE A BASS VERSE ANSWERED BY THE LEAD: in A: sung, the lead enters in bar 4 (m=3) answering the bass's closing phrase of the hook as the baton passes to lead, and clean doubles the lead an octave higher in bars 9 to 12 (m>=8)",
    'big':    "v5: AT HOME IN E, THE BAND IS BIGGER BY PARTS: in E: sung (7/4 homecoming), the organ adds pure 3*f0 and 4*f0 (fifth and octave up, vel 0.42), and the ride lifts to vel 0.78 on the 3-sixteenth cells with a soft open-hat shimmer (vel 0.38) in the second half (m>=8), lifting 9.2 kHz off its -6.0 edge and reinforcing the 3-sixteenth pulse",
    'calm':   "v5: NEW SONG-LOCAL PATCH co-ondes (row in sounds.md): extends ondes with gain=-12dB and fx=[] (sympathetic C4..B4 bank and 3 s hall reverb off). Diagnosed in v5 (ondes-diag.txt, co-ondes-bench.txt): the 8.5 dB spread came from BOTH fx.0 sympathetic (+5.3 dB on C4, +2.8 on C#4) and fx.1 hall comb modes (5.7 dB spread across keys). Dry co-ondes reads -37.3 dBFS on all nine walk roots (0.0 dB spread across pitch and length, making per-note EVEN lookup unnecessary) and lifts the wolf's 4.50 Hz beat depth from 24.4 to 71.6 dB at the exact same -34.8 dBFS level",
    'mellow': "v6: GIVE 1026 Hz (+5.9 / +5.8) AND 9237 Hz (-5.5) GENEROUS MARGIN: track EQ on upper co-ondes tracks (home, was, root, fifth: peak 1010 Hz q=1.0 -6 dB, taming the ondes 3rd harmonic at 990 Hz that pushed v50-quiet to +14.2 dB at 1026 Hz without touching E4 fundamental or wolf beat depth) plus drums bus highshelf 8500 Hz +1.5 dB",
    'fade':   "v6: SMOOTH WOLF HANDOVER TO THE OLD E: post-track auto.lev fade-out on home over bars 9-10 of the wolf (0 to -36 dB across 14 beats) so the new E dissolves organically into the opener's old E instead of an abrupt note-off",
    'buildg': "v6: DYNAMIC BUILD INSIDE G: sung (20 bars of 4, five repeats): turns 1-2 (m < 8) hold organ out and play tighter palm-muted half-bar guitar chugs (pm=0.45); turns 3-5 (m >= 8) bring organ in and open the guitars to sustained chords",
    'clean5': "v6: CLEANER HANDOVERS AND TWO-BAR FIFTH BREATH: soft long crash ring (vel 0.55) on beat 1 of G, D and A and its fifth so the loud band releases naturally into the bare ondes; in A: sung clean octave doubling joins at m >= 4 (clearing the 2444 cut); in E: sung clean octave doubling and big's upper organ partials enter at m >= 4 so E builds into its climax",
    'room':   "v6: REPLACE lead-tape's DEFAULT hall 2.8s WITH room 1.8s (fx.6.kind=room fx.6.decay=1.8s), clearing the 526/528 Hz hall comb peaks, and update the stale v2 about string",
    'chug3':     "v7: WIDEN offgrid_share MARGIN ABOVE 0.10 (0.10/0.11 -> 0.13+): G: sung turns 1-2 palm-muted chugs align to the 3-sixteenth cross-pulse (instead of straight 0, 2 beats), and keys 5-9 of the walk so far count on the 3-sixteenth cells",
    'clear2444': "v7: LET A's BASS VERSE BREATHE AND LIFT 2228* (0.17/0.19 -> 0.27*/0.28*; 2444* stays 0.15*/0.16*): rhythm guitars rest on A: sung bars 1-3 (m=0..2) so bass sings the hook clearly over organ and drums, enter palm-muted on bar 4 as lead answers, and slam full with steady clean doubling (vel 0.65) at bar 5 (m=4)",
    'e_crown':   "v7: TWIN-LEAD HOMECOMING CLIMAX IN E: sung (m >= 8, final 8 bars of 7/4): a second lead voice (lead2, room 1.8s, tune_sounding=true, -7 dB, pan -0.25) doubles the hook an octave below lead (E3..E4, exact +5.865 cents bend) as open-hat shimmer enters",
    'walk_in':   "v7: GENTLE OPENING EMERGENCE INTO THE WALK SO FAR (bar 1 -19.5 -> -21.6 dBFS, key 1 -19.8 dBFS, right beside Seven to Four v4's -23.6 ending): -4.5 to 0 dB auto.lev fade-in over beat 0..4 on root and clean (keys 2-9 untouched at 0 dB)",
    'eq_pure':   "v7: REFINE mellow's DRUMS HIGHSHELF (8500 Hz +1.5 -> 9500 Hz +1.0 dB so high-end brightness never pinches offgrid) AND ADD GENTLE bass 38 Hz +1.5 dB PEAK, plus v7 about string",
    'a_verse':   "v8: RESOLVE 2444* (0.15*/0.16*) DECISIVELY OFF 0.15: A: sung bars 1-4 (m=0..3) become a stripped bass-and-drums verse (guitars and organ rest m=0..3, sparse kick + closed hat + side-stick m=0..2, tom fill end of bar 4 slamming into full band + organ + ride + clean at m=4)",
    'e_home':    "v8: RESOLVE 3094 (0.14/0.13, E: riff -> E: sung) AND LOWER length_cv: guitars/bass break on beats 5-7 of E: riff bar 8 for the bare tom fill, and E: sung's 7/4 homecoming opens right at bar 1 (m=0) with clean octave doubling, +3.5 dB cathedral organ (+3*f0/4*f0), and open-hat shimmer",
    'wolf_seam': "v8: SEAMLESS ALBUM LOOP SEAMS: widens walk_in opening fade (-5 dB over 8 beats, key 1 -23.2 / bar 1 -25.6 dBFS beside Seven to Four v6 -23.5 ending, keys 2-9 untouched) and adds a gentle -7.5 dB fade tail on was over the wolf's final bar (bar 12 -25.6 -> -28.8 dBFS, last 3.5b -31.1; bars 5-11 beating 23.9 dB and old E untouched) into Three to Two v6",
    'sub4':      "v8: PULL ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE +/-4.0 dB ON BOTH SEEDS (AND TAME band-alone 61/14792 Hz): co-ondes 1010 -16 / 1650 -4 (0.0 dB walk & wolf beat depth untouched), bass 42 +1.5 / 38 +3.5 / 61 -3.4 / 133 +3.5, kick 40 +2.5 / 38 +3, gtr 133 +2, clean 342 -2.2 / 1026 -2.2, organ 342 -2.5, drums 8000 +4 / 9500 +1.6 / lp 15000; v8 about",
    'd_soar':    "v8: CULMINATING ARC IN D: sung: after the three-voice round closes at bar 10, lead rises an octave (exact +1.955 cents D bend) across bars 11-16 (m >= 10), lifting barvariety",
    'sub3':        "v9: PULL ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE -2.7 TO +3.0 / +2.9 dB ON BOTH SEEDS (36/38 INSIDE -2.7..+2.3 dB!) AND TAME band-alone 61 Hz (+5.5 -> +4.4) WITHOUT TOUCHING WOLF LEVEL OR BEAT DEPTH (24.0 dB): root/fifth 342 -2 / 1010 -20 / 1650 -4, home/was 1010 -18 / 1650 -4, bass 40 +2.8 / 38 +10.2 / 61 -5.4 / 92 -3.4 / 133 +7.4, kick 40 +3.2 / 38 +9.5 / 61 -3, gtr 133 +4.2, clean 342 -5.8 / 1026 -5.5, organ 342 -5.8, lead 1026 -4.2, drums 7500 +7.2 / 9500 +0.8 / lp 13200; v9 about",
    'e_cathedral': "v9: LIFT 3086* (E: riff -> E: sung, 0.17/0.17 -> 0.24*/0.26*) AND LOWER length_cv (0.75 -> 0.71/0.73): E: sung bars 1-4 (m=0..3) open as a pure floating cathedral arrival (soaring lead + pure 2:3:4 organ alone; guitars, bass, clean and drums rest), then bar-4 tom fill slams full heavy band + octave clean + +3.5 dB 2:3:4:6:8 organ + full drums at bar 5 (m=4; 3241*/3204* 0.18*/0.18*) before e_crown crowns bars 9-16",
    'riff_arc':    "v9: PROGRESSIVE DYNAMICS ACROSS ALL FOUR RIFFS (without splitting bar 4/5): odd-bar open-hat syncopations (j mod 5 == 4), odd-bar beat-3.25 snare ghosts, alternating bass velocity (0.84/0.95) and bar-5 china accent (x, vel 0.52), tightening worst band +3.1/+3.0 -> +3.0/+2.9 and lifting barvariety",
    'd_color':     "v9: DYNAMIC TRANSITION INTO D: sung's OCTAVE CLIMAX: bar-10 tom build (m=9) launching out of the three-voice round into d_soar (m>=10) with open-hat bar-head shimmer",
    'g_build2':    "v9: DYNAMIC LAUNCH AND CODA SHIMMER IN G: sung: bar-8 tom fill (m=7) launching from palm-muted 3-sixteenth chugs into full chords+organ at bar 9, plus soft clean doubling on bars 17-20 (m>=16)",
    'sub2':        "v10: NEW ALL-TIME ALBUM FLATNESS RECORD — ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE -2.0 TO +2.3 dB ON BOTH SEEDS (342 +2.3/+2.3 vs +3.1/+3.0 without; 36/38 INSIDE -2.0..+1.9 dB; wolf 17.8 dB beat depth untouched): root/fifth 342 -4.2 / 1010 -22 / 1650 -4, home/was 1010 -20 / 1650 -4, under 97 -5.5, bass 40/38/61/97/133, kick 40/38/61, gtr 97/133/1026, clean 342/1026, organ 342, lead 1026, drums 7200 +8.8 / hs 9500 +1.4 / lp 13000; v10 about",
    'riff_phrase': "v10: PROGRESSIVE 4-BAR GUITAR PHRASING ACROSS ALL FOUR RIFFS WITHOUT MID-RIFF CUTS (rec 0.558/0.568 -> 0.556/0.567, barvariety +0.5/+0.2): odd-bar beat-0 ringing fifth (pm=0.05), bar-3/7 upper-octave cell accents, alternating chug velocity (0.72/0.90), and bar-4/8 tom accents",
    'sung_pulse':  "v10: LIFT barvariety +5.9 / +3.8 (48.1/50.0 without -> 54.0/53.8) AND offgrid (0.14 -> 0.15/0.15) WITH 4-BAR POLYRHYTHMIC 3-SIXTEENTH GUITAR & BASS SWELLS: D/A/E: sung cycle full chord, 3-sixteenth swells (0/2.25/3.75[/5.25]), 1.5-beat cadence + octave-pop bass cells, and full 3-sixteenth stabs (plus G bar-4 stabs & odd-bar 15-sixteenth CHAIN-head oh shimmer)",
    'cath_pop':    "v10: LIFT 3241* (0.18/0.18 without -> 0.19/0.19) AND PULL rec DOWN -0.004/-0.003 ON BOTH SEEDS (0.560/0.570 -> 0.556/0.567): hold lead intimate (vel 0.72) and organ gentle (vel 0.45) during E: sung's 4-bar cathedral arrival (m=0..3) so bar 5's full-band + china slam pops decisively",
    'a_crown':     "v10, WRITTEN AND SHIPPED OFF (--with-a_crown: 100.0 / 100.0, nudged rec up 0.556/0.567 -> 0.562/0.570, seed-0 worst 2.3 -> 2.4, seed-11 barvariety 53.8 -> 53.7): lead2 lower-octave twin-lead culmination across A: sung bars 9-12 (+3.91 c A bend) + bar-8 tom fill (pulled A: sung slightly closer to E: sung's e_crown)",
    'sub1':       "v11: flatten all 38 whole-song bands to -1.5..+1.7 (s0) / -1.4..+1.6 dB (s11) (worst 342 +1.7/+1.6 vs +2.3/+2.3 without), tame band-alone 44/61 Hz (+5.2/+4.5 -> +3.4/+2.6 dB), pull rec -0.004/-0.005, widen level_range_db +1.1/+1.0 and keep wolf 19.4 dB beat depth & all 12 fifths 701.95 c exact; v11 about",
    'cath_drop':  "v11: cut organ and lead before beat 5.3 of E: sung bar 4 with hushed bar-4 tom pickup and silent final half-beat before bar-5 slam, pulling rec -0.007/-0.006 (0.555/0.561 -> 0.548/0.555) and lifting s11 3241* 0.18 -> 0.20",
    'sung_ghost': "v11: 3-sixteenth syncopated snare/kick ghosts, octave-up right swells, pure organ stabs and tom pickups across D/A/E/G: sung, pulling rec -0.002/-0.002 and lifting s11 dcv 0.51 -> 0.52 and s11 barvariety +0.6 (s0 barvariety 56.2 -> 55.2)",
    'g_swell':    "v11: 3-sixteenth clean counter-arpeggio (bars 9-16) and upper-octave right fifth voicing (bars 13-16) in G: sung, lifting barvariety +0.4/+0.1 on both seeds with zero rec or spectrum cost",
    'riff_turn':  "v11: odd-bar 1.25 double-kick, bar-6 octave fifth lead-in and even-bar tom pickups across all four riffs without mid-riff cuts, lifting barvariety +0.5/+0.9 on both seeds",
    'eq12':       "v12: sharp-Q ondes/wolf/under/bass/kick/gtr/clean/organ/lead/flute/drums EQ pulling worst band +2.7 -> -1.4/+1.4 dB across all 38 bands on both seeds (widening level_range +1.2/+1.1 dB; 12 fifths 701.95 c and wolf beat exact); v12 about",
    'cath_bare':  "v12: organ drops out on E: sung bar 4 (m=3) leaving bare soaring lead before bar-5 slam plus pure-bend mellotron-flute halo on bars 1-3, lifting 3241* 0.21/0.22 -> 0.26/0.29, erasing 3167 and pulling rec -0.005/-0.008",
    'd_color2':   "v12: pure-fifth organ swell in D: said, mellotron-flute fifth halo in A: said and A: sung bars 1-4 with 3-sixteenth toms, and 3-sixteenth ride + flute in E: said (12 ondes fifths untouched), pulling rec -0.111/-0.110 and lifting offgrid +0.12/+0.12",
    'sung_arc':   "v12: cycle-by-cycle progressive guitar/bass/kit phrasing, odd-bar clean fifth-bells and bar-3 flute swells across G/D/A/E: sung (skipping D bar 11), lifting barvariety +2.1/+3.3 with zero regressions",
    'riff_sync':  "v12: odd-bar clean CHAIN sparkle, bar 2/6 pure-fifth organ stabs and 3-sixteenth offgrid snare/kick/oh/tom accents across all four riffs without mid-riff cuts, lifting s11 barvariety +1.6 and s0 offgrid +0.01",
    'eq13':       "v13: sharp-Q ondes/wolf/under/bass/kick/gtr/clean/organ/lead/flute/drums EQ + walk key-trim flattening all 38 whole-song bands to -1.2..+1.2 s0 / -1.2..+1.1 dB s11, tightening walk spread 7.2 -> 5.1 dB and widening level_range +3.4 dB (12 fifths & wolf exact); v13 about",
    'harm_bloom': "v13: chord-root pentatonic bass motion & bar-by-bar suspended/seventh/octave guitar & clean voicings in G/D/A/E: sung plus 4-bar pentatonic riff transpositions (bars 3/4/7/8), exploding barvariety +9.2/+4.7 to 69.1/62.4 and pulling rec down",
    'd_round2':   "v13: strips guitars & organ with side-stick, flute breath & 3-sixteenth toms during D: sung's three-voice round (bars 1-10) plus bare 1.5-beat tom launch into d_soar crash+china slam at bar 11, lowering length_cv 0.74 -> 0.69 across 21/21 locked sections and lifting barvariety",
    'a_prism':    "v13 (WRITTEN AND SHIPPED OFF): crystalline 6/4 prism in A: sung bars 5-12; failed to break sec 14 (0.916 -> 0.919), nudged s11 rec 0.417 -> 0.418 and trimmed s0 dcv 0.48 -> 0.47",
    'orch_pulse': "v13: bar-by-bar orchestration contrast across walk keys 5-9, said and sung (3-sixteenth toms, clean fifth echoes, side-stick pickups and non-final bar-4 lead2 answers; 12 fifths & wolf untouched), lifting barvariety and offgrid +0.02/+0.02",
    'eq14':       "v14: sharp-Q EQ + WALK_TRIM14 slashing walk spread 5.1 -> 1.9 dB, tightening worst 44 -1.9/-1.9 -> -1.3/-1.3 dB (34/38 inside +/-1.0; band-alone 38/44/61 +3.1/+3.9/+3.2 vs v13 +4.5/+4.3/+3.7), exploding barvariety +6.2/+5.9, offgrid +0.02/+0.03 & level_range +1.6/+1.8 dB (12 fifths 701.95 c & wolf 4.457 Hz exact); v14 about",
    'd_hush':     "v14: intimate -8.0/-7.0 dB chamber-round dip across D: sung bars 1-10 with beat-0-only soft kick, half-speed ride & stripped drum/flute clutter into bar-11 d_soar slam, locking 21/21 sections cv 0.70 (vs 19/19 cv 0.79 without), exploding 1443*/1439* 0.15/0.14 -> 0.28/0.27 & 1647* 0.13/0.14 -> 0.21/0.22, shattering sec 8 -> 0.300/0.318 & lifting s11 barvariety +2.7",
    'a_arc':      "v14: floating 6/4 chamber-prog prism across A: sung bars 5-12 (guitars rest under flat -8.0/-7.5/-7.0 dB BAND/clean/flute dip with high flute fifths, staccato 3-sixteenth clean chimes & half-bar ride; bar-8 step suppressed), shattering sec 14 0.900 -> 0.555/0.560, slashing rec -0.034/-0.028 (to 0.313/0.326), barvariety +2.3/+2.4, offgrid +0.01/+0.02 & worst -1.5 -> -1.3",
    'chord_lift': "v14: bar-by-bar modal harmonic color across sung left-guitar, riff clean/right & said modal dyads (12 fifths & wolf untouched), pulling rec -0.005/-0.005 (0.318/0.331 -> 0.313/0.326) & lifting s11 barvariety +0.3 while narrowing seed gap",
    'e_bloom':    "v14: 7/4 homecoming climax enrichment in E: sung (bars 5-8 flute counter-melody + 7/4 clean bells; bars 9-16 pure-fifth organ stabs + cadence toms), lifting s11 offgrid +0.01, s11 level_range +0.1 & s11 barvariety +0.2 with zero rec/band/section cost",
    'eq15':       "v15: WALK_TRIM15 + sharp-Q EQ tightening all 38 bands inside -0.8..+0.8 dB on both seeds (vs -2.1/-2.1 without, v14 -1.3/-1.3), slashing band-alone 44 +6.8 -> +3.6 dB & walk spread 1.9 -> 0.8 dB and lifting offgrid +0.03/+0.02 & spectral_range +0.50/+0.43; v15 about",
    'e_cath_calm':"v15: +12 dB post-amp pure-fifth cathedral organ lift, single bar-1 lead entry & single 3-bar flute breath in E: sung bars 1-4, dropping sec 17 density 9.84/9.78 -> 1.05/1.11, lifting dcv 0.47/0.47 -> 0.50/0.50 & pulling 250/44 inside +/-0.8 dB",
    'd_hush_clean':"v15: sustained clean/bass pedals, stripped snare/ft/odd kicks, high pure-fifth flute canopy (bars 1-9) & bar-10 1.75-beat bare drop in D: sung chamber round, doubling 1647* 0.19/0.19 -> 0.38/0.36, dropping sec 8 density 6.24/6.47 -> 5.00/4.96, shattering sec 14 0.542/0.566 -> 0.176/0.200 & lifting barvariety +2.3/+1.4",
    'e_riff_prism':"v15: 8-bar unplugged-guitar -8.2 dB 7/4 chamber prism in E: the riff (sparse glassy clean bells, odd-bar flute & sparse kit), shattering sec 16 0.898/0.897 -> 0.593/0.607, lowering rec -0.005/-0.010 to 0.322/0.328, exploding barvariety +6.8/+5.4 to 86.3/83.1 & offgrid +0.04/+0.03 to 0.44/0.43",
    'bar_weave':       "v15 (WRITTEN AND SHIPPED OFF): contrasting modal odd-bar clean/flute/percussion accents across G/D/A riffs & G/E sung; cost s0 dcv 0.50 -> 0.49, s0 barvariety 86.3 -> 86.0 & s11 rec 0.328 -> 0.329 for +0.6 s11 barvariety",
    'eq16':            "v16: WALK_TRIM16 + EQ16 + A: sung bars 1-4 bass tame (-7.5 dB), D/A/E: said trim, E: riff -9.2 dB, under -14.7 dB & home/was -13.2 dB; worst band 44 -1.5/-1.5 -> 250 +0.7 / 44 -0.8, walk spread 0.8 -> 0.6 dB, sec 16 0.61/0.63 -> 0.52/0.54, dcv +0.02/+0.02, offgrid +0.01/+0.01, rms/crest -13.48/-13.47 (11.80/11.79) -> -13.37/-13.44 (11.53/11.60), bv +0.6/+0.2; v16 about",
    'wolf_organ':      "v16: sparse 3-note clean epilogue & airy E5/B4 flute farewell over wolf bars 1-4 only (bars 5-12 wolf beat 4.457 Hz / 331.49 Hz & closing seams untouched); pulls sec 19 0.63/0.64 -> 0.43/0.45 & rec 0.291/0.301 -> 0.265/0.272, lifting dcv +0.01/+0.02, offgrid +0.01/+0.01 & bv +0.7/+0.4",
    'd_chamber16':     "v16: uniform modal F/C pedal & F/C/G flute canopy across D: sung bars 1-10; shatters sec 8 0.57/0.59 -> 0.17/0.17, pulls rec 0.279/0.288 -> 0.265/0.272 & tightens worst band 114 -0.9/-0.9 -> 0.7/0.8",
    'e_climax16':      "v16 (WRITTEN AND SHIPPED OFF): odd-bar upper clean chimes & ss/tom accents across E: sung bars 5-16; cost -0.3/-0.4 barvariety (88.3/84.9 -> 88.0/84.5) with zero gain on any metric",
    'riff_contrast16': "v16: 4-bar progressive flute fifth + tom (bar 2 mod 4) & upper clean + ss/oh (bar 4 mod 4) across G/D/A riffs; lifts barvariety 86.9/84.0 -> 88.3/84.9 at zero cost to dcv, offgrid, quiet, rms or spectrum",
    'eq17':            "v17: WALK_TRIM17 + surgical EQ17 + G/D/A: said, D/A: sung, E: riff & home balance; worst band 44 -0.8/-0.9 -> 250 +0.7 / 342 +0.7, band-alone 44 +3.4 -> +3.1 dB, walk spread 0.6 -> 0.5 dB, bv 88.6/86.8 -> 90.6/87.2, range +1.5 dB, s8 0.17 -> 0.15, s20 0.57/0.56 -> 0.55/0.55 (trades rec 0.266/0.273 -> 0.290/0.291); v17 about",
    'a_canopy17':      "v17: modal C/G flute canopy across A: sung bars 5-12; pulls s11 sec 14 0.26 -> 0.23, lifts s11 dcv 0.53 -> 0.54 & s0 bv 90.3 -> 90.6 (s0 s14 0.20 -> 0.24, s11 bv 87.6 -> 87.2)",
    'riff_weave17':    "v17: alternating dark-even / bright +12 odd-bar right-guitar voicing in G/D/A riffs, G/D/E: sung & bar-3 mod 4 lead2 fifth flashes in E: sung; lifts bv 89.8/85.8 -> 90.6/87.2 & trims s0 250 +0.8 -> +0.7 at zero cost",
    'e_prism17':       "v17: modal G/D clean bells (bars 2 & 6) & off-grid tom accents (bars 3 & 7) in E: the riff; lifts bv 89.3/86.7 -> 90.6/87.2, trims s19 0.43/0.45 -> 0.42/0.44, s11 s14 0.24 -> 0.23 & s0 250 +0.8 -> +0.7",
    'wolf_glow17':     "v17: hushed E3/B3 clean fifth tails on wolf bars 2 & 4 only (stops before bar 5); pulls s19 0.43/0.45 -> 0.42/0.44 & s11 s14 0.24 -> 0.23 at zero cost (wolf beat & seams untouched)",
    'eq18':            "v18: surgical narrow-Q EQ18 deltas + drums 10800/14800 polish + home/was -13.1 dB; worst band 44 -1.2/-1.2 -> 156 -0.5 / 641 -0.6 (38/38 <= +-0.5 s0, +-0.6 s11), walk spread 3.5 -> 0.2 dB, s0 bv +2.8, rms +0.05/+0.06 dB, s11 rec -0.005; v18 about",
    'walk_lift18':     "v18: per-key WALK_TRIM18 lift restoring opening walk seams bar1 -31.5 -> -28.8 and key1 -30.1 -> -27.4 dBFS, tightening walk spread 4.0 -> 0.2 dB, cutting rec 0.306/0.305 -> 0.303/0.285 and s20 0.57 -> 0.54/0.55",
    'e_rift18':        "v18: non-E Dorian lead2 fifths + off-grid ss in E: the riff (er_dip -10.4), +19.2 dB E: sung cathedral organ + modal bells/flute step-up & gm -1.9/-1.5/-1.0; bv +6.2/+6.3 (90.6/85.7 -> 96.8/92.0), s17 0.54/0.53 -> 0.44/0.43, rec -0.003/-0.021, rms +0.11/+0.11 dB (trades offgrid -0.02)",
    'sung_weave18':    "v18: zero-bleed dark-even palm-mute / bright +12 odd-bar voicing with modal flute, off-grid clean and odd-bar ss/toms sparks in G/D/E: sung; lifts bv 94.9/91.1 -> 96.8/92.0, cuts s11 rec 0.301 -> 0.285, s11 dcv +0.01 & worst band -0.1/-0.1 dB",
    'd_spark18':       "v18: 3-beat D: sung bar-10 breath + bar-11 crash and twin-lead entry; lifts 1647* 0.33/0.29 -> 0.39/0.35 (+0.06/+0.06), bv 96.6/91.5 -> 96.8/92.0, s0 dcv +0.01 & worst band -0.1/-0.1 dB",
    'eq19':            "v19: surgical EQ19 + CLEAN/ORGAN/FLUTE 641 fill + home/was -12.5 dB; worst 156 -0.8/-0.7 -> 156 -0.6 / 641 -0.6, walk spread 0.4 -> 0.1 dB, s0 rec 0.304 -> 0.279, s11 offgrid +0.01, range +1.2/+1.3 dB; v19 about",
    'walk_trim19':     "v19: per-key WALK_TRIM19 tightening walk spread 0.5 -> 0.1 dB, aligning bar1 -29.6 -> -29.0 (between t9 v14 -29.2/-28.2) & key1 -28.2 -> -27.6, trimming s20 0.55 -> 0.54",
    'e_prism19':       "v19: E: the riff er_dip -12.4 + Phrygian/Lydian (0,1,2,7,8) clean bells + F/C & F#/C# flute/clean + 0.75/3.75 ss; lifts bv 95.8/91.0 -> 97.5/92.0 and rescues s11 99.95 -> 100.00",
    'a_vault19':       "v19: A: sung bars 1-4 bass -10.8 / flute -4.5 recess + lead2 pedal & Dorian clean chimes; locks 21/21 on s0 (vs 20), cuts rec 0.308/0.291 -> 0.279/0.253, s11 s13 0.62 -> 0.44, lifts rms +0.12/+0.11 dB",
    'sung_pulse19':    "WRITTEN AND SHIPPED OFF (--with-sung_pulse19): odd-bar off-grid hat/ss & modal clean in G/D/E: sung moved only s11 bv 92.0 -> 92.1 (diff rms -57.4 dBFS, 0.00 elsewhere)",
    'eq20':            "v20: surgical EQ20 (BASS 182 -0.6 dB, GTR/CLEAN/ORGAN 156 fill, safe 641 lift, drums polish, WALK_TRIM20 & home/was -12.75); rescues s11 99.839 -> 100.000, worst 97 +0.5/182 +0.6 -> 97 +0.4/+0.5 (all 38/38 <= +-0.4 s0, +-0.5 s11), bv +1.5/+0.6, s0 dcv +0.01 (trades s0 rec 0.276 -> 0.302, s11 dcv -0.01); v20 about",
    'e_lift20':        "v20: restores E: the riff er_dip -12.4 -> -10.6 dB (keeping e_prism19 voicing), sets A: sung bass -11.3 dB & shaves lead 749/1643/2249 peaks; lifts rms -13.37/-13.44 -> -13.28/-13.27 (+0.09/+0.17 dB; crest -0.07/-0.15), flattens 749 +0.5/+0.6 -> 97 +0.4/+0.5, lifts timbre +0.04/+0.03 & aligns seams (trades s0 rec 0.278 -> 0.302, bv -1.0/-0.8)",
    'sung_sync20':     "v20: softens loud on-grid snare 0.95 -> 0.72 (skipping D: sung bars 15-16 so 1785* locks 21/21), fills 0.75-beat m mod 4 == 2 swells & adds odd-bar modal accents in loud G/D/E: sung; lifts offgrid 0.44 -> 0.45/0.45, bv 96.6/90.7 -> 99.0/93.0 (+2.4/+2.3), trims rec & lifts rms +0.01 dB",
    'riff_spark20':    "v20: odd-bar single-hit 0.75-lattice modal clean fifths & toms in loud G/D/A: the riff; lifts bv 98.8/92.8 -> 99.0/93.0 (+0.2/+0.2) & trims s11 crest 11.48 -> 11.47 at zero cost to 100.0/100.0, 21/21, offgrid or seams",
    'eq21':            "v21: surgical EQ21 off EQ20, drum-bus glue (-23.0 dB ratio 2.3) and high shave, WALK_TRIM21 and home/was -12.50 dB; cuts walk spread 0.2 -> 0.1 dB (all 9 keys -27.0), flattens 14792 +0.8/+0.7 -> 156 -0.5/-0.5 (all 38/38 <= +-0.5 both seeds, 97 +0.3/+0.4, 182 +0.1/+0.3), lifts rms -13.38/-13.27 -> -13.28/-13.26 (crest 11.56/11.47 -> 11.47/11.47) and timbre +0.05/+0.04 (trades lr -0.4/-0.4, bv -0.7/-1.1); v21 about",
    'e_chamber21':     "v21: E: the riff er_dip -10.3 dB with uniform (0.0, 4.0) er_sc, octave bell on idx 1 and gentler lead2 (0.14/0.15, keeping 2895 0.13/0.12), A: sung bass -10.2 dB and bars 1-4 hat 0.58 + 0.75-lattice clean dyads, and soft pure-fifth organ (0.28) under A: said; rescues s11 99.667 -> 100.000 (s11 rec 0.247 -> 0.254), locks s0 21/21 (vs 20 without), pulls s0 rec 0.304 -> 0.289 (s13 0.51 -> 0.41, s16 0.66 -> 0.58), lifts s0 lr +1.5, s11 offgrid 0.44 -> 0.45 and s11 dcv 0.53 -> 0.54 (trades bv -0.5/-0.5, timbre -0.17/-0.21)",
    'sung_harm21':     "v21 WRITTEN AND SHIPPED OFF (--with-sung_harm21): 4-bar alternating odd-bar modal clean/flute harmony in loud G/D/E: sung cost s0 bv 97.8 -> 97.6 (-0.2) with 0.00 change on s11 across every metric",
    'riff_groove21':   "v21: odd-bar 0.75-lattice modal clean triads and ss/oh accents in loud G/D/A: the riff; lifts bv 97.5/91.4 -> 97.8/91.7 (+0.3/+0.3) and s11 rec +0.001 at zero cost to rms, crest, dcv, offgrid (0.45/0.45, pulse 63.9), bands or 21/21",
    'eq22':           "v22: cliff-free surgical EQ22 off EQ21 (KICK 83 +2.75 & 156 +3.00, CLEAN/ORGAN 156 6.60, BASS 83=1.70/GTR 156=6.80 kept cliff-free, 97/114/133/182/213/641/749/2249/3601 & drums 7000/12200/14800), WALK_TRIM22 (-0.35 dB) & home/was -12.85 dB + v22 about; pulls worst 83:-0.6/-0.6 -> 83:-0.4/182:+0.4 (all 38/38 <= +-0.4 both seeds), lifts s0 bv +1.2, dcv +0.01/+0.01, lr +0.3/+0.4 & aligns bar 1 with t9 v17",
    'sung_voice22':   "v22: odd-bar-only dark lower-inversion left-guitar voicings (IV-below/bVII-below, shortened on G: sung bar 20 for clean fifth transition) & modal right-guitar contrast in loud G/D/E: sung (skipping D: sung bars 15-16 so 1785* stays 21/21) + A: sung odd-bar flute shift; cuts s0 rec 0.292 -> 0.267 (s11 0.62 -> 0.47) & lifts bv 99.5/94.5 -> 100.0/94.7",
    'e_vault22':      "v22: E: the riff er_dip -11.0 dB + even-bar high flute fifths (0.64) + brighter octave bell (0.68), A: sung bars 1-4 bass -9.4 dB & brighter E: sung cathedral chimes (0.58); cuts s0 rec 0.295 -> 0.267 (s13 0.52 -> 0.42, s16 0.67 -> 0.59), lifts s11 rec 0.255 -> 0.257, s11 bv +0.6 & s11 worst 182:+0.5 -> +0.4",
    'riff_flare22':   "v22: odd-bar modal left-guitar downbeat fifths & r==2 chugs (dark IV/bVII-below in G/D, upper IV/bVII in A skipping n==7 chug to lock 2232*) + single-hit 0.75-lattice tom accents in loud G/D/A: the riff; lifts bv 98.6/91.0 -> 100.0/94.7 (+1.4/+3.7) at zero cost to rec, offgrid, dcv, lr or 38/38 <= +-0.4",
    'eq23':         "v23: cliff-free surgical EQ23 off EQ22 (KICK 83 +3.25, BASS 97 -34.80 / 182 -2.15 / 213 13.45, GTR 97 -25.55 / 182 -17.15 / 213 14.00 / 641 21.75 / 749 -15.75 / 3601 11.45, CLEAN/ORGAN/FLUTE 749 -0.8 & 641/156 lift; BASS 83=1.70, GTR 156=6.80 & drums glue -23.0/2.3 untouched), WALK_TRIM23 (-0.25 dB), home/was -13.05 dB & v23 about; pulls s11 641 -0.5 -> -0.4 (38/38 <= +-0.4 both seeds), lifts s11 bv +0.3, dcv +0.01/+0.01 & s0 lr +0.1",
    'e_bright23':   "v23 WRITTEN AND SHIPPED OFF (--with-e_bright23): E: the riff clean shimmer (root+38,45) replacing extra even-bar flute + brighter octave bell (0.72) and E: said bars 2,4 high E/B clean bell; both-seed ablation gained +0.04/+0.04 dB timbre but cost s11 bv -0.4 (96.2 -> 95.8), s0 dcv -0.01, s11 o -0.01 & s11 rms -0.01",
    'sung_mode23':  "v23: zero-smear short staccato odd-bar modal contrast (bIII left r==0 on n mod 4 == 1, modal right r==0/r==2, crisp clean/oh/ss in G/D/A: the riff skipping A n==7; staccato high clean/oh/ss in G: sung m<16, D: sung bars 12,14 & E: sung m>=4 + G bar 18 modal right); both-seed ablation lifts s11 bv 94.3 -> 96.2 (+1.9, h 0.64 -> 0.67), s0 dcv +0.01 & s11 rec +0.001",
    'a_chord23':    "v23 WRITTEN AND SHIPPED OFF (--with-a_chord23): odd-bar dark-left / modal-right guitar voicings, short 0.75-lattice clean dyads & tom spark in A: sung bars 5-12; both-seed ablation cost s0 bv -0.1 (100.0 -> 99.9, v -0.004, h -0.02) and s11 bv -0.2 (96.2 -> 96.0) with no gain"
}
ON = dict.fromkeys(SWITCHES, True)
SHIPS_OFF = ('a_crown', 'a_prism', 'bar_weave', 'e_climax16', 'sung_pulse19', 'sung_harm21', 'e_bright23', 'a_chord23')
for _k in SHIPS_OFF:
    ON[_k] = False
V23 = ('eq23', 'e_bright23', 'sung_mode23', 'a_chord23')
WALK_TRIM23 = (21.36, 41.66, 22.76, 34.46, -11.94, -30.72, -13.82, -19.07, -15.04)
KICK_EQ23 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=1.95dB', 'peak cutoff=37 q=1.8 gain=13.25dB', 'peak cutoff=47 q=2.4 gain=-14.15dB', 'peak cutoff=61 q=1.8 gain=-0.45dB', 'peak cutoff=83 q=2.4 gain=3.25dB', 'peak cutoff=156 q=2.4 gain=3.00dB']}]
BASS_EQ23 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.92dB', 'peak cutoff=37 q=2.0 gain=20.22dB', 'peak cutoff=47 q=2.5 gain=-4.25dB', 'peak cutoff=61 q=1.8 gain=1.15dB', 'peak cutoff=71 q=2.2 gain=-3.0dB', 'peak cutoff=83 q=2.6 gain=1.70dB', 'peak cutoff=97 q=1.6 gain=-34.80dB', 'peak cutoff=114 q=2.4 gain=16.05dB', 'peak cutoff=133 q=1.6 gain=16.45dB', 'peak cutoff=182 q=3.5 gain=-2.15dB', 'peak cutoff=213 q=2.2 gain=13.45dB', 'peak cutoff=250 q=3.2 gain=-5.95dB', 'peak cutoff=292 q=2.2 gain=9.70dB', 'peak cutoff=342 q=3.0 gain=-4.7dB']}]
GTR_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.6 gain=-25.55dB', 'peak cutoff=114 q=2.4 gain=14.95dB', 'peak cutoff=133 q=1.5 gain=11.30dB', 'peak cutoff=156 q=2.4 gain=6.80dB', 'peak cutoff=182 q=2.4 gain=-17.15dB', 'peak cutoff=213 q=2.2 gain=14.00dB', 'peak cutoff=250 q=2.8 gain=-32.25dB', 'peak cutoff=292 q=2.4 gain=13.50dB', 'peak cutoff=342 q=3.0 gain=-25.7dB', 'peak cutoff=400 q=2.2 gain=17.3dB', 'peak cutoff=468 q=2.4 gain=5.55dB', 'peak cutoff=547 q=2.4 gain=-11.8dB', 'peak cutoff=641 q=1.8 gain=21.75dB', 'peak cutoff=749 q=2.4 gain=-15.75dB', 'peak cutoff=877 q=1.8 gain=9.4dB', 'peak cutoff=1026 q=1.6 gain=-13.6dB', 'peak cutoff=1200 q=2.2 gain=-3.05dB', 'peak cutoff=1404 q=2.0 gain=14.85dB', 'peak cutoff=1643 q=2.2 gain=-8.6dB', 'peak cutoff=1922 q=2.2 gain=8.85dB', 'peak cutoff=2249 q=2.0 gain=-13.7dB', 'peak cutoff=2631 q=2.2 gain=11.65dB', 'peak cutoff=3078 q=1.8 gain=-14.75dB', 'peak cutoff=3601 q=2.2 gain=11.45dB', 'peak cutoff=4213 q=2.0 gain=-8.35dB']}]
CLEAN_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=11.6dB', 'peak cutoff=61 q=1.8 gain=6.2dB', 'peak cutoff=97 q=2.0 gain=-22.65dB', 'peak cutoff=156 q=2.0 gain=7.20dB', 'peak cutoff=250 q=2.2 gain=-60.0dB', 'peak cutoff=342 q=1.8 gain=-55.2dB', 'peak cutoff=400 q=2.2 gain=7.3dB', 'peak cutoff=468 q=2.2 gain=1.35dB', 'peak cutoff=547 q=2.2 gain=-8.3dB', 'peak cutoff=641 q=2.0 gain=8.05dB', 'peak cutoff=749 q=2.2 gain=-0.8dB', 'peak cutoff=1026 q=1.2 gain=-19.1dB', 'peak cutoff=1404 q=2.0 gain=7.55dB', 'peak cutoff=2249 q=2.0 gain=-9.4dB', 'peak cutoff=2631 q=2.2 gain=9.45dB', 'peak cutoff=3078 q=2.0 gain=-10.8dB', 'peak cutoff=4213 q=2.0 gain=-7.5dB', 'highshelf cutoff=13500 gain=-20.4dB']}]
ORGAN_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=11.6dB', 'peak cutoff=61 q=1.8 gain=6.2dB', 'peak cutoff=97 q=2.0 gain=-22.15dB', 'peak cutoff=156 q=2.0 gain=7.20dB', 'peak cutoff=250 q=2.0 gain=-55.6dB', 'peak cutoff=342 q=1.8 gain=-54.1dB', 'peak cutoff=400 q=2.2 gain=7.2dB', 'peak cutoff=468 q=2.2 gain=1.15dB', 'peak cutoff=547 q=2.2 gain=-8.1dB', 'peak cutoff=641 q=2.0 gain=8.05dB', 'peak cutoff=749 q=2.2 gain=-0.8dB', 'peak cutoff=1026 q=1.4 gain=-10.2dB', 'peak cutoff=2249 q=2.0 gain=-9.1dB', 'peak cutoff=2631 q=2.2 gain=7.75dB', 'peak cutoff=3078 q=2.0 gain=-10.2dB', 'peak cutoff=4213 q=2.0 gain=-7.5dB', 'highshelf cutoff=13500 gain=-20.4dB']}]
FLUTE_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-42.6dB', 'peak cutoff=342 q=1.8 gain=-43.0dB', 'peak cutoff=468 q=2.2 gain=-0.6dB', 'peak cutoff=547 q=2.2 gain=-7.4dB', 'peak cutoff=641 q=2.0 gain=9.25dB', 'peak cutoff=749 q=2.2 gain=-0.8dB', 'peak cutoff=1026 q=1.4 gain=-16.9dB', 'peak cutoff=2631 q=2.2 gain=6.85dB', 'peak cutoff=3078 q=2.0 gain=-6.8dB', 'highshelf cutoff=13500 gain=-20.4dB']}]
V22 = ('eq22', 'sung_voice22', 'e_vault22', 'riff_flare22')
WALK_TRIM22 = (21.61, 41.91, 23.01, 34.71, -11.69, -30.47, -13.57, -18.82, -14.79)
KICK_EQ22 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=1.95dB', 'peak cutoff=37 q=1.8 gain=13.25dB', 'peak cutoff=47 q=2.4 gain=-14.15dB', 'peak cutoff=61 q=1.8 gain=-0.45dB', 'peak cutoff=83 q=2.4 gain=2.75dB', 'peak cutoff=156 q=2.4 gain=3.00dB']}]
BASS_EQ22 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.92dB', 'peak cutoff=37 q=2.0 gain=20.22dB', 'peak cutoff=47 q=2.5 gain=-4.25dB', 'peak cutoff=61 q=1.8 gain=1.15dB', 'peak cutoff=71 q=2.2 gain=-3.0dB', 'peak cutoff=83 q=2.6 gain=1.70dB', 'peak cutoff=97 q=1.6 gain=-34.55dB', 'peak cutoff=114 q=2.4 gain=16.05dB', 'peak cutoff=133 q=1.6 gain=16.45dB', 'peak cutoff=182 q=3.5 gain=-1.80dB', 'peak cutoff=213 q=2.2 gain=13.20dB', 'peak cutoff=250 q=3.2 gain=-5.95dB', 'peak cutoff=292 q=2.2 gain=9.70dB', 'peak cutoff=342 q=3.0 gain=-4.7dB']}]
GTR_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.6 gain=-25.35dB', 'peak cutoff=114 q=2.4 gain=14.95dB', 'peak cutoff=133 q=1.5 gain=11.30dB', 'peak cutoff=156 q=2.4 gain=6.80dB', 'peak cutoff=182 q=2.4 gain=-16.85dB', 'peak cutoff=213 q=2.2 gain=13.75dB', 'peak cutoff=250 q=2.8 gain=-32.25dB', 'peak cutoff=292 q=2.4 gain=13.50dB', 'peak cutoff=342 q=3.0 gain=-25.7dB', 'peak cutoff=400 q=2.2 gain=17.3dB', 'peak cutoff=468 q=2.4 gain=5.55dB', 'peak cutoff=547 q=2.4 gain=-11.6dB', 'peak cutoff=641 q=1.8 gain=20.9dB', 'peak cutoff=749 q=2.4 gain=-15.15dB', 'peak cutoff=877 q=1.8 gain=9.4dB', 'peak cutoff=1026 q=1.6 gain=-13.6dB', 'peak cutoff=1200 q=2.2 gain=-3.05dB', 'peak cutoff=1404 q=2.0 gain=14.85dB', 'peak cutoff=1643 q=2.2 gain=-8.6dB', 'peak cutoff=1922 q=2.2 gain=8.85dB', 'peak cutoff=2249 q=2.0 gain=-13.7dB', 'peak cutoff=2631 q=2.2 gain=11.65dB', 'peak cutoff=3078 q=1.8 gain=-14.75dB', 'peak cutoff=3601 q=2.2 gain=11.2dB', 'peak cutoff=4213 q=2.0 gain=-8.35dB']}]
CLEAN_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=11.6dB', 'peak cutoff=61 q=1.8 gain=6.2dB', 'peak cutoff=97 q=2.0 gain=-22.65dB', 'peak cutoff=156 q=2.0 gain=6.60dB', 'peak cutoff=250 q=2.2 gain=-60.0dB', 'peak cutoff=342 q=1.8 gain=-55.2dB', 'peak cutoff=400 q=2.2 gain=7.3dB', 'peak cutoff=468 q=2.2 gain=1.35dB', 'peak cutoff=547 q=2.2 gain=-8.3dB', 'peak cutoff=641 q=2.0 gain=7.25dB', 'peak cutoff=1026 q=1.2 gain=-19.1dB', 'peak cutoff=1404 q=2.0 gain=7.55dB', 'peak cutoff=2249 q=2.0 gain=-9.4dB', 'peak cutoff=2631 q=2.2 gain=9.45dB', 'peak cutoff=3078 q=2.0 gain=-10.8dB', 'peak cutoff=4213 q=2.0 gain=-7.5dB', 'highshelf cutoff=13500 gain=-20.4dB']}]
ORGAN_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=11.6dB', 'peak cutoff=61 q=1.8 gain=6.2dB', 'peak cutoff=97 q=2.0 gain=-22.15dB', 'peak cutoff=156 q=2.0 gain=6.60dB', 'peak cutoff=250 q=2.0 gain=-55.6dB', 'peak cutoff=342 q=1.8 gain=-54.1dB', 'peak cutoff=400 q=2.2 gain=7.2dB', 'peak cutoff=468 q=2.2 gain=1.15dB', 'peak cutoff=547 q=2.2 gain=-8.1dB', 'peak cutoff=641 q=2.0 gain=7.25dB', 'peak cutoff=1026 q=1.4 gain=-10.2dB', 'peak cutoff=2249 q=2.0 gain=-9.1dB', 'peak cutoff=2631 q=2.2 gain=7.75dB', 'peak cutoff=3078 q=2.0 gain=-10.2dB', 'peak cutoff=4213 q=2.0 gain=-7.5dB', 'highshelf cutoff=13500 gain=-20.4dB']}]
FLUTE_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-42.6dB', 'peak cutoff=342 q=1.8 gain=-43.0dB', 'peak cutoff=468 q=2.2 gain=-0.6dB', 'peak cutoff=547 q=2.2 gain=-7.4dB', 'peak cutoff=641 q=2.0 gain=8.5dB', 'peak cutoff=1026 q=1.4 gain=-16.9dB', 'peak cutoff=2631 q=2.2 gain=6.85dB', 'peak cutoff=3078 q=2.0 gain=-6.8dB', 'highshelf cutoff=13500 gain=-20.4dB']}]
V21 = ('eq21', 'e_chamber21', 'sung_harm21', 'riff_groove21')
WALK_TRIM21 = (21.96, 42.26, 23.36, 35.06, -11.34, -30.12, -13.22, -18.47, -14.44)
BASS_EQ21 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.8dB', 'peak cutoff=37 q=2.0 gain=20.1dB', 'peak cutoff=47 q=2.5 gain=-4.3dB', 'peak cutoff=61 q=1.8 gain=1.1dB', 'peak cutoff=71 q=2.2 gain=-3.0dB', 'peak cutoff=83 q=2.6 gain=1.7dB', 'peak cutoff=97 q=1.6 gain=-34.0dB', 'peak cutoff=114 q=2.4 gain=15.6dB', 'peak cutoff=133 q=1.6 gain=17.0dB', 'peak cutoff=182 q=3.5 gain=-1.3dB', 'peak cutoff=213 q=2.2 gain=12.4dB', 'peak cutoff=250 q=3.2 gain=-5.8dB', 'peak cutoff=292 q=2.2 gain=9.5dB', 'peak cutoff=342 q=3.0 gain=-4.6dB']}]
GTR_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.6 gain=-24.9dB', 'peak cutoff=114 q=2.4 gain=14.6dB', 'peak cutoff=133 q=1.5 gain=11.7dB', 'peak cutoff=156 q=2.4 gain=6.8dB', 'peak cutoff=182 q=2.4 gain=-16.4dB', 'peak cutoff=213 q=2.2 gain=13.1dB', 'peak cutoff=250 q=2.8 gain=-32.1dB', 'peak cutoff=292 q=2.4 gain=13.2dB', 'peak cutoff=342 q=3.0 gain=-25.6dB', 'peak cutoff=400 q=2.2 gain=17.2dB', 'peak cutoff=468 q=2.4 gain=5.4dB', 'peak cutoff=547 q=2.4 gain=-11.2dB', 'peak cutoff=641 q=1.8 gain=20.4dB', 'peak cutoff=749 q=2.4 gain=-14.6dB', 'peak cutoff=877 q=1.8 gain=9.2dB', 'peak cutoff=1026 q=1.6 gain=-13.5dB', 'peak cutoff=1200 q=2.2 gain=-2.9dB', 'peak cutoff=1404 q=2.0 gain=14.6dB', 'peak cutoff=1643 q=2.2 gain=-8.4dB', 'peak cutoff=1922 q=2.2 gain=8.5dB', 'peak cutoff=2249 q=2.0 gain=-13.1dB', 'peak cutoff=2631 q=2.2 gain=11.4dB', 'peak cutoff=3078 q=1.8 gain=-14.4dB', 'peak cutoff=3601 q=2.2 gain=10.8dB', 'peak cutoff=4213 q=2.0 gain=-8.3dB']}]
CLEAN_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=11.6dB', 'peak cutoff=61 q=1.8 gain=6.2dB', 'peak cutoff=97 q=2.0 gain=-22.2dB', 'peak cutoff=156 q=2.0 gain=4.9dB', 'peak cutoff=250 q=2.2 gain=-60.0dB', 'peak cutoff=342 q=1.8 gain=-55.1dB', 'peak cutoff=400 q=2.2 gain=7.2dB', 'peak cutoff=468 q=2.2 gain=1.2dB', 'peak cutoff=547 q=2.2 gain=-8.0dB', 'peak cutoff=641 q=2.0 gain=6.9dB', 'peak cutoff=1026 q=1.2 gain=-19.0dB', 'peak cutoff=1404 q=2.0 gain=7.3dB', 'peak cutoff=2249 q=2.0 gain=-9.0dB', 'peak cutoff=2631 q=2.2 gain=9.2dB', 'peak cutoff=3078 q=2.0 gain=-10.5dB', 'peak cutoff=4213 q=2.0 gain=-7.5dB', 'highshelf cutoff=13500 gain=-20.4dB']}]
ORGAN_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=11.6dB', 'peak cutoff=61 q=1.8 gain=6.2dB', 'peak cutoff=97 q=2.0 gain=-21.7dB', 'peak cutoff=156 q=2.0 gain=4.9dB', 'peak cutoff=250 q=2.0 gain=-55.5dB', 'peak cutoff=342 q=1.8 gain=-54.0dB', 'peak cutoff=400 q=2.2 gain=7.1dB', 'peak cutoff=468 q=2.2 gain=1.0dB', 'peak cutoff=547 q=2.2 gain=-7.8dB', 'peak cutoff=641 q=2.0 gain=6.9dB', 'peak cutoff=1026 q=1.4 gain=-10.1dB', 'peak cutoff=2249 q=2.0 gain=-8.7dB', 'peak cutoff=2631 q=2.2 gain=7.5dB', 'peak cutoff=3078 q=2.0 gain=-9.9dB', 'peak cutoff=4213 q=2.0 gain=-7.5dB', 'highshelf cutoff=13500 gain=-20.4dB']}]
FLUTE_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-42.6dB', 'peak cutoff=342 q=1.8 gain=-43.0dB', 'peak cutoff=468 q=2.2 gain=-0.7dB', 'peak cutoff=547 q=2.2 gain=-7.1dB', 'peak cutoff=641 q=2.0 gain=8.2dB', 'peak cutoff=1026 q=1.4 gain=-16.8dB', 'peak cutoff=2631 q=2.2 gain=6.6dB', 'peak cutoff=3078 q=2.0 gain=-6.5dB', 'highshelf cutoff=13500 gain=-20.4dB']}]
V20 = ('eq20', 'e_lift20', 'sung_sync20', 'riff_spark20')
WALK_TRIM20 = (21.71, 42.01, 23.11, 34.81, -11.59, -30.29, -13.39, -18.64, -14.69)
BASS_EQ20 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.7dB', 'peak cutoff=37 q=2.0 gain=20.0dB', 'peak cutoff=47 q=2.5 gain=-4.8dB', 'peak cutoff=61 q=1.8 gain=0.8dB', 'peak cutoff=71 q=2.2 gain=-2.3dB', 'peak cutoff=83 q=2.6 gain=0.6dB', 'peak cutoff=97 q=1.6 gain=-32.7dB', 'peak cutoff=114 q=2.4 gain=15.0dB', 'peak cutoff=133 q=1.6 gain=17.6dB', 'peak cutoff=182 q=3.5 gain=-0.6dB', 'peak cutoff=213 q=2.2 gain=11.4dB', 'peak cutoff=250 q=3.2 gain=-5.2dB', 'peak cutoff=292 q=2.2 gain=8.9dB', 'peak cutoff=342 q=3.0 gain=-4.4dB']}]
GTR_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.6 gain=-23.9dB', 'peak cutoff=114 q=2.4 gain=14.1dB', 'peak cutoff=133 q=1.5 gain=12.2dB', 'peak cutoff=156 q=2.4 gain=5.0dB', 'peak cutoff=182 q=2.4 gain=-15.4dB', 'peak cutoff=213 q=2.2 gain=12.1dB', 'peak cutoff=250 q=2.8 gain=-31.5dB', 'peak cutoff=292 q=2.4 gain=12.6dB', 'peak cutoff=342 q=3.0 gain=-25.4dB', 'peak cutoff=400 q=2.2 gain=16.9dB', 'peak cutoff=468 q=2.4 gain=5.2dB', 'peak cutoff=547 q=2.4 gain=-10.5dB', 'peak cutoff=641 q=1.8 gain=18.9dB', 'peak cutoff=749 q=2.4 gain=-13.3dB', 'peak cutoff=877 q=1.8 gain=8.5dB', 'peak cutoff=1026 q=1.6 gain=-12.9dB', 'peak cutoff=1200 q=2.2 gain=-2.4dB', 'peak cutoff=1404 q=2.0 gain=13.5dB', 'peak cutoff=1643 q=2.2 gain=-7.4dB', 'peak cutoff=1922 q=2.2 gain=7.1dB', 'peak cutoff=2249 q=2.0 gain=-12.1dB', 'peak cutoff=2631 q=2.2 gain=10.5dB', 'peak cutoff=3078 q=1.8 gain=-13.4dB', 'peak cutoff=3601 q=2.2 gain=9.6dB', 'peak cutoff=4213 q=2.0 gain=-7.7dB']}]
CLEAN_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=11.2dB', 'peak cutoff=61 q=1.8 gain=5.9dB', 'peak cutoff=97 q=2.0 gain=-21.3dB', 'peak cutoff=156 q=2.0 gain=3.4dB', 'peak cutoff=250 q=2.2 gain=-59.5dB', 'peak cutoff=342 q=1.8 gain=-54.9dB', 'peak cutoff=400 q=2.2 gain=6.9dB', 'peak cutoff=468 q=2.2 gain=1.0dB', 'peak cutoff=547 q=2.2 gain=-7.4dB', 'peak cutoff=641 q=2.0 gain=5.6dB', 'peak cutoff=1026 q=1.2 gain=-18.4dB', 'peak cutoff=1404 q=2.0 gain=6.4dB', 'peak cutoff=2249 q=2.0 gain=-8.2dB', 'peak cutoff=2631 q=2.2 gain=8.5dB', 'peak cutoff=3078 q=2.0 gain=-9.7dB', 'peak cutoff=4213 q=2.0 gain=-6.9dB', 'highshelf cutoff=13500 gain=-20.4dB']}]
ORGAN_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=11.2dB', 'peak cutoff=61 q=1.8 gain=5.9dB', 'peak cutoff=97 q=2.0 gain=-20.8dB', 'peak cutoff=156 q=2.0 gain=3.4dB', 'peak cutoff=250 q=2.0 gain=-55.0dB', 'peak cutoff=342 q=1.8 gain=-53.8dB', 'peak cutoff=400 q=2.2 gain=6.8dB', 'peak cutoff=468 q=2.2 gain=0.8dB', 'peak cutoff=547 q=2.2 gain=-7.2dB', 'peak cutoff=641 q=2.0 gain=5.6dB', 'peak cutoff=1026 q=1.4 gain=-9.5dB', 'peak cutoff=2249 q=2.0 gain=-7.9dB', 'peak cutoff=2631 q=2.2 gain=6.8dB', 'peak cutoff=3078 q=2.0 gain=-9.1dB', 'peak cutoff=4213 q=2.0 gain=-6.9dB', 'highshelf cutoff=13500 gain=-20.4dB']}]
FLUTE_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-42.2dB', 'peak cutoff=342 q=1.8 gain=-42.8dB', 'peak cutoff=468 q=2.2 gain=-0.8dB', 'peak cutoff=547 q=2.2 gain=-6.5dB', 'peak cutoff=641 q=2.0 gain=7.2dB', 'peak cutoff=1026 q=1.4 gain=-16.2dB', 'peak cutoff=2631 q=2.2 gain=6.0dB', 'peak cutoff=3078 q=2.0 gain=-5.9dB', 'highshelf cutoff=13500 gain=-20.4dB']}]
LEAD_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=2.2 gain=-2.0dB', 'peak cutoff=547 q=2.2 gain=-2.0dB', 'peak cutoff=1026 q=1.2 gain=-10.8dB', 'peak cutoff=2249 q=2.0 gain=-4.2dB', 'peak cutoff=2631 q=2.2 gain=3.0dB', 'peak cutoff=3078 q=1.8 gain=-4.0dB', 'peak cutoff=4213 q=2.0 gain=-1.6dB', 'peak cutoff=749 q=3.4 gain=-1.8dB', 'peak cutoff=1643 q=2.4 gain=-1.0dB', 'peak cutoff=2249 q=2.6 gain=-1.6dB']}]
V19 = ('eq19', 'walk_trim19', 'e_prism19', 'a_vault19', 'sung_pulse19')
WALK_TRIM19 = (21.88, 42.18, 23.28, 34.98, -11.42, -30.12, -13.22, -18.47, -14.52)
ONDES_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=2.0 gain=-19.6dB', 'peak cutoff=250 q=2.2 gain=-36.0dB', 'peak cutoff=342 q=2.4 gain=-35.1dB', 'peak cutoff=1010 q=0.85 gain=-27.2dB', 'peak cutoff=1650 q=1.2 gain=-4.0dB', 'highshelf cutoff=13500 gain=-17.6dB']}]
BASS_EQ19 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.7dB', 'peak cutoff=37 q=2.0 gain=20.0dB', 'peak cutoff=47 q=2.5 gain=-5.0dB', 'peak cutoff=61 q=1.8 gain=0.7dB', 'peak cutoff=71 q=2.2 gain=-2.3dB', 'peak cutoff=97 q=1.6 gain=-31.8dB', 'peak cutoff=114 q=2.4 gain=14.8dB', 'peak cutoff=133 q=1.6 gain=17.8dB', 'peak cutoff=213 q=2.2 gain=11.0dB', 'peak cutoff=250 q=3.2 gain=-5.1dB', 'peak cutoff=292 q=2.2 gain=8.9dB', 'peak cutoff=342 q=3.0 gain=-4.4dB']}]
KICK_EQ19 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=1.8dB', 'peak cutoff=37 q=1.8 gain=13.1dB', 'peak cutoff=47 q=2.4 gain=-14.3dB', 'peak cutoff=61 q=1.8 gain=-0.6dB']}]
GTR_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.6 gain=-22.5dB', 'peak cutoff=114 q=2.4 gain=13.8dB', 'peak cutoff=133 q=1.5 gain=13.0dB', 'peak cutoff=182 q=2.4 gain=-11.9dB', 'peak cutoff=213 q=2.2 gain=11.1dB', 'peak cutoff=250 q=2.8 gain=-31.1dB', 'peak cutoff=292 q=2.4 gain=12.3dB', 'peak cutoff=342 q=3.0 gain=-25.4dB', 'peak cutoff=400 q=2.2 gain=16.6dB', 'peak cutoff=468 q=2.4 gain=4.6dB', 'peak cutoff=547 q=2.4 gain=-9.3dB', 'peak cutoff=641 q=1.8 gain=18.3dB', 'peak cutoff=749 q=2.4 gain=-12.7dB', 'peak cutoff=877 q=1.8 gain=8.3dB', 'peak cutoff=1026 q=1.6 gain=-12.5dB', 'peak cutoff=1200 q=2.2 gain=-2.1dB', 'peak cutoff=1404 q=2.0 gain=13.0dB', 'peak cutoff=1643 q=2.2 gain=-7.1dB', 'peak cutoff=1922 q=2.2 gain=6.4dB', 'peak cutoff=2249 q=2.0 gain=-11.4dB', 'peak cutoff=2631 q=2.2 gain=10.3dB', 'peak cutoff=3078 q=1.8 gain=-12.7dB', 'peak cutoff=3601 q=2.2 gain=8.6dB', 'peak cutoff=4213 q=2.0 gain=-7.6dB']}]
UNDER_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=38 q=1.8 gain=22.0dB', 'peak cutoff=44 q=1.3 gain=66.5dB', 'peak cutoff=61 q=1.5 gain=29.5dB', 'peak cutoff=97 q=1.5 gain=-43.8dB']}]
CLEAN_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=11.2dB', 'peak cutoff=61 q=1.8 gain=5.9dB', 'peak cutoff=97 q=2.0 gain=-21.1dB', 'peak cutoff=250 q=2.2 gain=-59.5dB', 'peak cutoff=342 q=1.8 gain=-54.9dB', 'peak cutoff=400 q=2.2 gain=6.9dB', 'peak cutoff=468 q=2.2 gain=0.8dB', 'peak cutoff=547 q=2.2 gain=-6.8dB', 'peak cutoff=641 q=2.0 gain=4.7dB', 'peak cutoff=1026 q=1.2 gain=-18.4dB', 'peak cutoff=1404 q=2.0 gain=6.2dB', 'peak cutoff=2249 q=2.0 gain=-8.0dB', 'peak cutoff=2631 q=2.2 gain=8.4dB', 'peak cutoff=3078 q=2.0 gain=-9.7dB', 'peak cutoff=4213 q=2.0 gain=-6.9dB', 'highshelf cutoff=13500 gain=-19.6dB']}]
ORGAN_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=11.2dB', 'peak cutoff=61 q=1.8 gain=5.9dB', 'peak cutoff=97 q=2.0 gain=-20.6dB', 'peak cutoff=250 q=2.0 gain=-55.0dB', 'peak cutoff=342 q=1.8 gain=-53.8dB', 'peak cutoff=400 q=2.2 gain=6.8dB', 'peak cutoff=468 q=2.2 gain=0.6dB', 'peak cutoff=547 q=2.2 gain=-6.6dB', 'peak cutoff=641 q=2.0 gain=4.7dB', 'peak cutoff=1026 q=1.4 gain=-9.5dB', 'peak cutoff=2249 q=2.0 gain=-7.7dB', 'peak cutoff=2631 q=2.2 gain=6.7dB', 'peak cutoff=3078 q=2.0 gain=-9.1dB', 'peak cutoff=4213 q=2.0 gain=-6.9dB', 'highshelf cutoff=13500 gain=-19.6dB']}]
FLUTE_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-42.2dB', 'peak cutoff=342 q=1.8 gain=-42.8dB', 'peak cutoff=468 q=2.2 gain=-1.0dB', 'peak cutoff=547 q=2.2 gain=-6.0dB', 'peak cutoff=641 q=2.0 gain=2.8dB', 'peak cutoff=1026 q=1.4 gain=-16.2dB', 'peak cutoff=2631 q=2.2 gain=5.9dB', 'peak cutoff=3078 q=2.0 gain=-5.9dB', 'highshelf cutoff=13500 gain=-19.6dB']}]
V18 = ('eq18', 'walk_lift18', 'e_rift18', 'sung_weave18', 'd_spark18')
WALK_TRIM18 = (21.30, 41.40, 22.60, 34.40, -11.65, -30.55, -13.55, -18.85, -14.75)
ONDES_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=2.0 gain=-19.8dB', 'peak cutoff=250 q=2.2 gain=-35.8dB', 'peak cutoff=342 q=2.4 gain=-35.0dB', 'peak cutoff=1010 q=0.85 gain=-27dB', 'peak cutoff=1650 q=1.2 gain=-4dB', 'highshelf cutoff=13500 gain=-17.6dB']}]
BASS_EQ18 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.7dB', 'peak cutoff=37 q=2.0 gain=20.0dB', 'peak cutoff=47 q=2.5 gain=-5.4dB', 'peak cutoff=61 q=1.8 gain=0.2dB', 'peak cutoff=71 q=2.2 gain=-2.4dB', 'peak cutoff=97 q=1.6 gain=-31.0dB', 'peak cutoff=114 q=2.4 gain=14.0dB', 'peak cutoff=133 q=1.6 gain=17.0dB', 'peak cutoff=213 q=2.2 gain=9.9dB', 'peak cutoff=250 q=3.2 gain=-4.3dB', 'peak cutoff=292 q=2.2 gain=8.3dB', 'peak cutoff=342 q=3.0 gain=-4.0dB']}]
KICK_EQ18 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=1.8dB', 'peak cutoff=37 q=1.8 gain=13.1dB', 'peak cutoff=47 q=2.4 gain=-14.4dB', 'peak cutoff=61 q=1.8 gain=-0.8dB']}]
GTR_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.6 gain=-21.8dB', 'peak cutoff=114 q=2.4 gain=13.0dB', 'peak cutoff=133 q=1.5 gain=11.7dB', 'peak cutoff=182 q=2.4 gain=-8.4dB', 'peak cutoff=213 q=2.2 gain=10.0dB', 'peak cutoff=250 q=2.8 gain=-30.3dB', 'peak cutoff=292 q=2.4 gain=11.8dB', 'peak cutoff=342 q=3.0 gain=-25.0dB', 'peak cutoff=400 q=2.2 gain=16.2dB', 'peak cutoff=468 q=2.4 gain=4.1dB', 'peak cutoff=547 q=2.4 gain=-8.2dB', 'peak cutoff=641 q=1.8 gain=16.3dB', 'peak cutoff=749 q=2.4 gain=-11.2dB', 'peak cutoff=877 q=1.8 gain=8.0dB', 'peak cutoff=1026 q=1.6 gain=-11.6dB', 'peak cutoff=1200 q=2.2 gain=-1.3dB', 'peak cutoff=1404 q=2.0 gain=11.7dB', 'peak cutoff=1643 q=2.2 gain=-6.8dB', 'peak cutoff=1922 q=2.2 gain=4.4dB', 'peak cutoff=2249 q=2.0 gain=-10.4dB', 'peak cutoff=2631 q=2.2 gain=9.6dB', 'peak cutoff=3078 q=1.8 gain=-12.0dB', 'peak cutoff=3601 q=2.2 gain=7.2dB', 'peak cutoff=4213 q=2.0 gain=-7.0dB']}]
UNDER_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=38 q=1.8 gain=22.0dB', 'peak cutoff=44 q=1.3 gain=66.5dB', 'peak cutoff=61 q=1.5 gain=29.4dB', 'peak cutoff=97 q=1.5 gain=-44.1dB']}]
CLEAN_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=11.2dB', 'peak cutoff=61 q=1.8 gain=5.8dB', 'peak cutoff=97 q=2.0 gain=-20.5dB', 'peak cutoff=250 q=2.2 gain=-59.1dB', 'peak cutoff=342 q=1.8 gain=-54.6dB', 'peak cutoff=400 q=2.2 gain=6.6dB', 'peak cutoff=468 q=2.2 gain=0.4dB', 'peak cutoff=547 q=2.2 gain=-6.1dB', 'peak cutoff=1026 q=1.2 gain=-17.9dB', 'peak cutoff=1404 q=2.0 gain=5.1dB', 'peak cutoff=2249 q=2.0 gain=-7.6dB', 'peak cutoff=2631 q=2.2 gain=7.9dB', 'peak cutoff=3078 q=2.0 gain=-9.4dB', 'peak cutoff=4213 q=2.0 gain=-6.6dB', 'highshelf cutoff=13500 gain=-19.6dB']}]
ORGAN_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=11.2dB', 'peak cutoff=61 q=1.8 gain=5.8dB', 'peak cutoff=97 q=2.0 gain=-20.5dB', 'peak cutoff=250 q=2.0 gain=-54.7dB', 'peak cutoff=342 q=1.8 gain=-53.6dB', 'peak cutoff=400 q=2.2 gain=6.6dB', 'peak cutoff=468 q=2.2 gain=0.4dB', 'peak cutoff=547 q=2.2 gain=-6.1dB', 'peak cutoff=1026 q=1.4 gain=-9.1dB', 'peak cutoff=2249 q=2.0 gain=-7.4dB', 'peak cutoff=2631 q=2.2 gain=6.5dB', 'peak cutoff=3078 q=2.0 gain=-8.8dB', 'peak cutoff=4213 q=2.0 gain=-6.6dB', 'highshelf cutoff=13500 gain=-19.6dB']}]
FLUTE_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-42.0dB', 'peak cutoff=342 q=1.8 gain=-42.6dB', 'peak cutoff=468 q=2.2 gain=-1.2dB', 'peak cutoff=547 q=2.2 gain=-5.5dB', 'peak cutoff=1026 q=1.4 gain=-15.8dB', 'peak cutoff=2631 q=2.2 gain=5.7dB', 'peak cutoff=3078 q=2.0 gain=-5.6dB', 'highshelf cutoff=13500 gain=-19.6dB']}]
V17 = ('eq17', 'a_canopy17', 'riff_weave17', 'e_prism17', 'wolf_glow17')
WALK_TRIM17 = (18.5, 39.0, 19.9, 32.0, -10.5, -29.5, -12.6, -17.8, -13.7)
ONDES_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=2.0 gain=-17.5dB', 'peak cutoff=250 q=2.2 gain=-33.6dB', 'peak cutoff=342 q=2.4 gain=-32.6dB', 'peak cutoff=1010 q=0.85 gain=-27dB', 'peak cutoff=1650 q=1.2 gain=-4dB', 'highshelf cutoff=13500 gain=-9.2dB']}]
BASS_EQ17 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=5.0dB', 'peak cutoff=37 q=2.0 gain=20.4dB', 'peak cutoff=47 q=2.5 gain=-6.1dB', 'peak cutoff=61 q=1.8 gain=-0.9dB', 'peak cutoff=71 q=2.2 gain=-2.2dB', 'peak cutoff=97 q=1.6 gain=-28.6dB', 'peak cutoff=114 q=2.4 gain=13.0dB', 'peak cutoff=133 q=1.6 gain=17.0dB', 'peak cutoff=213 q=2.2 gain=8.2dB', 'peak cutoff=250 q=3.2 gain=-2.6dB', 'peak cutoff=292 q=2.2 gain=7.2dB', 'peak cutoff=342 q=3.0 gain=-2.2dB']}]
KICK_EQ17 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=2.0dB', 'peak cutoff=37 q=1.8 gain=13.5dB', 'peak cutoff=47 q=2.4 gain=-14.4dB', 'peak cutoff=61 q=1.8 gain=-1.5dB']}]
GTR_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.6 gain=-19.6dB', 'peak cutoff=114 q=2.4 gain=12.0dB', 'peak cutoff=133 q=1.5 gain=11.8dB', 'peak cutoff=182 q=2.4 gain=-5.2dB', 'peak cutoff=213 q=2.2 gain=8.3dB', 'peak cutoff=250 q=2.8 gain=-28.0dB', 'peak cutoff=292 q=2.4 gain=10.8dB', 'peak cutoff=342 q=3.0 gain=-22.6dB', 'peak cutoff=400 q=2.2 gain=14.3dB', 'peak cutoff=468 q=2.4 gain=3.4dB', 'peak cutoff=547 q=2.4 gain=-5.2dB', 'peak cutoff=641 q=1.8 gain=12.0dB', 'peak cutoff=749 q=2.4 gain=-7.0dB', 'peak cutoff=877 q=1.8 gain=7.6dB', 'peak cutoff=1026 q=1.6 gain=-8.6dB', 'peak cutoff=1200 q=2.2 gain=-0.8dB', 'peak cutoff=1404 q=2.0 gain=9.7dB', 'peak cutoff=1643 q=2.2 gain=-4.4dB', 'peak cutoff=1922 q=2.2 gain=2.4dB', 'peak cutoff=2249 q=2.0 gain=-8.2dB', 'peak cutoff=2631 q=2.2 gain=8.5dB', 'peak cutoff=3078 q=1.8 gain=-9.8dB', 'peak cutoff=3601 q=2.2 gain=5.4dB', 'peak cutoff=4213 q=2.0 gain=-4.8dB']}]
UNDER_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=38 q=1.8 gain=22.6dB', 'peak cutoff=44 q=1.3 gain=64.0dB', 'peak cutoff=61 q=1.5 gain=28.0dB', 'peak cutoff=97 q=1.5 gain=-41.9dB']}]
CLEAN_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=9.8dB', 'peak cutoff=61 q=1.8 gain=4.6dB', 'peak cutoff=97 q=2.0 gain=-18.4dB', 'peak cutoff=250 q=2.2 gain=-56.8dB', 'peak cutoff=342 q=1.8 gain=-52.2dB', 'peak cutoff=400 q=2.2 gain=5.2dB', 'peak cutoff=468 q=2.2 gain=-0.2dB', 'peak cutoff=547 q=2.2 gain=-4.0dB', 'peak cutoff=1026 q=1.2 gain=-15.6dB', 'peak cutoff=1404 q=2.0 gain=3.6dB', 'peak cutoff=2249 q=2.0 gain=-5.6dB', 'peak cutoff=2631 q=2.2 gain=6.8dB', 'peak cutoff=3078 q=2.0 gain=-7.6dB', 'peak cutoff=4213 q=2.0 gain=-4.8dB', 'highshelf cutoff=13500 gain=-11.6dB']}]
ORGAN_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=9.8dB', 'peak cutoff=61 q=1.8 gain=4.6dB', 'peak cutoff=97 q=2.0 gain=-18.4dB', 'peak cutoff=250 q=2.0 gain=-52.4dB', 'peak cutoff=342 q=1.8 gain=-51.2dB', 'peak cutoff=400 q=2.2 gain=5.2dB', 'peak cutoff=468 q=2.2 gain=-0.2dB', 'peak cutoff=547 q=2.2 gain=-4.0dB', 'peak cutoff=1026 q=1.4 gain=-6.8dB', 'peak cutoff=2249 q=2.0 gain=-5.4dB', 'peak cutoff=2631 q=2.2 gain=5.4dB', 'peak cutoff=3078 q=2.0 gain=-7.0dB', 'peak cutoff=4213 q=2.0 gain=-4.8dB', 'highshelf cutoff=13500 gain=-11.6dB']}]
FLUTE_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-39.8dB', 'peak cutoff=342 q=1.8 gain=-40.2dB', 'peak cutoff=468 q=2.2 gain=-1.8dB', 'peak cutoff=547 q=2.2 gain=-3.4dB', 'peak cutoff=1026 q=1.4 gain=-13.0dB', 'peak cutoff=2631 q=2.2 gain=4.6dB', 'peak cutoff=3078 q=2.0 gain=-3.6dB', 'highshelf cutoff=13500 gain=-11.6dB']}]
V16 = ('eq16', 'wolf_organ', 'd_chamber16', 'riff_contrast16')                 # this round's on-switches (e_climax16 SHIPS_OFF): all four off is v15 byte for byte
WALK_TRIM16 = (14.6, 35.0, 16.1, 29.1, -5.8, -24.8, -9.1, -13.2, -10.5)
ONDES_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=2.0 gain=-13.4dB', 'peak cutoff=250 q=2.2 gain=-30.0dB', 'peak cutoff=342 q=2.4 gain=-30.0dB', 'peak cutoff=1010 q=0.85 gain=-27dB', 'peak cutoff=1650 q=1.2 gain=-4dB', 'highshelf cutoff=13500 gain=-8.0dB']}]
BASS_EQ16 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=5.0dB', 'peak cutoff=37 q=2.0 gain=20.6dB', 'peak cutoff=47 q=2.5 gain=-5.0dB', 'peak cutoff=61 q=1.8 gain=-1.5dB', 'peak cutoff=71 q=2.2 gain=-2.2dB', 'peak cutoff=97 q=1.6 gain=-25.2dB', 'peak cutoff=114 q=2.4 gain=10.4dB', 'peak cutoff=133 q=1.6 gain=17.0dB', 'peak cutoff=213 q=2.2 gain=6.9dB', 'peak cutoff=250 q=3.2 gain=-1.8dB', 'peak cutoff=292 q=2.2 gain=6.2dB', 'peak cutoff=342 q=3.0 gain=-1.4dB']}]
KICK_EQ16 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=2.0dB', 'peak cutoff=37 q=1.8 gain=13.7dB', 'peak cutoff=47 q=2.4 gain=-13.0dB', 'peak cutoff=61 q=1.8 gain=-1.9dB']}]
GTR_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.6 gain=-17.6dB', 'peak cutoff=114 q=2.4 gain=9.8dB', 'peak cutoff=133 q=1.5 gain=11.8dB', 'peak cutoff=182 q=2.4 gain=-5.0dB', 'peak cutoff=213 q=2.2 gain=6.9dB', 'peak cutoff=250 q=2.8 gain=-26.0dB', 'peak cutoff=292 q=2.4 gain=9.5dB', 'peak cutoff=342 q=3.0 gain=-20.8dB', 'peak cutoff=400 q=2.2 gain=13.5dB', 'peak cutoff=468 q=2.4 gain=3.2dB', 'peak cutoff=547 q=2.4 gain=-4.4dB', 'peak cutoff=641 q=1.8 gain=10.0dB', 'peak cutoff=749 q=2.4 gain=-5.2dB', 'peak cutoff=877 q=1.8 gain=7.0dB', 'peak cutoff=1026 q=1.6 gain=-7.0dB', 'peak cutoff=1200 q=2.2 gain=-0.8dB', 'peak cutoff=1404 q=2.0 gain=8.9dB', 'peak cutoff=1643 q=2.2 gain=-3.8dB', 'peak cutoff=1922 q=2.2 gain=2.0dB', 'peak cutoff=2249 q=2.0 gain=-8.0dB', 'peak cutoff=2631 q=2.2 gain=8.2dB', 'peak cutoff=3078 q=1.8 gain=-9.4dB', 'peak cutoff=3601 q=2.2 gain=4.2dB', 'peak cutoff=4213 q=2.0 gain=-3.2dB']}]
UNDER_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=38 q=1.8 gain=21.6dB', 'peak cutoff=44 q=1.3 gain=55.6dB', 'peak cutoff=61 q=1.5 gain=23.2dB', 'peak cutoff=97 q=1.5 gain=-37.2dB']}]
CLEAN_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=7.8dB', 'peak cutoff=61 q=1.8 gain=3.0dB', 'peak cutoff=97 q=2.0 gain=-15.0dB', 'peak cutoff=250 q=2.2 gain=-54.0dB', 'peak cutoff=342 q=1.8 gain=-49.6dB', 'peak cutoff=400 q=2.2 gain=4.6dB', 'peak cutoff=468 q=2.2 gain=-0.4dB', 'peak cutoff=547 q=2.2 gain=-3.4dB', 'peak cutoff=1026 q=1.2 gain=-15.0dB', 'peak cutoff=1404 q=2.0 gain=2.9dB', 'peak cutoff=2249 q=2.0 gain=-5.4dB', 'peak cutoff=2631 q=2.2 gain=6.6dB', 'peak cutoff=3078 q=2.0 gain=-7.2dB', 'peak cutoff=4213 q=2.0 gain=-3.6dB', 'highshelf cutoff=13500 gain=-9.8dB']}]
ORGAN_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.8 gain=7.8dB', 'peak cutoff=61 q=1.8 gain=3.0dB', 'peak cutoff=97 q=2.0 gain=-15.0dB', 'peak cutoff=250 q=2.0 gain=-49.6dB', 'peak cutoff=342 q=1.8 gain=-48.6dB', 'peak cutoff=400 q=2.2 gain=4.6dB', 'peak cutoff=468 q=2.2 gain=-0.4dB', 'peak cutoff=547 q=2.2 gain=-3.4dB', 'peak cutoff=1026 q=1.4 gain=-6.2dB', 'peak cutoff=2249 q=2.0 gain=-5.2dB', 'peak cutoff=2631 q=2.2 gain=5.2dB', 'peak cutoff=3078 q=2.0 gain=-6.6dB', 'peak cutoff=4213 q=2.0 gain=-3.6dB', 'highshelf cutoff=13500 gain=-9.8dB']}]
FLUTE_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-37.0dB', 'peak cutoff=342 q=1.8 gain=-37.6dB', 'peak cutoff=468 q=2.2 gain=-2.0dB', 'peak cutoff=547 q=2.2 gain=-2.8dB', 'peak cutoff=1026 q=1.4 gain=-12.4dB', 'peak cutoff=2631 q=2.2 gain=4.4dB', 'peak cutoff=3078 q=2.0 gain=-3.2dB', 'highshelf cutoff=13500 gain=-9.8dB']}]
V15 = ('eq15', 'e_cath_calm', 'd_hush_clean', 'e_riff_prism')                # v15's switches
ONDES_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=2.0 gain=-11.2dB', 'peak cutoff=250 q=2.2 gain=-29.0dB', 'peak cutoff=342 q=2.4 gain=-29.0dB', 'peak cutoff=1010 q=0.85 gain=-27dB', 'peak cutoff=1650 q=1.2 gain=-4dB', 'highshelf cutoff=13500 gain=-7.0dB']}]
BASS_EQ15 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=5.0dB', 'peak cutoff=37 q=2.0 gain=20.9dB', 'peak cutoff=47 q=2.5 gain=-5.0dB', 'peak cutoff=61 q=1.8 gain=-3.9dB', 'peak cutoff=71 q=2.2 gain=-1.4dB', 'peak cutoff=97 q=1.6 gain=-21.4dB', 'peak cutoff=114 q=2.4 gain=8.6dB', 'peak cutoff=133 q=1.6 gain=16.8dB', 'peak cutoff=213 q=2.2 gain=4.5dB', 'peak cutoff=292 q=2.2 gain=4.4dB']}]
KICK_EQ15 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=2.0dB', 'peak cutoff=37 q=1.8 gain=13.9dB', 'peak cutoff=47 q=2.4 gain=-13.1dB', 'peak cutoff=61 q=1.8 gain=-3.9dB']}]
GTR_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.6 gain=-14.2dB', 'peak cutoff=114 q=2.4 gain=7.6dB', 'peak cutoff=133 q=1.5 gain=11.6dB', 'peak cutoff=182 q=2.4 gain=-5.0dB', 'peak cutoff=213 q=2.2 gain=4.5dB', 'peak cutoff=250 q=2.6 gain=-23.2dB', 'peak cutoff=292 q=2.4 gain=7.6dB', 'peak cutoff=342 q=2.8 gain=-18.0dB', 'peak cutoff=400 q=2.2 gain=10.8dB', 'peak cutoff=468 q=2.4 gain=2.4dB', 'peak cutoff=547 q=2.4 gain=-3.8dB', 'peak cutoff=641 q=1.8 gain=8.6dB', 'peak cutoff=749 q=2.4 gain=-3.4dB', 'peak cutoff=877 q=1.8 gain=6.4dB', 'peak cutoff=1026 q=1.6 gain=-6.2dB', 'peak cutoff=1404 q=2.0 gain=7.2dB', 'peak cutoff=1643 q=2.2 gain=-3.2dB', 'peak cutoff=1922 q=2.2 gain=1.6dB', 'peak cutoff=2249 q=2.0 gain=-7.2dB', 'peak cutoff=2631 q=2.2 gain=8.2dB', 'peak cutoff=3078 q=1.8 gain=-8.0dB', 'peak cutoff=3601 q=2.2 gain=4.0dB', 'peak cutoff=4213 q=2.0 gain=-2.3dB']}]
UNDER_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=38 q=1.8 gain=20.5dB', 'peak cutoff=44 q=1.3 gain=50.8dB', 'peak cutoff=61 q=1.5 gain=20.5dB', 'peak cutoff=97 q=1.5 gain=-36.0dB']}]
CLEAN_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=2.0 gain=-11.8dB', 'peak cutoff=250 q=2.2 gain=-50.5dB', 'peak cutoff=342 q=1.8 gain=-46.0dB', 'peak cutoff=400 q=2.2 gain=3.6dB', 'peak cutoff=468 q=2.2 gain=-1.0dB', 'peak cutoff=547 q=2.2 gain=-3.0dB', 'peak cutoff=1026 q=1.2 gain=-14.2dB', 'peak cutoff=1404 q=2.0 gain=1.4dB', 'peak cutoff=2249 q=2.0 gain=-4.6dB', 'peak cutoff=2631 q=2.2 gain=6.4dB', 'peak cutoff=3078 q=2.0 gain=-5.8dB', 'peak cutoff=4213 q=2.0 gain=-2.4dB', 'highshelf cutoff=13500 gain=-7.0dB']}]
ORGAN_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=2.0 gain=-11.8dB', 'peak cutoff=250 q=2.0 gain=-46.0dB', 'peak cutoff=342 q=1.8 gain=-45.0dB', 'peak cutoff=400 q=2.2 gain=3.6dB', 'peak cutoff=468 q=2.2 gain=-1.0dB', 'peak cutoff=547 q=2.2 gain=-3.0dB', 'peak cutoff=1026 q=1.4 gain=-5.4dB', 'peak cutoff=2249 q=2.0 gain=-4.4dB', 'peak cutoff=2631 q=2.2 gain=5.0dB', 'peak cutoff=3078 q=2.0 gain=-5.2dB', 'peak cutoff=4213 q=2.0 gain=-2.4dB', 'highshelf cutoff=13500 gain=-7.0dB']}]
FLUTE_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-33.5dB', 'peak cutoff=342 q=1.8 gain=-34.0dB', 'peak cutoff=468 q=2.2 gain=-2.6dB', 'peak cutoff=547 q=2.2 gain=-2.4dB', 'peak cutoff=1026 q=1.4 gain=-11.6dB', 'peak cutoff=2631 q=2.2 gain=4.2dB', 'peak cutoff=3078 q=2.0 gain=-2.0dB', 'highshelf cutoff=13500 gain=-7.0dB']}]
V14 = ('eq14', 'd_hush', 'a_arc', 'chord_lift', 'e_bloom')   # v14's switches
WALK_TRIM15 = (14.6, 34.9, 16.0, 29.0, -3.5, -22.5, -7.0, -11.0, -8.5)   # dB per walk key (E..C) under eq15: restores walk spread <= 1.8 dB & bar1/key1 -28.4/-27.1!
WALK_TRIM14 = (6.0, 18.4, 6.2, 18.2, 7.2, -1.8, 6.2, 2.8, 3.8)   # dB per walk key (E..C): tightens spread 5.1 -> <= 2.2 dB while keeping key 1 (E) seam & all 12 pitches untouched!
ONDES_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=2.0 gain=-5.5dB', 'peak cutoff=250 q=2.2 gain=-12.8dB', 'peak cutoff=342 q=2.4 gain=-24.5dB', 'peak cutoff=1010 q=0.85 gain=-27dB', 'peak cutoff=1650 q=1.2 gain=-4dB']}]
BASS_EQ14 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=5.0dB', 'peak cutoff=37 q=2.0 gain=20.0dB', 'peak cutoff=47 q=2.5 gain=0.2dB', 'peak cutoff=61 q=1.8 gain=-2.6dB', 'peak cutoff=97 q=1.6 gain=-18.6dB', 'peak cutoff=114 q=2.4 gain=2.4dB', 'peak cutoff=133 q=1.6 gain=18.2dB', 'peak cutoff=213 q=2.2 gain=2.6dB', 'peak cutoff=292 q=2.2 gain=3.8dB']}]
KICK_EQ14 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=2.0dB', 'peak cutoff=37 q=1.8 gain=13.2dB', 'peak cutoff=47 q=2.4 gain=-8.2dB', 'peak cutoff=61 q=1.8 gain=-2.8dB']}]
GTR_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.6 gain=-11.2dB', 'peak cutoff=114 q=2.4 gain=2.0dB', 'peak cutoff=133 q=1.5 gain=13.2dB', 'peak cutoff=182 q=2.4 gain=-3.4dB', 'peak cutoff=213 q=2.2 gain=2.2dB', 'peak cutoff=250 q=2.6 gain=-12.4dB', 'peak cutoff=292 q=2.4 gain=5.8dB', 'peak cutoff=342 q=2.8 gain=-12.2dB', 'peak cutoff=400 q=2.2 gain=8.8dB', 'peak cutoff=468 q=2.4 gain=-1.2dB', 'peak cutoff=547 q=2.4 gain=-2.6dB', 'peak cutoff=641 q=1.8 gain=3.6dB', 'peak cutoff=749 q=2.4 gain=-2.2dB', 'peak cutoff=877 q=1.8 gain=4.6dB', 'peak cutoff=1026 q=1.6 gain=-5.4dB', 'peak cutoff=1404 q=2.0 gain=4.0dB', 'peak cutoff=1643 q=2.2 gain=-1.6dB', 'peak cutoff=2249 q=2.0 gain=-5.2dB', 'peak cutoff=2631 q=2.2 gain=5.6dB', 'peak cutoff=3078 q=1.8 gain=-5.6dB', 'peak cutoff=3601 q=2.2 gain=1.4dB', 'peak cutoff=4213 q=2.0 gain=-2.2dB']}]
UNDER_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.3 gain=22.5dB', 'peak cutoff=61 q=1.5 gain=7.5dB', 'peak cutoff=97 q=1.5 gain=-30.5dB']}]
CLEAN_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=2.0 gain=-6.8dB', 'peak cutoff=250 q=2.2 gain=-35.5dB', 'peak cutoff=342 q=1.8 gain=-38.0dB', 'peak cutoff=400 q=2.2 gain=3.2dB', 'peak cutoff=468 q=2.2 gain=-2.6dB', 'peak cutoff=547 q=2.2 gain=-2.6dB', 'peak cutoff=1026 q=1.2 gain=-14.2dB', 'peak cutoff=2249 q=2.0 gain=-3.0dB', 'peak cutoff=2631 q=2.2 gain=4.4dB', 'peak cutoff=3078 q=2.0 gain=-3.6dB', 'peak cutoff=4213 q=2.0 gain=-1.6dB']}]
ORGAN_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=2.0 gain=-6.8dB', 'peak cutoff=250 q=2.0 gain=-30.5dB', 'peak cutoff=342 q=1.8 gain=-35.5dB', 'peak cutoff=400 q=2.2 gain=3.2dB', 'peak cutoff=468 q=2.2 gain=-2.4dB', 'peak cutoff=547 q=2.2 gain=-2.6dB', 'peak cutoff=1026 q=1.4 gain=-5.4dB', 'peak cutoff=2249 q=2.0 gain=-2.6dB', 'peak cutoff=2631 q=2.2 gain=3.4dB', 'peak cutoff=3078 q=2.0 gain=-3.2dB', 'peak cutoff=4213 q=2.0 gain=-1.6dB']}]
FLUTE_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-21.0dB', 'peak cutoff=342 q=1.8 gain=-26.0dB', 'peak cutoff=468 q=2.2 gain=-3.6dB', 'peak cutoff=547 q=2.2 gain=-2.4dB', 'peak cutoff=1026 q=1.4 gain=-11.6dB', 'peak cutoff=2631 q=2.2 gain=2.4dB', 'peak cutoff=3078 q=2.0 gain=-1.6dB']}]
V13 = ('eq13', 'harm_bloom', 'd_round2', 'a_prism', 'orch_pulse')   # v13's switches (a_prism ships off)
WALK_TRIM13 = (0.0, 1.8, -0.4, 3.2, -0.4, -2.4, 0.0, -1.2, -0.4)     # dB per walk key (E..C) taming C# (-29.5) / D# (-22.4) EQ spread without touching pitches!
ONDES_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.4 gain=-15.4dB', 'peak cutoff=1010 q=0.85 gain=-27dB', 'peak cutoff=1650 q=1.2 gain=-4dB']}]
WOLF_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=1010 q=0.85 gain=-24dB', 'peak cutoff=1650 q=1.2 gain=-4dB']}]
BASS_EQ13 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.0dB', 'peak cutoff=37 q=2.0 gain=17.8dB', 'peak cutoff=47 q=2.5 gain=-3.2dB', 'peak cutoff=61 q=1.8 gain=-5.6dB', 'peak cutoff=97 q=1.6 gain=-14.0dB', 'peak cutoff=133 q=1.6 gain=15.8dB', 'peak cutoff=213 q=2.2 gain=1.6dB', 'peak cutoff=292 q=2.2 gain=3.2dB']}]
KICK_EQ13 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.0dB', 'peak cutoff=37 q=1.8 gain=16.8dB', 'peak cutoff=47 q=2.4 gain=-2.6dB', 'peak cutoff=61 q=1.8 gain=-2.8dB']}]
GTR_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.6 gain=-8.6dB', 'peak cutoff=133 q=1.5 gain=12.0dB', 'peak cutoff=182 q=2.4 gain=-3.2dB', 'peak cutoff=213 q=2.2 gain=1.2dB', 'peak cutoff=250 q=2.6 gain=-8.4dB', 'peak cutoff=292 q=2.4 gain=5.4dB', 'peak cutoff=342 q=2.8 gain=-11.2dB', 'peak cutoff=400 q=2.2 gain=8.0dB', 'peak cutoff=468 q=2.4 gain=-1.6dB', 'peak cutoff=547 q=2.4 gain=-2.2dB', 'peak cutoff=641 q=1.8 gain=2.8dB', 'peak cutoff=749 q=2.4 gain=-1.2dB', 'peak cutoff=877 q=1.8 gain=4.4dB', 'peak cutoff=1026 q=1.6 gain=-5.2dB', 'peak cutoff=1404 q=2.0 gain=3.6dB', 'peak cutoff=1643 q=2.2 gain=-1.4dB', 'peak cutoff=2249 q=2.0 gain=-5.2dB', 'peak cutoff=2631 q=2.2 gain=5.4dB', 'peak cutoff=3078 q=1.8 gain=-5.4dB', 'peak cutoff=3601 q=2.2 gain=1.4dB', 'peak cutoff=4213 q=2.0 gain=-2.0dB']}]
UNDER_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=44 q=1.4 gain=8.2dB', 'peak cutoff=97 q=1.5 gain=-15.0dB']}]
CLEAN_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.2 gain=-17.6dB', 'peak cutoff=342 q=1.8 gain=-30.5dB', 'peak cutoff=400 q=2.2 gain=2.6dB', 'peak cutoff=468 q=2.2 gain=-3.2dB', 'peak cutoff=547 q=2.2 gain=-2.6dB', 'peak cutoff=1026 q=1.2 gain=-13.8dB', 'peak cutoff=2249 q=2.0 gain=-3.0dB', 'peak cutoff=2631 q=2.2 gain=4.2dB', 'peak cutoff=3078 q=2.0 gain=-3.4dB', 'peak cutoff=4213 q=2.0 gain=-1.4dB']}]
ORGAN_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-17.6dB', 'peak cutoff=342 q=1.8 gain=-30.5dB', 'peak cutoff=400 q=2.2 gain=2.6dB', 'peak cutoff=468 q=2.2 gain=-3.0dB', 'peak cutoff=547 q=2.2 gain=-2.6dB', 'peak cutoff=1026 q=1.4 gain=-5.2dB', 'peak cutoff=2249 q=2.0 gain=-2.6dB', 'peak cutoff=2631 q=2.2 gain=3.2dB', 'peak cutoff=3078 q=2.0 gain=-3.0dB', 'peak cutoff=4213 q=2.0 gain=-1.4dB']}]
LEAD_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=468 q=2.2 gain=-2.0dB', 'peak cutoff=547 q=2.2 gain=-2.0dB', 'peak cutoff=1026 q=1.2 gain=-10.8dB', 'peak cutoff=2249 q=2.0 gain=-4.2dB', 'peak cutoff=2631 q=2.2 gain=3.0dB', 'peak cutoff=3078 q=1.8 gain=-4.0dB', 'peak cutoff=4213 q=2.0 gain=-1.6dB']}]
FLUTE_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-14.0dB', 'peak cutoff=342 q=1.8 gain=-21.5dB', 'peak cutoff=468 q=2.2 gain=-3.6dB', 'peak cutoff=547 q=2.2 gain=-2.4dB', 'peak cutoff=1026 q=1.4 gain=-11.4dB', 'peak cutoff=2631 q=2.2 gain=2.2dB', 'peak cutoff=3078 q=2.0 gain=-1.4dB']}]
V12 = ('eq12', 'cath_bare', 'd_color2', 'sung_arc', 'riff_sync')   # v12's switches
ONDES_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.4 gain=-7.4dB', 'peak cutoff=1010 q=0.85 gain=-25dB', 'peak cutoff=1650 q=1.2 gain=-4dB']}]
WOLF_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=1010 q=0.85 gain=-22dB', 'peak cutoff=1650 q=1.2 gain=-4dB']}]
BASS_EQ12 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.0dB', 'peak cutoff=37 q=2.0 gain=17.4dB', 'peak cutoff=47 q=2.5 gain=-2.4dB', 'peak cutoff=61 q=1.8 gain=-6.0dB', 'peak cutoff=97 q=1.6 gain=-9.2dB', 'peak cutoff=133 q=1.6 gain=13.8dB']}]
KICK_EQ12 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.2dB', 'peak cutoff=37 q=1.8 gain=16.2dB', 'peak cutoff=47 q=2.4 gain=-1.8dB', 'peak cutoff=61 q=1.8 gain=-3.4dB']}]
GTR_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.6 gain=-5.4dB', 'peak cutoff=133 q=1.5 gain=10.2dB', 'peak cutoff=250 q=2.6 gain=-2.0dB', 'peak cutoff=292 q=2.8 gain=1.6dB', 'peak cutoff=342 q=2.8 gain=-4.4dB', 'peak cutoff=400 q=2.8 gain=1.6dB', 'peak cutoff=547 q=2.4 gain=-1.8dB', 'peak cutoff=1026 q=1.4 gain=-3.2dB', 'peak cutoff=2249 q=2.0 gain=-2.4dB']}]
UNDER_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.5 gain=-10.8dB']}]
CLEAN_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.2 gain=-7.4dB', 'peak cutoff=342 q=1.8 gain=-18.0dB', 'peak cutoff=1026 q=1.1 gain=-9.8dB']}]
ORGAN_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-7.4dB', 'peak cutoff=342 q=1.8 gain=-18.2dB']}]
LEAD_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.1 gain=-8.2dB', 'peak cutoff=2249 q=2.0 gain=-2.0dB']}]
FLUTE_GAIN = '-7.5dB'
FLUTE_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.2 gain=-6.2dB', 'peak cutoff=1026 q=1.8 gain=-4.5dB']}]
V11 = ('sub1', 'cath_drop', 'sung_ghost', 'g_swell', 'riff_turn')   # v11's switches
ONDES_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.4 gain=-4.5dB', 'peak cutoff=1010 q=0.85 gain=-24dB', 'peak cutoff=1650 q=1.2 gain=-4dB']}]
WOLF_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=1010 q=0.85 gain=-22dB', 'peak cutoff=1650 q=1.2 gain=-4dB']}]
BASS_EQ11 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=2.8dB', 'peak cutoff=37 q=2.0 gain=16.4dB', 'peak cutoff=47 q=2.5 gain=-3.8dB', 'peak cutoff=61 q=1.8 gain=-6.4dB', 'peak cutoff=97 q=1.6 gain=-6.6dB', 'peak cutoff=133 q=1.6 gain=11.0dB']}]
KICK_EQ11 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.0dB', 'peak cutoff=37 q=1.8 gain=15.2dB', 'peak cutoff=47 q=2.4 gain=-3.0dB', 'peak cutoff=61 q=1.8 gain=-3.8dB']}]
GTR_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.6 gain=-3.6dB', 'peak cutoff=133 q=1.5 gain=7.2dB', 'peak cutoff=1026 q=1.4 gain=-2.2dB']}]
UNDER_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.5 gain=-8.5dB']}]
CLEAN_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.2 gain=-5.2dB', 'peak cutoff=342 q=1.6 gain=-13.5dB', 'peak cutoff=1026 q=1.1 gain=-8.5dB']}]
ORGAN_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=250 q=2.0 gain=-5.2dB', 'peak cutoff=342 q=1.6 gain=-13.5dB']}]
LEAD_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.1 gain=-7.0dB']}]
V10 = ('sub2', 'riff_phrase', 'sung_pulse', 'cath_pop', 'a_crown')   # v10's switches
ONDES_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.4 gain=-4.2dB', 'peak cutoff=1010 q=0.85 gain=-22dB', 'peak cutoff=1650 q=1.2 gain=-4dB']}]
WOLF_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=1010 q=0.85 gain=-20dB', 'peak cutoff=1650 q=1.2 gain=-4dB']}]
BASS_EQ10 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=2.8dB', 'peak cutoff=38 q=1.5 gain=13.2dB', 'peak cutoff=61 q=1.8 gain=-6.2dB', 'peak cutoff=97 q=1.6 gain=-5.2dB', 'peak cutoff=133 q=1.6 gain=9.5dB']}]
KICK_EQ10 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.2dB', 'peak cutoff=38 q=1.4 gain=12.4dB', 'peak cutoff=61 q=1.8 gain=-3.5dB']}]
GTR_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.6 gain=-2.5dB', 'peak cutoff=133 q=1.5 gain=6dB', 'peak cutoff=1026 q=1.4 gain=-1.8dB']}]
UNDER_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=1.5 gain=-5.5dB']}]
CLEAN_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=1.5 gain=-9dB', 'peak cutoff=1026 q=1.1 gain=-7.5dB']}]
ORGAN_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=1.5 gain=-9dB']}]
LEAD_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.1 gain=-6dB']}]
V9 = ('sub3', 'e_cathedral', 'riff_arc', 'd_color', 'g_build2')   # v9's switches
ONDES_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=2.0 gain=-2.0dB', 'peak cutoff=1010 q=0.85 gain=-20dB', 'peak cutoff=1650 q=1.2 gain=-4dB']}]
WOLF_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=1010 q=0.85 gain=-18dB', 'peak cutoff=1650 q=1.2 gain=-4dB']}]
BASS_EQ9 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=2.8dB', 'peak cutoff=38 q=1.5 gain=10.2dB', 'peak cutoff=61 q=1.8 gain=-5.4dB', 'peak cutoff=92 q=1.2 gain=-3.4dB', 'peak cutoff=133 q=1.6 gain=7.4dB']}]
KICK_EQ9 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.2dB', 'peak cutoff=38 q=1.4 gain=9.5dB', 'peak cutoff=61 q=1.8 gain=-3.0dB']}]
GTR_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=133 q=1.5 gain=4.2dB']}]
CLEAN_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=1.4 gain=-5.8dB', 'peak cutoff=1026 q=1.1 gain=-5.5dB']}]
ORGAN_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=1.4 gain=-5.8dB']}]
LEAD_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.1 gain=-4.2dB']}]
V8 = ('a_verse', 'e_home', 'wolf_seam', 'sub4', 'd_soar')   # v8's switches
ONDES_EQ8 = [{'type': 'eq', 'bands': ['peak cutoff=1010 q=0.85 gain=-16dB', 'peak cutoff=1650 q=1.2 gain=-4dB']}]
BASS_EQ8 = [{'type': 'eq', 'bands': ['lowshelf cutoff=42 gain=1.5dB', 'peak cutoff=38 q=1.3 gain=3.5dB', 'peak cutoff=61 q=1.6 gain=-3.4dB', 'peak cutoff=133 q=1.0 gain=3.5dB']}]
KICK_EQ8 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=2.5dB', 'peak cutoff=38 q=1.1 gain=3dB']}]
GTR_EQ8 = [{'type': 'eq', 'bands': ['peak cutoff=133 q=1.0 gain=2dB']}]
CLEAN_EQ8 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=1.3 gain=-2.2dB', 'peak cutoff=1026 q=1.0 gain=-2.2dB']}]
ORGAN_EQ8 = [{'type': 'eq', 'bands': ['peak cutoff=342 q=1.3 gain=-2.5dB']}]
WALK_IN8_DB, WOLF_TAIL_DB, E_ORG_UP = 5.0, 7.5, 3.5
V7 = ('chug3', 'clear2444', 'e_crown', 'walk_in', 'eq_pure')   # v7's switches
BASS_EQ7 = [{'type': 'eq', 'bands': ['peak cutoff=38 q=0.9 gain=1.5dB']}]
LEAD2_GAIN, WALK_IN_DB = '-7dB', 4.5
V6 = ('mellow', 'fade', 'buildg', 'clean5', 'room')   # v6's switches
ONDES_EQ = [{'type': 'eq', 'bands': ['peak cutoff=1010 q=1.0 gain=-6dB']}]
V5 = ('two', 'round', 'answer', 'big', 'calm')   # v5's switches
CO_ONDES = {'co-ondes': {'extends': 'ondes', 'gain': '-12dB', 'fx': []}}   # dry ondes: 0.0 dB pitch/length spread, 71.6 dB wolf beat depth
V4 = ('two', 'even', 'pure')                   # v4's switches
EVEN = {'root': (2.3, 0.3, 3.8, -4.5, 1.0, 0.0, -3.6, -0.9, -4.0), 'fifth': (4.3, 2.6, 0.0, -2.5, -4.1, -1.0, 0.8, -0.5, 0.5)}   # dB on each of the walk's ondes notes, key by key, from a reading of each alone (walklev.py)
EVEN12 = {False: {'root': {'G': -1.0, 'D': -6.3, 'A': 1.1}, 'fifth': {'G': 0.6, 'D': 5.0, 'A': 0.8}},    # and on the three later pairs: as they are, one bar;
          True: {'root': {'G': -1.0, 'D': -5.5, 'A': 1.1}, 'fifth': {'G': 4.3, 'D': 5.3, 'A': 2.3}}}      # and two bars long (the same note at another length reads up to 3.7 dB apart)
V3 = ('twelve', 'tune', 'under')               # this round's switches: all three off is v2 byte for byte
STRINGS = ('lead', 'clean')                    # the plucked ones that carry the tune
WALK = (('E', 40), ('B', 47), ('F#', 42), ('C#', 49), ('G#', 44), ('D#', 39), ('A#', 46), ('F', 41), ('C', 48))   # the nine keys before this song's four, and each one's low root
PRE = 2                                        # bars of four to each key of the walk
GROW = {'G': -3, 'D': -2, 'A': -1, 'E': 0}     # dB on the band's tracks, key by key
BAND = ('left', 'right', 'bass', 'kick', 'snare', 'metal', 'toms', 'organ', 'lead')
KIT = ('kick', 'snare', 'metal', 'toms')


def name(midi):
    return f'{NAMES[midi % 12]}{midi // 12 - 1}'


def form():
    out, beat = [], 0.0
    if ON['walk']:
        out.append(('the walk so far', beat, PRE * len(WALK), 4)); beat += PRE * len(WALK) * 4
    for key, root, beats, _, bars in KEYS:
        for title, n in ((f'{key}: said', SAID), (f'{key}: the riff', RIFF), (f'{key}: sung', bars - SAID - RIFF)):
            out.append((title, beat, n, beats)); beat += n * beats
        if ON['twelve'] and key != 'E':
            out.append((f'{key} and its fifth', beat, 2 if ON['two'] else 1, beats)); beat += beats * (2 if ON['two'] else 1)
    out.append(('the wolf', beat, WOLF, 7)); beat += WOLF * 7
    return out, beat


def build():
    T = {k: [] for k in list(GAIN) + (['root', 'fifth'] if ON['walk'] or ON['twelve'] else []) + (['under'] if ON['walk'] and ON['under'] else []) + (['lead2'] if ON['e_crown'] or ON['a_crown'] or ON['orch_pulse'] or ON['riff_weave17'] or ON['e_rift18'] or ON['d_spark18'] or ON['a_vault19'] else []) + (['flute'] if ON['cath_bare'] or ON['d_color2'] or ON['sung_arc'] or ON['d_round2'] or ON['a_prism'] or ON['orch_pulse'] or ON['a_arc'] or ON['e_bloom'] or ON['sung_weave18'] else [])}
    def note(tr, at, length, pitch, vel=0.9, cents=0.0, **more):    # at and length in beats; EVERY pitched note carries its own bend
        n = {'at': round(at, 4), 'len': round(length, 4), 'pitch': pitch if isinstance(pitch, str) else name(pitch), 'vel': vel, **more}
        if tr not in ('kick', 'snare', 'metal', 'toms'):
            n['bend'] = round(cents / 100, 5)
        T[tr].append(n)
    s0 = 0.0
    if ON['walk']:                                                  # ---- the walk so far: nine keys, nine just fifths
        for i, (key, root) in enumerate(WALK):
            c, at = OPENER + i * STEP, i * PRE * 4.0                # the opener's pitch, and 1.955 cents more with every key
            wt = ((((((((WALK_TRIM23 if ON['eq23'] else WALK_TRIM22) if ON['eq22'] else WALK_TRIM21) if ON['eq21'] else WALK_TRIM20) if ON['eq20'] else WALK_TRIM19) if ON['walk_trim19'] else WALK_TRIM18) if ON['walk_lift18'] else WALK_TRIM17) if ON['eq17'] else WALK_TRIM16) if ON['eq16'] else WALK_TRIM15) if ON['eq15'] else (WALK_TRIM14 if ON['eq14'] else WALK_TRIM13)
            lev = lambda tr: ({'gain': f'{wt[i]:.1f}dB'} if ON['eq13'] and wt[i] else {}) if ON['calm'] else ({'gain': f'{EVEN[tr][i]:.1f}dB'} if ON['even'] else {})
            note('root', at, PRE * 4 - 0.1, root + 12, 0.7, c, **lev('root'))
            note('fifth', at + 4, PRE * 4 - 4.1, root + 19, 0.6, c + STEP, **lev('fifth'))   # a tempered fifth and 1.955 cents: 3 to 2; the next key's root
            t = at
            c_wvel = min(0.98, round(0.7 * (10 ** (wt[i] / 28)), 3)) if (ON['eq13'] and wt[i]) else 0.7
            for d, dur in zip(HOOK[i % 4], KEYS[0][3]):             # one phrase of the hook, in bars of four as G will say it
                note('clean', t, dur * 0.95, root + 24 + PENT[d % 5] + 12 * (d // 5), c_wvel, c)
                t += dur
            if i >= 4:                                              # a hat counts from the fifth key (3-sixteenth cells with chug3)
                if ON['chug3']:
                    for s in range(0, PRE * 16, 3):
                        note('metal', at + s / 4, 0.25, 'h', 0.3)
                else:
                    for q in range(PRE * 4):
                        note('metal', at + q, 0.25, 'h', 0.3)
                if ON['under']:                                     # and a third ondes is the floor: the root an octave under
                    note('under', at, PRE * 4 - 0.1, root, 0.7, c, **lev('under'))
                if ON['orch_pulse']:                                # bar-2 whisper flute octave breath as fifth enters (0 pitch impact on ondes, huge bar-to-bar orchestration!)
                    note('flute', at + 4, 3.6, root + 24, 0.30, c)
        s0 = PRE * len(WALK) * 4.0
    for k, (key, root, beats, beat, bars) in enumerate(KEYS):
        c = k * STEP
        for b in range(bars):
            at = s0 + b * beats
            part = 'said' if b < SAID else 'riff' if b < SAID + RIFF else 'sung'
            if part == 'said':
                t = at
                for d, dur in zip(HOOK[b % 4], beat):
                    note('clean', t, dur * 0.95, root + 24 + PENT[d % 5] + 12 * (d // 5), 0.8, c)
                    t += dur
                note('bass', at, beats - 0.2, root, 0.75, c)
                if ON['d_color2']:
                    if key == 'D' and ON['pure']:                   # warm pure-fifth organ breath under D: said (separates sec 6 from G: said!)
                        f0d = A4 * 2 ** ((root + 12 - 69) / 12 + c / 1200)
                        for r0 in (1, 1.5, 2):
                            T['organ'].append({'at': round(at, 4), 'len': round(beats - 0.2, 4), 'pitch': f'{f0d * r0:.4f}hz', 'vel': 0.36})
                    elif key == 'A':                                # floating mellotron-flute fifth halo over A: said (separates sec 8 from sec 6!)
                        note('flute', at, beats - 0.2, f'{name(root + 24)},{name(root + 31)}', 0.72, c)
                        if ON['e_chamber21'] and ON['pure']:
                            f0a = A4 * 2 ** ((root + 12 - 69) / 12 + c / 1200)
                            for r0 in (1, 1.5, 2):
                                T['organ'].append({'at': round(at, 4), 'len': round(beats - 0.2, 4), 'pitch': f'{f0a * r0:.4f}hz', 'vel': 0.28})
                    elif key == 'E':                                # whisper 3-sixteenth ride shimmer + high flute over E: said (separates sec 12 from sec 6!)
                        for s_e in range(0, beats * 4, 3):
                            note('metal', at + s_e / 4, 0.55, 'rd', 0.36 if s_e % 6 == 0 else 0.26)
                        if b >= 2:
                            note('flute', at, beats - 0.2, f'{name(root + 24)},{name(root + 31)}', 0.64, c)
                        if ON['e_bright23'] and b in (1, 3):
                            note('clean', at + 1.5, beats - 2.0, f'{name(root + 36)},{name(root + 43)}', 0.58, c)
                if ON['orch_pulse']:
                    if b == 1:
                        for q_st, pc_st in ((0.75, 't1'), (2.25, 't2')):
                            note('toms', at + q_st, 0.25, pc_st, 0.42)
                    elif b == 2:
                        note('clean', at + 0.75, beats - 1.2, f'{name(root + 31)},{name(root + 36)}', 0.50, c)
                    elif b == 3:
                        note('snare', at + beats - 0.75, 0.2, 'ss', 0.52)
                        note('toms', at + beats - 1.5, 0.25, 'ft', 0.48)
                if ON['chord_lift'] and b >= 1:                     # bar-by-bar modal pentatonic clean dyads across said bars 2-4 (lifts harmony barvariety!)
                    cl_dy = ((root + 24 + PENT[1], root + 24 + PENT[3]), (root + 24 + PENT[2], root + 24 + PENT[4]), (root + 24 + PENT[3], root + 36 + PENT[0]))[b - 1]
                    note('clean', at + 1.5, beats - 2.0, f'{name(cl_dy[0])},{name(cl_dy[1])}', 0.48, c)
                continue
            n = b - SAID                                            # bars since the riff began
            m = b - SAID - RIFF                                     # bars since the singing began
            onbass = part == 'sung' and key == 'A' and m < 4        # in A the bass sings it first (Five to Three's way)
            d_bass = part == 'sung' and ON['round'] and key == 'D' and 2 <= m < 10   # in D: bass sings the 3rd voice of the round two bars late
            if part == 'sung':
                t = at
                for idx_h, (d, dur) in enumerate(zip(HOOK[m % 4], beat)):
                    p = PENT[d % 5] + 12 * (d // 5)
                    if onbass:
                        note('bass', t, dur * 0.94, root + p, 0.92, c)
                        if ON['answer'] and m == 3:                 # lead answers bar 4 of the bass verse
                            note('lead', t, dur * 0.94, root + 24 + p, 0.85, c)
                    else:
                        l_oct = 36 if (ON['d_soar'] and key == 'D' and m >= 10) else 24
                        l_vel = (0.56 if ON['e_cath_calm'] else 0.72) if (ON['cath_pop'] and ON['e_cathedral'] and key == 'E' and m < 4) else 0.9
                        l_dur = dur * 0.94
                        if ON['cath_drop'] and ON['e_cathedral'] and key == 'E' and m == 3 and (t - at) >= beats - 2.01:
                            l_dur = max(0.25, (at + beats - 1.75) - t)
                            if t < at + beats - 1.8:
                                note('lead', t, l_dur, root + l_oct + p, l_vel, c)
                        elif ((ON['d_round2'] and not ON['d_hush']) or ON['d_hush_clean']) and key == 'D' and m == 9 and (t - at) >= beats - 1.55:
                            pass
                        elif ON['e_cath_calm'] and ON['e_cathedral'] and key == 'E' and m < 4 and not (m == 0 and idx_h == 0):
                            pass
                        elif ON['d_hush_clean'] and key == 'D' and m < 10 and ((m % 2 == 0 and idx_h in (2, 3, 4)) or (m % 2 == 1 and idx_h in (1, 2, 3, 4))):
                            pass
                        else:
                            note('lead', t, ((3.5 if idx_h == 0 else 2.6) if (ON['e_cath_calm'] and ON['e_cathedral'] and key == 'E' and m < 4) else (((1.8 if (ON['d_spark18'] and m == 9) else 2.8) if (m % 2 == 1 and idx_h == 0) else 2.4) if (ON['d_hush_clean'] and key == 'D' and m < 10 and idx_h in (0, 1)) else l_dur)), root + l_oct + p, l_vel, c)
                        if ON['answer'] and key == 'A' and (m >= 4 if ON['clean5'] else m >= 8):
                            cv = 0.65 if (ON['clear2444'] or not ON['clean5']) else (0.55 if m < 8 else 0.68)
                            note('clean', t, dur * 0.94, root + 36 + p, cv, c)
                    if key == 'E' and ((ON['e_home'] and not ON['e_cathedral']) or not ON['clean5'] or m >= 4):   # at home everyone has it (e_cathedral holds clean until bar 5 slam!)
                        note('clean', t, dur * 0.94, root + 36 + p, 0.7, c)
                    if ON['g_build2'] and key == 'G' and m >= 16:   # soft clean doubling across G: sung's final 4 bars
                        note('clean', t, dur * 0.94, root + 36 + p, 0.58, c)
                    if ON['e_crown'] and key == 'E' and m >= 8:      # twin-lead octave-below climax across final 8 bars of 7/4 homecoming
                        note('lead2', t, dur * 0.94, root + 12 + p, 0.86, c)
                    if ON['d_spark18'] and key == 'D' and m >= 10 and (m % 2 == 0 or idx_h == 0):
                        note('lead2', t, dur * 0.94, root + 12 + p, 0.86 if m == 10 else 0.72, c)
                    if ON['a_crown'] and key == 'A' and m >= 8:      # twin-lead octave-below culmination across A: sung bars 9-12 (exact +3.91 c bend!)
                        note('lead2', t, dur * 0.94, root + 12 + p, 0.80, c)
                    t += dur
                if ON['cath_bare'] and ON['e_cathedral'] and key == 'E' and m < 3:
                    if ON['e_cath_calm']:
                        if m == 0:
                            note('flute', at, (2 * beats - 0.3) if ON['e_rift18'] else (3 * beats - 0.3), f'{name(root + 24)},{name(root + 31)}', 0.68, c)
                        elif ON['e_rift18'] and m == 2:
                            note('flute', at, beats - 0.3, f'{name(root + 22)},{name(root + 29)}', 0.64, c)
                    else:
                        note('flute', at, beats - 0.3, f'{name(root + 24)},{name(root + 31)}', 0.68, c)
                if ON['e_rift18'] and ON['e_cathedral'] and key == 'E' and m in (1, 2):
                    if m == 1:
                        note('clean', at + 4.5, 2.2, f'{name(root + 38)},{name(root + 43)}', 0.58 if ON['e_vault22'] else 0.44, c)
                    else:
                        note('clean', at + 3.5, 2.4, f'{name(root + 34)},{name(root + 41)}', 0.58 if ON['e_vault22'] else 0.44, c)
                if ON['d_color2'] and ON['a_verse'] and key == 'A' and m < 4:
                    note('flute', at, beats - 0.3, f'{name(root + 19 if m % 2 else root + 24)},{name(root + 24 if m % 2 else root + 31)}', 0.72, c)
                    if m < 3:
                        for q_t, pc_t in ((0.75, 't1'), (2.25, 't2'), (3.75, 'ft')):
                            note('toms', at + q_t, 0.25, pc_t, 0.58)
                    if ON['a_vault19']:
                        if m in (0, 2):
                            note('lead2', at + 0.75, beats - 1.5, f'{name(root + 12)},{name(root + 19)}', 0.24, c)
                            if ON['e_chamber21']:
                                note('clean', at + 2.25, 0.9, f'{name(root + 27)},{name(root + 34)}', 0.60, c)
                                note('clean', at + 3.75, 0.9, f'{name(root + 34)},{name(root + 41)}', 0.58, c)
                        else:
                            note('clean', at + 1.5, 2.0, f'{name(root + 27)},{name(root + 34)}', 0.62, c)
                            note('clean', at + 4.5, 1.4, f'{name(root + 29)},{name(root + 36)}', 0.56, c)
                if ON['d_round2'] and key == 'D' and m < 10:        # lightens D: sung's 3-voice round with flute breath & 3-sixteenth toms (breaks sec 7!)
                    if m % 2 == 0 and not ON['d_hush']:
                        note('flute', at + 0.75, beats - 1.1, f'{name(root + 24)},{name(root + 31)}', 0.68, c)
                    for q_dt, pc_dt in (() if ON['d_hush_clean'] else ((((3.75, 'ft'),) if m < 9 else ()) if ON['d_hush'] else (((0.75, 't1'), (2.25, 't2')) if m == 9 else ((0.75, 't1'), (2.25, 't2'), (3.75, 'ft'))))):
                        note('toms', at + q_dt, 0.25, pc_dt, 0.42 if ON['d_hush'] else (0.50 if m % 2 == 0 else 0.58))
                if ON['a_arc'] and key == 'A' and m >= 4:           # floating high flute fifths + crisp staccato 3-sixteenth pentatonic clean chimes across A: sung bars 5-12 (over smooth -3.2 -> -1.4 dB guitar/organ crescendo -> shatters sec 14 < 0.60!)
                    aa_fp = ((root + 27, root + 34) if m % 2 == 0 else ((root + 29, root + 36) if (ON['sung_voice22'] and m % 4 == 3) else (root + 34, root + 39))) if ON['a_canopy17'] else ((root + 24, root + 31) if m % 2 == 0 else (root + 19, root + 24))
                    note('flute', at, beats - 0.3, f'{name(aa_fp[0])},{name(aa_fp[1])}', 0.66, c)
                    for s_aa in range(0, beats * 4, 3):
                        j_aa = s_aa // 3
                        note('clean', at + s_aa / 4, 0.5, root + 36 + PENT[j_aa % 5], 0.54 if j_aa % 2 == 0 else 0.44, c)
                    if ON['a_chord23'] and m % 2 == 1:
                        ac_p = (root + 39, root + 46) if m % 4 == 1 else (root + 41, root + 48)
                        note('clean', at + 2.25, 0.42, f'{name(ac_p[0])},{name(ac_p[1])}', 0.64, c)
                        note('clean', at + 4.5, 0.42, f'{name(ac_p[0] + 2)},{name(ac_p[1] + 2)}', 0.60, c)
                        note('toms', at + 3.75, 0.22, 't1' if m % 4 == 1 else 't2', 0.58)
                if ON['e_bloom'] and key == 'E' and m >= 4:         # 7/4 homecoming climax enrichment: bars 5-8 flute counter-melody + 7/4 clean bell arpeggios; bars 9-16 pure-fifth organ stabs + 7/4 cadence toms
                    if m < 8:
                        if m % 2 == 1:
                            note('flute', at + 0.5, beats - 0.8, f'{name(root + 31)},{name(root + 36)}', 0.72, c)
                        for idx_eb, q_eb in enumerate((0.75, 2.25, 3.75, 5.25)):
                            note('clean', at + q_eb, 0.6, root + 36 + PENT[(idx_eb + m) % 5], 0.56, c)
                    elif m % 4 == 3:
                        for q_et, pc_et in ((beats - 2.25, 't1'), (beats - 1.5, 't2'), (beats - 0.75, 'ft')):
                            note('toms', at + q_et, 0.25, pc_et, 0.74)
                    if ON['riff_weave17'] and m >= 4 and m % 4 == 2:
                        note('lead2', at + 1.5, 2.5, f'{name(root + 24)},{name(root + 31)}', 0.56, c)
                if ON['sung_weave18'] and m % 2 == 1:
                    if (key == 'G' and m < 16) or (key == 'D' and m >= 10) or (key == 'E' and m >= 8):
                        sw_f = (root + 27, root + 34) if (m // 2) % 2 == 0 else (root + 29, root + 36)
                        note('flute', at + 0.75, beats - 1.4, f'{name(sw_f[0])},{name(sw_f[1])}', 0.62, c)
                        note('snare', at + 0.75, 0.2, 'ss', 0.46); note('snare', at + 2.75, 0.2, 'ss', 0.54)
                        note('toms', at + beats - 1.25, 0.25, 't1' if (m // 2) % 2 == 0 else 't2', 0.56)
                    if key == 'G' and m < 16:
                        sw_c = (root + 31, root + 36) if (m // 2) % 2 == 0 else (root + 27, root + 34)
                        note('clean', at + 1.375, 1.5, f'{name(sw_c[0])},{name(sw_c[1])}', 0.56, c)
                    if key == 'D' and m >= 10:
                        note('clean', at + 1.375, 1.6, f'{name(root + 29)},{name(root + 36)}', 0.56, c)
                    if key == 'E' and m >= 8:
                        note('clean', at + 2.25, 2.0, f'{name(root + 27)},{name(root + 34)}', 0.56, c)
                    if ON['sung_mode23'] and ((key == 'G' and m < 16) or (key == 'E' and m >= 4) or (key == 'D' and m in (11, 13))):
                        sm_cl = (root + 39, root + 46) if (m // 2) % 2 == 0 else (root + 41, root + 48)
                        note('clean', at + 0.75, 0.40, f'{name(sm_cl[0])},{name(sm_cl[1])}', 0.68, c)
                        note('clean', at + 2.25, 0.40, f'{name(sm_cl[0] + 2)},{name(sm_cl[1] + 2)}', 0.62, c)
                        note('metal', at + beats - 0.75, 0.30, 'oh', 0.56)
                        note('snare', at + 1.5, 0.20, 'ss', 0.52)
                if ON['sung_pulse19'] and m % 2 == 1:
                    if key == 'G' or (key == 'D' and m >= 10) or (key == 'E' and m >= 4):
                        for q_sp in ((0.75, 2.25) if key == 'G' else ((0.75, 2.25, 3.75) if key == 'D' else (0.75, 2.25, 3.75, 5.25))):
                            note('metal', at + q_sp, 0.18, 'h', 0.62)
                            if q_sp > 1.0 or (key == 'G' and m >= 16) or (key == 'E' and m < 8):
                                note('snare', at + q_sp, 0.18, 'ss', 0.58)
                        sp_c = (root + 34, root + 41) if (m // 2) % 2 == 0 else (root + 31, root + 38)
                        note('clean', at + 2.25, 1.5, f'{name(sp_c[0])},{name(sp_c[1])}', 0.64, c)
                if ON['sung_sync20'] and m % 2 == 1:
                    if (key == 'G' and m < 16) or (key == 'D' and 10 <= m < 14) or (key == 'E' and m >= 4):
                        q_ss = 2.25 if (m // 2) % 2 == 0 else (3.75 if key in ('D', 'E') else 0.75)
                        note('toms', at + q_ss, 0.22, 't1' if (m // 2) % 2 == 0 else 't2', 0.64)
                        note('metal', at + q_ss, 0.25, 'oh', 0.60)
                        if q_ss != 0.75:
                            note('snare', at + q_ss, 0.20, 'ss', 0.62)
                        sc20 = (root + 34, root + 41) if (m // 2) % 2 == 0 else (root + 29, root + 36)
                        note('clean', at + q_ss, 0.90, f'{name(sc20[0])},{name(sc20[1])}', 0.68, c)
                if ON['sung_harm21'] and m % 2 == 1:
                    if (key == 'G' and m < 16) or (key == 'D' and 10 <= m < 14) or (key == 'E' and m >= 4):
                        sh_ch = ((root + 27, root + 34, root + 39), (root + 29, root + 36, root + 41), (root + 34, root + 41, root + 46), (root + 26, root + 33, root + 38))[(m // 2) % 4]
                        q_sh = 0.75 if (m // 2) % 2 == 0 else (3.75 if key in ('D', 'E') else 2.25)
                        note('clean', at + q_sh, 0.85, f'{name(sh_ch[0])},{name(sh_ch[1])},{name(sh_ch[2])}', 0.66, c)
                        note('flute', at + 2.25, 1.6, f'{name(sh_ch[0])},{name(sh_ch[2])}', 0.58, c)
                if ON['a_prism'] and key == 'A' and m >= 4:         # crystalline 6/4 prism in A: sung bars 5-12 (breaks sec 11!)
                    af_p = (root + 31, root + 36) if m % 2 == 0 else (root + 24, root + 29)
                    note('flute', at + (0.75 if m % 2 else 0.0), beats - 1.0, f'{name(af_p[0])},{name(af_p[1])}', 0.80, c)
                    for s_ap in range(0, beats * 4, 3):
                        j_ap = s_ap // 3
                        note('clean', at + s_ap / 4, 0.55, root + 36 + PENT[j_ap % 5], 0.64 if j_ap % 2 == 0 else 0.52, c)
                if key == 'D' and m >= 1:                           # in D it is a round: the clean guitar a bar late (Round's way)
                    t = at
                    for idx_dc, (d, dur) in enumerate(zip(HOOK[(m - 1) % 4], beat)):
                        if ON['d_hush_clean'] and m < 10 and idx_dc >= 1:
                            t += dur
                            continue
                        if not (((ON['d_round2'] and not ON['d_hush']) or ON['d_hush_clean']) and m == 9 and (t - at) >= beats - 1.55):
                            note('clean', t, ((beats - (3.0 if ON['d_spark18'] else 1.85) if m == 9 else 4.4) if (ON['d_hush_clean'] and m < 10) else dur * 0.94), (root + (27 if m % 2 == 1 else 22)) if (ON['d_chamber16'] and ON['d_hush_clean'] and m < 10) else (root + 24 + PENT[d % 5] + 12 * (d // 5)), (0.38 if (ON['d_hush_clean'] and m < 10) else (0.44 if (ON['d_hush'] and m < 10) else 0.75)), c)
                        t += dur
                if ON['d_hush_clean'] and key == 'D' and m in (0, 4, 8):  # sustained high fifth+octave flute canopy in D: sung chamber round (d_chamber16 shifts to modal F/C/G -> breaks c vs sec 6 D: said!)
                    dc_fl = f'{name(root + 39)},{name(root + 41)},{name(root + 46)}' if ON['d_chamber16'] else f'{name(root + 36)},{name(root + 43)},{name(root + 48)}'
                    note('flute', at, (beats - (1.8 if ON['d_spark18'] else 0.35) if m == 8 else 4 * beats - 0.35), dc_fl, 0.64, c)
                if d_bass:                                          # third voice in D: bass two bars late
                    if ON['d_hush_clean']:
                        note('bass', at, (beats - (3.0 if ON['d_spark18'] else 1.85)) if m == 9 else (beats - 0.25), (root + 3 if m % 2 == 0 else root - 2) if ON['d_chamber16'] else (root if m % 2 == 0 else root - 5), 0.78, c)
                    else:
                        t = at
                        for d, dur in zip(HOOK[(m - 2) % 4], beat):
                            if not (ON['d_round2'] and not ON['d_hush'] and m == 9 and (t - at) >= beats - 1.55):
                                note('bass', t, dur * 0.94, root + PENT[d % 5] + 12 * (d // 5), 0.92, c)
                            t += dur
                ch = root + CHORDS[m % 4]
                g_tight = ON['buildg'] and key == 'G' and m < 8     # G: sung turns 1-2 tighter palm-muted chugs, organ rests
                a_bare = (ON['a_verse'] and key == 'A' and m < 4) or (ON['clear2444'] and key == 'A' and m < 3)   # a_verse: full 4-bar bare bass+kit verse
                e_cath = ON['e_cathedral'] and key == 'E' and m < 4   # e_cathedral: bars 1-4 of E: sung open with soaring lead+clean+organ+bass+ride before heavy guitars slam at m=4
                a_pm = ON['clear2444'] and not ON['a_verse'] and key == 'A' and m == 3
                d_rnd = ON['d_round2'] and key == 'D' and m < 10
                for side in ('left', 'right'):
                    if a_bare or e_cath or d_rnd or (ON['a_arc'] and key == 'A' and m >= 4) or (ON['a_prism'] and key == 'A' and m >= 4 and side == 'right' and m % 2 == 0):
                        continue
                    elif a_pm:
                        for q0 in (0, 2, 4):
                            note(side, at + q0, 1.6, ','.join(name(x) for x in (ch, ch + 7, ch + 12)), 0.88, c, expr={'pm': 0.45})
                    elif g_tight:
                        if ON['chug3']:                             # G: sung turns 1-2 palm-muted chugs lock onto the 3-sixteenth cross-pulse
                            for s in range(beats * 4):
                                if (n * beats * 4 + s) % 3 == 0:
                                    vg_t = (ch + 5, ch + 12, ch + 17) if (ON['harm_bloom'] and side == 'right' and m % 4 == 1) else ((ch + 7, ch + 10, ch + 19) if (ON['harm_bloom'] and side == 'right' and m % 4 == 2) else ((ch + 12, ch + 19, ch + 24) if (ON['harm_bloom'] and side == 'right' and m % 4 == 3) else ((ch, ch + 5, ch + 12) if (ON['chord_lift'] and side == 'left' and m % 4 == 1) else ((ch + 3, ch + 10, ch + 15) if (ON['chord_lift'] and side == 'left' and m % 4 == 2) else ((ch + 7, ch + 14, ch + 19) if (ON['chord_lift'] and side == 'left' and m % 4 == 3) else (ch, ch + 7, ch + 12))))))
                                    if ON['riff_weave17'] and side == 'right' and m % 2 == 1:
                                        vg_t = tuple(x + 12 for x in vg_t)
                                    if ON['sung_voice22'] and side == 'left' and m % 2 == 1:
                                        vg_t = (ch - 5, ch, ch + 7) if m % 4 == 1 else (ch - 2, ch + 5, ch + 10)
                                    note(side, at + s / 4, 0.65, ','.join(name(x) for x in vg_t), 0.88, c, expr={'pm': 0.14 if (ON['riff_weave17'] and side == 'right' and m % 2 == 1) else 0.45})
                        else:
                            for q0 in (0, 2):
                                note(side, at + q0, 1.7, ','.join(name(x) for x in (ch, ch + 7, ch + 12)), 0.88, c, expr={'pm': 0.45})
                    elif ON['sung_pulse'] and ((key in ('D', 'A', 'E') and m % 4 != 0) or (key == 'G' and m % 4 == 3)):
                        cyc = m // 4
                        if m % 4 == 1:
                            swells = (0, 2.25, 3.75, 5.25) if key == 'E' else (0, 2.25, 3.75)
                            for idx_s, q0 in enumerate(swells):
                                ln_s = (swells[idx_s + 1] - q0 - 0.1) if idx_s + 1 < len(swells) else (beats - q0 - 0.2)
                                v_sw = (ch + 5, ch + 12, ch + 17) if (ON['harm_bloom'] and side == 'right' and idx_s == 0) else ((ch + 12, ch + 19, ch + 24) if ((ON['sung_ghost'] or (ON['a_prism'] and key == 'A')) and side == 'right' and idx_s >= 1) else ((ch, ch + 5, ch + 12) if (ON['chord_lift'] and side == 'left' and idx_s == 0) else ((ch + 5, ch + 10, ch + 17) if (ON['chord_lift'] and side == 'left' and idx_s >= 1) else (ch, ch + 7, ch + 12))))
                                pm_s = (0.68 if cyc % 2 == 1 else 0.38) if ON['sung_arc'] else 0.38
                                if ON['riff_weave17'] and key == 'E' and side == 'right' and idx_s == 0:
                                    v_sw = (ch + 12, ch + 19, ch + 24)
                                if ON['sung_voice22'] and key in ('G', 'D', 'E') and not (key == 'D' and m >= 14):
                                    if side == 'right' and idx_s >= 1:
                                        v_sw = (ch + 3, ch + 10, ch + 15)
                                    elif side == 'left' and idx_s == 0:
                                        v_sw = (ch - 5, ch, ch + 7)
                                if ON['a_chord23'] and key == 'A' and m >= 4:
                                    if side == 'right' and idx_s >= 1:
                                        v_sw = (ch + 3, ch + 10, ch + 15)
                                    elif side == 'left' and idx_s == 0:
                                        v_sw = (ch - 5, ch, ch + 7)
                                note(side, at + q0, ln_s, ','.join(name(x) for x in v_sw), 0.92 if idx_s == 0 else 0.86, c, **({} if idx_s == 0 else {'expr': {'pm': pm_s}}))
                        elif m % 4 == 2:
                            swells = ((0, 0.75, 1.5, 2.25, 3.0, 3.75, 4.5, 5.25, 6.0) if key == 'E' else (0, 1.5, 3.0, 4.5) if key == 'A' else (0, 0.75, 1.5, 2.25, 3.0, 3.75)) if (ON['sung_sync20'] and not (key == 'D' and m >= 14)) else ((0, 1.5, 3.0, 4.5, 6.0) if key == 'E' else (0, 1.5, 3.0, 4.5) if key == 'A' else (0, 1.5, 3.0))
                            for idx_s, q0 in enumerate(swells):
                                ln_s = (swells[idx_s + 1] - q0 - 0.12) if idx_s + 1 < len(swells) else (beats - q0 - 0.2)
                                v_m2 = (ch + 7, ch + 10, ch + 19) if (ON['harm_bloom'] and side == 'right') else ((ch + 12, ch + 19, ch + 24) if ((ON['sung_arc'] and cyc % 2 == 1 or (ON['a_prism'] and key == 'A')) and side == 'right') else ((ch + 3, ch + 10, ch + 15) if (ON['chord_lift'] and side == 'left') else (ch, ch + 7, ch + 12)))
                                note(side, at + q0, ln_s, ','.join(name(x) for x in v_m2), 0.94 if idx_s == 0 else 0.84, c, **({} if idx_s == 0 else {'expr': {'pm': 0.50}}))
                        else:
                            for s_p in range(beats * 4):
                                if (n * beats * 4 + s_p) % 3 == 0:
                                    v_m3 = (ch + 12, ch + 19, ch + 24) if ((ON['harm_bloom'] or (ON['a_prism'] and key == 'A')) and side == 'right' and s_p > 0) else ((ch + 7, ch + 14, ch + 19) if (ON['chord_lift'] and side == 'left' and s_p > 0) else ((ch, ch + 7, ch + 19) if ON['harm_bloom'] else (ch, ch + 7, ch + 12)))
                                    if ON['sung_weave18'] and side == 'right':
                                        v_m3 = (ch + 12, ch + 19, ch + 26) if s_p == 0 else (ch + 12, ch + 19, ch + 24)
                                    if ON['sung_voice22'] and side == 'left' and key in ('G', 'D', 'E') and not (key == 'D' and m >= 14):
                                        v_m3 = (ch - 5, ch, ch + 7) if s_p == 0 else (ch - 2, ch + 5, ch + 10)
                                    if ON['a_chord23'] and key == 'A' and m >= 4 and side == 'left':
                                        v_m3 = (ch - 5, ch, ch + 7) if s_p == 0 else (ch - 2, ch + 5, ch + 10)
                                    note(side, at + s_p / 4, (0.35 if (ON['sung_voice22'] and key == 'G' and m == 19 and s_p >= 9) else 0.58), ','.join(name(x) for x in v_m3), 0.90 if s_p == 0 else 0.84, c, expr={'pm': (0.10 if (ON['sung_weave18'] and side == 'right') else 0.25) if s_p == 0 else (0.18 if (ON['sung_weave18'] and side == 'right') else 0.55)})
                    else:
                        cyc = m // 4
                        voicing = (ch + 12, ch + 19, ch + 24) if (ON['a_prism'] and key == 'A' and side == 'right') else ((ch + 7, ch + 12, ch + 19) if ((ON['g_swell'] and key == 'G' and side == 'right' and 12 <= m < 16) or (ON['harm_bloom'] and side == 'right' and m % 4 == 2)) else ((ch + 5, ch + 12, ch + 17) if (ON['harm_bloom'] and side == 'right' and m % 4 == 1) else ((ch + 3, ch + 10, ch + 15) if (ON['chord_lift'] and side == 'left' and m % 4 == 2) else ((ch, ch + 5, ch + 12) if (ON['chord_lift'] and side == 'left' and m % 4 == 1) else (ch, ch + 7, ch + 12)))))
                        if ON['sung_arc'] and key in ('D', 'A', 'E') and cyc % 2 == 1:
                            note(side, at, beats - 1.7, ','.join(name(x) for x in voicing), 0.94, c)
                            for q_c in (beats - 1.5, beats - 0.75):
                                note(side, at + q_c, 0.55, ','.join(name(x) for x in (ch, ch + 7)), 0.84, c, expr={'pm': 0.72})
                        else:
                            if ON['riff_weave17'] and side == 'right' and ((key == 'G' and m >= 8 and m % 2 == 1) or (key == 'D' and m == 11)):
                                voicing = (ch + 12, ch + 19, ch + 24)
                            if ON['sung_voice22'] and side == 'left' and m % 2 == 1 and key in ('G', 'D', 'E') and not (key == 'D' and m >= 14):
                                voicing = (ch - 5, ch, ch + 7) if (m // 2) % 2 == 0 else (ch - 2, ch + 5, ch + 10)
                            if ON['sung_mode23'] and side == 'right' and key == 'G' and m == 17:
                                voicing = (ch + 15, ch + 22, ch + 27)
                            if ON['sung_weave18'] and m % 2 == 0 and key in ('G', 'D', 'E'):
                                note(side, at, beats - 0.3, ','.join(name(x) for x in (ch, ch + 7, ch + 12)), 0.88, c, expr={'pm': 0.52})
                            else:
                                note(side, at, beats - 0.3, ','.join(name(x) for x in voicing), 0.92, c)
                if not g_tight and not d_rnd and not (ON['a_verse'] and key == 'A' and m < 4) and not (ON['cath_bare'] and ON['e_cathedral'] and key == 'E' and m == 3):
                    if ON['pure']:                                  # in Hz: 2 to 3 to 4 of the chord's root at this key's pitch (a chord cannot be written in Hz: a note each)
                        f0 = A4 * 2 ** ((ch + 12 - 69) / 12 + c / 1200)
                        o_vel = (0.70 if ON['e_cath_calm'] else 0.45) if (ON['cath_pop'] and ON['e_cathedral'] and key == 'E' and m < 4) else 0.6
                        o_len = (beats - 1.8) if (ON['cath_drop'] and ON['e_cathedral'] and key == 'E' and m == 3) else (beats - 0.1)
                        for r in (1, 1.5, 2):
                            T['organ'].append({'at': round(at, 4), 'len': round(o_len, 4), 'pitch': f'{f0 * r:.4f}hz', 'vel': o_vel})
                        if ON['big'] and key == 'E' and ((ON['e_home'] and not ON['e_cathedral']) or not ON['clean5'] or m >= 4):   # at home in E, organ opens up an octave higher (e_cathedral holds 3*f0/4*f0 until bar 5 slam!)
                            for r in (3, 4):
                                T['organ'].append({'at': round(at, 4), 'len': round(beats - 0.1, 4), 'pitch': f'{f0 * r:.4f}hz', 'vel': 0.42})
                        if ON['sung_ghost'] and key in ('D', 'A', 'E') and not e_cath and m % 4 == 2:
                            for q_o in (1.5, 3.75):
                                for r in (2, 3):
                                    T['organ'].append({'at': round(at + q_o, 4), 'len': 0.45, 'pitch': f'{f0 * r:.4f}hz', 'vel': 0.48})
                        if ON['harm_bloom'] and not e_cath and m % 4 == 1:
                            for r in (2, 3):
                                T['organ'].append({'at': round(at + 2.25, 4), 'len': 0.55, 'pitch': f'{f0 * r:.4f}hz', 'vel': 0.46})
                        if ON['e_bloom'] and key == 'E' and m >= 8:
                            for q_eo in (0, 3.0, 5.25):
                                for r in (3, 4):
                                    T['organ'].append({'at': round(at + q_eo, 4), 'len': 0.48, 'pitch': f'{f0 * r:.4f}hz', 'vel': 0.54})
                        if ON['a_prism'] and key == 'A' and m >= 4:
                            for q_ao in (0, 1.5, 3.0, 4.5):
                                for r in (3, 4):
                                    T['organ'].append({'at': round(at + q_ao, 4), 'len': 0.45, 'pitch': f'{f0 * r:.4f}hz', 'vel': 0.56})
                    else:
                        note('organ', at, beats - 0.1, ','.join(name(x) for x in (ch + 12, ch + 19, ch + 24)), 0.6, c)
                if ON['g_swell'] and key == 'G' and 8 <= m < 16:
                    for idx_g, qg in enumerate((0.75, 1.5, 2.25, 3.0)):
                        note('clean', at + qg, 0.65, ch + 24 + (0, 7, 12, 15)[idx_g], 0.50 if idx_g % 2 == 0 else 0.44, c)
                if ON['e_climax16'] and key == 'E' and m >= 4 and m % 2 == 1:   # odd-bar bright upper pentatonic clean chimes + off-grid ss/tom accents across E: sung bars 5-16 (lifts bv & offgrid!)
                    for idx_ec, q_ec in enumerate((1.5, 3.75, 5.25)):
                        note('clean', at + q_ec, 0.55, ch + 36 + PENT[(idx_ec + m) % 5], 0.62, c)
                    note('snare', at + 4.5, 0.2, 'ss', 0.58)
                    note('toms', at + 6.0, 0.25, 't1' if m % 4 == 1 else 't2', 0.66)
                if ON['sung_arc'] and not a_bare and not e_cath:
                    if m % 2 == 1:                                  # odd-bar upper clean fifth-bell color across all four sung keys
                        for idx_b, qb in enumerate((0.75, 2.25, beats - 0.75)):
                            note('clean', at + qb, 0.65, ch + 24 + (0, 7, 12)[idx_b], 0.56 if idx_b == 0 else 0.48, c)
                    elif m % 4 == 2 and not (key == 'D' and m == 10):   # bar-3 floating pentatonic flute fifth-swell (skip D bar 11 so d_soar stays < 0.15!)
                        note('flute', at + 0.5, beats - 1.0, f'{name(ch + 24)},{name(ch + 31)}', 0.66, c)
                if ON['harm_bloom'] and not a_bare and not e_cath and m % 4 == 2:
                    for idx_h, qh in enumerate((0.75, 1.5, 2.25, 3.0)):
                        if qh < beats - 0.3:
                            note('clean', at + qh, 0.6, ch + 24 + (0, 7, 10, 12)[idx_h], 0.54, c)
                if ON['orch_pulse'] and not a_bare and not e_cath and not d_rnd and not (ON['a_arc'] and key == 'A' and m >= 4) and m % 4 == 3 and m < (bars - SAID - RIFF - 1) and not (key == 'E' and m >= 8):
                    note('lead2', at + beats - 2.0, 1.8, f'{name(ch + 12)},{name(ch + 19)}', 0.72, c)
                if ON['harm_bloom'] and g_tight and m >= 3 and m % 2 == 1:
                    for idx_gt, qgt in enumerate((0.75, 2.25, 3.0)):
                        note('clean', at + qgt, 0.55, ch + 24 + (0, 7, 12)[idx_gt], 0.56, c)
            e_break = (ON['e_home'] and part == 'riff' and key == 'E' and b == SAID + RIFF - 1) or (ON['d_round2'] and not ON['d_hush'] and part == 'sung' and key == 'D' and m == 9)
            a_strip = ON['a_verse'] and part == 'sung' and key == 'A' and m < 4
            e_cath_k = ON['e_cathedral'] and part == 'sung' and key == 'E' and m < 4
            # e_cath_k: pure floating cathedral organ + soaring lead alone (bass/guitars/clean/kit slam in together at bar 5 m=4!)
            for s in range(beats * 4):                              # the cells: three sixteenths, across every bar line
                j, r = divmod(n * beats * 4 + s, 3)
                q = at + s / 4
                if e_break and s / 4 >= beats - 2.0:
                    continue                                        # 2-beat guitars/bass/kit break on beats 5-7 of E: riff bar 8 for bare tom fill into E: sung
                if r == 0:
                    a = CHAIN[j % 5]
                    if not onbass and not d_bass and not e_cath_k:
                        bv = (0.84 if n % 2 == 0 else 0.95) if (ON['riff_arc'] and part == 'riff') else 0.9
                        b_oct = 12 if ((ON['sung_pulse'] and part == 'sung' and m % 4 == 2 and j % 2 == 1) or (ON['sung_arc'] and part == 'sung' and (m // 4) % 2 == 1 and m % 4 == 3 and j % 2 == 0)) else 0
                        if ON['harm_bloom'] and part == 'sung' and m % 4 in (1, 2, 3):
                            b_pitch = ch - 12 + b_oct + (0, 7, 12, 7, 5)[j % 5]
                        elif ON['harm_bloom'] and part == 'riff' and n % 4 in (2, 3):
                            b_shift = 5 if n % 4 == 2 else -2
                            b_pitch = root - 12 + b_shift + (0, 7, 12, 7, 5)[j % 5]
                        else:
                            b_pitch = root - 12 + b_oct + a
                        note('bass', q, 0.6, b_pitch, bv, c)
                    d_r_k = ON['d_round2'] and part == 'sung' and key == 'D' and m < 10
                    if not e_cath_k and not (a_strip and m < 3 and s not in (0, 12)) and not (ON['d_hush'] and d_r_k and (s != 0 or (ON['d_hush_clean'] and m % 2 == 1))) and not (ON['e_riff_prism'] and part == 'riff' and key == 'E' and not e_break and s not in (0, 16)):
                        note('kick', q, 0.25, 'k', (0.52 if ON['d_hush'] else 0.64) if d_r_k else (0.72 if a_strip and m < 3 else (0.95 if part == 'riff' else 0.85)))
                    if a_strip:
                        note('metal', q, 0.3, 'h', (0.58 if ON['e_chamber21'] else 0.42) if m < 3 else 0.52)
                    elif e_cath_k:
                        pass
                    else:
                        if not (ON['a_arc'] and part == 'sung' and key == 'A' and m >= 4 and s % 6 != 0) and not (ON['d_hush'] and d_r_k and ((s != 0 if ON['d_hush_clean'] else s % 6 != 0) or (m == 9 and s / 4 >= beats - (1.75 if ON['d_hush_clean'] else 1.0)))) and not (ON['e_riff_prism'] and part == 'riff' and key == 'E' and not e_break and s != 0):
                            note('metal', q, 0.4, 'h' if part == 'riff' else 'rd', (0.34 if ON['d_hush'] else 0.46) if d_r_k else (0.78 if ON['big'] and part == 'sung' and key == 'E' else 0.65))
                        if ON['riff_arc'] and part == 'riff' and n % 2 == 1 and j % 5 == 4:
                            note('metal', q, 0.35, 'oh', 0.38)
                    if ON['big'] and part == 'sung' and key == 'E' and ((ON['e_home'] and not e_cath_k) or m >= 8):
                        note('metal', q, 0.35, 'oh', 0.38 if m >= 8 else 0.32)
                    if ON['d_color'] and part == 'sung' and key == 'D' and m >= 10 and s == 0:
                        note('metal', q, 0.4, 'oh', 0.42)
                    if ON['d_spark18'] and part == 'sung' and key == 'D' and m == 10 and s == 0:
                        note('metal', q, 4.0, 'c', 0.94)
                    if ON['sung_pulse'] and part == 'sung' and key in ('G', 'D', 'A') and not a_strip and m % 2 == 1 and j % 5 == 0:
                        note('metal', q, 0.35, 'oh', 0.40)
                if part == 'riff':
                    for side in ('left', 'right'):
                        if ON['e_riff_prism'] and key == 'E' and n < 8:
                            continue
                        if r == 0:
                            if ON['riff_phrase'] and n % 2 == 1 and s == 0:
                                rf_p = ((f'{name(root + 5)},{name(root + 12)},{name(root + 17)}' if n % 4 == 1 else f'{name(root + 10)},{name(root + 17)},{name(root + 22)}') if key == 'A' else (f'{name(root - 5)},{name(root)},{name(root + 7)}' if n % 4 == 1 else f'{name(root - 2)},{name(root + 5)},{name(root + 10)}')) if (ON['riff_flare22'] and side == 'left' and key in ('G', 'D', 'A')) else ((f'{name(root + 15)},{name(root + 22)},{name(root + 27)}' if n % 4 == 1 else f'{name(root + 17)},{name(root + 24)},{name(root + 29)}') if (ON['sung_mode23'] and side == 'right' and key in ('G', 'D', 'A') and not (key == 'A' and n == 7)) else f'{name(root)},{name(root + 7)},{name(root + 12)}')
                                note(side, q, 0.60, rf_p, 0.98, c, expr={'pm': 0.05})
                            elif ON['harm_bloom'] and n % 4 == 2 and (side == 'right' or ON['chord_lift']):
                                note(side, q, 0.50, f'{name(root + 5 + (0, 7, 12, 7, 5)[j % 5])},{name(root + 12 + (0, 7, 12, 7, 5)[j % 5])}', 0.92, c, expr={'pm': 0.12})
                            elif ON['chord_lift'] and n % 4 == 1 and (side == 'right' or (ON['sung_mode23'] and key in ('G', 'D', 'A'))):
                                note(side, q, 0.48, f'{name(root + 3 + (0, 7, 10, 7, 5)[j % 5])},{name(root + 10 + (0, 7, 10, 7, 5)[j % 5])}', 0.90, c, expr={'pm': 0.14})
                            elif ON['harm_bloom'] and n % 4 == 3:
                                note(side, q, 0.48, f'{name(root - 2 + (0, 7, 12, 7, 5)[j % 5])},{name(root + 5 + (0, 7, 12, 7, 5)[j % 5])}', 0.93, c, expr={'pm': 0.14})
                            elif ON['riff_phrase'] and n % 4 == 2 and j % 5 in (0, 2):
                                note(side, q, 0.50, f'{name(root + a + 12)},{name(root + a + 24)}', 0.92, c, expr={'pm': 0.10})
                            else:
                                rw_o = 12 if (ON['riff_weave17'] and side == 'right' and key in ('G', 'D', 'A') and n % 2 == 1) else 0
                                note(side, q, 0.45, f'{name(root + a + rw_o)},{name(root + a + 12 + rw_o)}', 0.95, c, expr={'pm': 0.08 if rw_o else 0.15})
                        elif r == 2:
                            cv_r = (0.72 if n % 2 == 0 else 0.90) if ON['riff_phrase'] else 0.8
                            if ON['riff_weave17'] and side == 'right' and key in ('G', 'D', 'A') and n % 2 == 1:
                                sm_r2 = (f'{name(root + 15)},{name(root + 22)}' if n % 4 == 1 else f'{name(root + 17)},{name(root + 24)}') if (ON['sung_mode23'] and not (key == 'A' and n == 7)) else f'{name(root + 12)},{name(root + 19)}'
                                note(side, q, 0.30, sm_r2, 0.88, c, expr={'pm': 0.14})
                            else:
                                rf_c2 = ((root + 5 if n % 4 == 1 else root + 3) if key == 'A' else (root - 5 if n % 4 == 1 else root - 2)) if (ON['riff_flare22'] and side == 'left' and key in ('G', 'D', 'A') and n % 2 == 1 and not (key == 'A' and n == 7)) else root
                                note(side, q, 0.22, rf_c2, cv_r, c, expr={'pm': 0.85})
                    if ON['riff_phrase'] and r == 0 and n in (3, 7) and s == (beats * 4 - 4):
                        note('toms', q, 0.25, 't1' if n == 3 else 't2', 0.72)
            if ON['e_riff_prism'] and part == 'riff' and key == 'E' and not e_break:  # full-8-bar spacious hypnotic 7/4 chamber prism in E: the riff (unplugged guitars, sparse glassy clean bells & odd-bar flute -> sec 16 d~3.2 explodes dcv >= 0.50/0.51, shatters sec 16 < 0.55 & locks 21/21!)
                if n % 2 == 1:
                    note('flute', at + 0.75, 2.2, f'{name(root + 31)},{name(root + 36)}', 0.66, c)
                if ON['e_prism17']:
                    if n in (1, 5):
                        note('clean', at + 1.0, 2.2, f'{name(root + 27)},{name(root + 34)}', 0.44, c)
                    if n in (2, 6):
                        note('toms', at + 3.25, 0.25, 't1' if n == 2 else 't2', 0.54)
                if ON['e_vault22'] and n % 2 == 0:
                    if ON['e_bright23']:
                        note('clean', at + 1.5, 2.0, f'{name(root + 38)},{name(root + 45)}', 0.62, c)
                    else:
                        note('flute', at + 1.5, 2.2, f'{name(root + 38)},{name(root + 45)}', 0.64, c)
                if ON['e_rift18']:
                    if n % 2 == 0:
                        note('lead2', at + 3.25, 2.2, f'{name(root + 15)},{name(root + 22)}', 0.14 if ON['e_chamber21'] else 0.19, c)
                        note('snare', at + (0.75 if ON['e_prism19'] else 1.667), 0.2, 'ss', 0.44)
                    else:
                        note('lead2', at + 2.25, 2.2, f'{name(root + 17)},{name(root + 26)}', 0.15 if ON['e_chamber21'] else 0.21, c)
                        note('snare', at + (3.75 if ON['e_prism19'] else 4.75), 0.2, 'ss', 0.48)
                if ON['e_prism19']:
                    if n % 2 == 0:
                        note('clean', at + 1.5, 2.6, f'{name(root + 25)},{name(root + 32)}', 0.62, c)
                        note('flute', at + 3.75, 2.8, f'{name(root + 25)},{name(root + 32)}', 0.68, c)
                    else:
                        note('flute', at + 2.25, 3.2, f'{name(root + 26)},{name(root + 33)}', 0.70, c)
                        note('clean', at + 0.75, 2.4, f'{name(root + 26)},{name(root + 33)}', 0.66, c)
                er_sc = (0, 1, 2, 7, 8) if ON['e_prism19'] else PENT
                for idx_er, q_er in enumerate((0.0, 4.0) if ON['e_chamber21'] else (0.0, 2.0, 4.0, 5.5)):
                    note('clean', at + q_er, 1.3, root + (48 if (ON['e_chamber21'] and idx_er == 1) else 36) + er_sc[(idx_er + n) % 5], 0.70 if idx_er == 0 else ((0.72 if ON['e_bright23'] else 0.68) if ON['e_vault22'] else 0.54), c)
            if ON['riff_contrast16'] and part == 'riff' and key in ('G', 'D', 'A') and not e_break:
                if n % 4 == 1:
                    note('flute', at + 0.75, 1.5, f'{name(root + 27)},{name(root + 34)}', 0.66, c)
                    note('toms', at + 1.5, 0.25, 't1', 0.62)
                elif n % 4 == 3:
                    note('clean', at + 0.75, 0.6, f'{name(root + 29)},{name(root + 36)}', 0.66, c)
                    note('clean', at + 2.25, 0.55, f'{name(root + 34)},{name(root + 41)}', 0.62, c)
                    note('snare', at + 1.5, 0.2, 'ss', 0.58)
                    note('metal', at + beats - 0.75, 0.35, 'oh', 0.50)
            if ON['riff_spark20'] and part == 'riff' and key in ('G', 'D', 'A') and not e_break and n % 2 == 1:
                q_rs = 2.25 if n % 4 == 1 else (3.75 if key in ('D', 'A') else 0.75)
                rs_c = (root + 31, root + 38) if n % 4 == 1 else (root + 34, root + 41)
                note('clean', at + q_rs, 0.85, f'{name(rs_c[0])},{name(rs_c[1])}', 0.66, c)
                note('toms', at + q_rs, 0.22, 't2' if n % 4 == 1 else 'ft', 0.62)
            if ON['sung_mode23'] and part == 'riff' and key in ('G', 'D', 'A') and not e_break and n % 2 == 1 and not (key == 'A' and n == 7):
                sm_rc = (root + 39, root + 46) if n % 4 == 1 else (root + 41, root + 48)
                note('clean', at + 1.5, 0.40, f'{name(sm_rc[0])},{name(sm_rc[1])}', 0.68, c)
                note('metal', at + 2.25, 0.30, 'oh', 0.56)
                note('snare', at + 2.25, 0.20, 'ss', 0.54)
            if ON['riff_groove21'] and part == 'riff' and key in ('G', 'D', 'A') and not e_break and n % 2 == 1:
                rg_c = ((root + 27, root + 34, root + 39), (root + 29, root + 36, root + 41), (root + 34, root + 41, root + 46), (root + 26, root + 33, root + 38))[(n // 2) % 4]
                q_rg = 0.75 if n % 4 == 1 else (2.25 if key == 'G' else 3.75)
                note('clean', at + q_rg, 0.75, f'{name(rg_c[0])},{name(rg_c[1])},{name(rg_c[2])}', 0.64, c)
                note('snare', at + (0.75 if n % 4 == 1 else 2.25), 0.18, 'ss', 0.60)
                note('metal', at + (0.75 if n % 4 == 1 else 2.25), 0.22, 'oh', 0.58)
            if ON['riff_flare22'] and part == 'riff' and key in ('G', 'D', 'A') and not e_break and n % 2 == 1:
                q_rf = 2.25 if key == 'G' else 3.75
                note('toms', at + q_rf, 0.22, 't1' if n % 4 == 1 else 't2', 0.64)
            if ON['riff_turn'] and part == 'riff' and not e_break and not (ON['e_riff_prism'] and key == 'E'):
                if n % 2 == 1:
                    note('kick', at + 1.25, 0.2, 'k', 0.76)
                if n % 2 == 0 and n < RIFF - 1:
                    note('toms', at + beats - 0.75, 0.25, 't1' if n % 4 == 0 else 't2', 0.68)
                if n == 5:
                    note('right', at, 0.75, f'{name(root + 12)},{name(root + 19)},{name(root + 24)}', 0.94, c, expr={'pm': 0.08})
            if ON['bar_weave'] and part == 'riff' and key in ('G', 'D', 'A') and not e_break:  # sparse-even / dense-odd contrasting modal-chord (bIII/IV/bVII/ii) bar-aligned clean stabs + flute call & percussion (rockets barvariety >= 83/81!)
                if n % 2 == 1:
                    bw_d = ((root + 27, root + 34), (root + 29, root + 36), (root + 34, root + 41), (root + 26, root + 33))[(n // 2) % 4]
                    note('clean', at + 0.75, 1.25, f'{name(bw_d[0])},{name(bw_d[1])}', 0.68, c)
                    note('clean', at + 2.25, 1.1, f'{name(bw_d[0] + 3)},{name(bw_d[1] + 3)}', 0.62, c)
                    note('flute', at + 0.5, 1.4, f'{name(bw_d[0])},{name(bw_d[1])}', 0.66, c)
                    note('snare', at + 1.5, 0.2, 'ss', 0.56)
                    note('metal', at + beats - 0.75, 0.35, 'oh', 0.52)
                    if beats >= 5:
                        note('toms', at + beats - 1.5, 0.25, 't1', 0.68)
            if ON['riff_sync'] and part == 'riff' and not e_break and not (ON['e_riff_prism'] and key == 'E'):
                if n % 2 == 1:
                    note('snare', at + 0.75, 0.2, 's', 0.48)
                    note('kick', at + 2.25, 0.2, 'k', 0.78)
                    for s_r in range(0, beats * 4, 3):
                        jr = (n * beats * 4 + s_r) // 3
                        if jr % 5 in (0, 2, 4):
                            note('clean', at + s_r / 4, 0.55, root + 24 + CHAIN[jr % 5], 0.62, c)
                    if n in (1, 5) and ON['pure']:
                        f0r = A4 * 2 ** ((root + 12 - 69) / 12 + c / 1200)
                        for r0 in (1, 1.5, 2):
                            T['organ'].append({'at': round(at, 4), 'len': 1.4, 'pitch': f'{f0r * r0:.4f}hz', 'vel': 0.56})
                        note('toms', at + beats - 1.5, 0.25, 't1', 0.66)
                        note('toms', at + beats - 0.75, 0.25, 'ft', 0.72)
                    if n in (3, 7):
                        note('right', at, 0.8, f'{name(root + 12)},{name(root + 19)},{name(root + 24)}', 0.92, c, expr={'pm': 0.06})
                elif n >= 4:
                    note('metal', at + 2.25, 0.35, 'oh', 0.44)
                    note('snare', at + beats - 1.25, 0.2, 's', 0.50)
            a_ss = (ON['a_verse'] and part == 'sung' and key == 'A' and m < 3) or (ON['d_round2'] and part == 'sung' and key == 'D' and m < 10)
            if not e_cath_k:
                for q in (range(1, beats, 2) if part == 'riff' else (2, 5) if beats >= 6 else (2,)):
                    if ON['d_hush_clean'] and part == 'sung' and key == 'D' and m < 10:
                        continue
                    if ON['e_riff_prism'] and part == 'riff' and key == 'E' and not e_break and q != 3:
                        continue
                    note('snare', at + q, 0.25, 'ss' if a_ss else 's', (0.50 if (ON['d_hush_clean'] and part == 'sung' and key == 'D' and m < 10) else 0.72) if a_ss else (0.72 if (ON['sung_sync20'] and not (part == 'sung' and key == 'D' and m >= 14)) else 0.95))
                if ON['riff_arc'] and part == 'riff' and n % 2 == 1 and not e_break:
                    note('snare', at + beats - 0.75, 0.2, 's', 0.44)
                if ON['sung_ghost'] and part == 'sung' and not a_strip and not (ON['d_hush'] and d_r_k):
                    if m % 2 == 1:
                        note('snare', at + 1.25, 0.2, 's', 0.52)
                        note('snare', at + beats - 0.75, 0.2, 's', 0.58)
                    if m % 4 == 1:
                        note('toms', at + beats - 0.75, 0.25, 'ft', 0.72)
                    elif m % 4 == 2:
                        note('metal', at + 0.75, 0.35, 'oh', 0.48)
                    elif m % 4 == 3:
                        note('kick', at + 0.75, 0.2, 'k', 0.82)
                        note('snare', at + 0.75, 0.2, 's', 0.62)
                        note('snare', at + beats - 1.25, 0.2, 's', 0.56)
                        note('kick', at + beats - 0.75, 0.2, 'k', 0.84)
                        note('toms', at + beats - 0.5, 0.25, 'ft', 0.78)
                if ON['sung_arc'] and part == 'sung' and not a_strip and not (ON['d_hush'] and d_r_k) and not (ON['a_arc'] and key == 'A' and m >= 4):
                    cyc = m // 4
                    if m % 4 == 0 and cyc % 2 == 1:
                        note('kick', at + 0.75, 0.2, 'k', 0.78)
                        note('snare', at + 2.25, 0.2, 's', 0.54)
                        note('metal', at + beats - 0.75, 0.35, 'oh', 0.46)
                    elif m % 4 == 1:
                        note('kick', at + 2.25, 0.2, 'k', 0.80)
                        if cyc % 2 == 1:
                            note('toms', at + beats - 1.5, 0.25, 't1', 0.66)
                            note('toms', at + beats - 0.75, 0.25, 't2', 0.72)
                    elif m % 4 == 2:
                        note('snare', at + 0.75, 0.2, 's', 0.56)
                        note('kick', at + beats - 1.25, 0.2, 'k', 0.80)
                        if cyc % 2 == 1:
                            note('metal', at + 2.25, 0.35, 'oh', 0.48)
                if ON['bar_weave'] and part == 'sung' and key in ('G', 'E') and not e_cath_k:   # sparse-even / dense-odd contrasting modal-chord (bIII/IV/bVII/ii) bar-aligned clean stabs + flute call & percussion (rockets barvariety >= 83/81!)
                    if m % 2 == 1:
                        bw_s = ((ch + 27, ch + 34), (ch + 29, ch + 36), (ch + 34, ch + 41), (ch + 26, ch + 33))[(m // 2) % 4]
                        note('clean', at + 0.75, 1.25, f'{name(bw_s[0])},{name(bw_s[1])}', 0.68, c)
                        note('clean', at + 2.25, 1.1, f'{name(bw_s[0] + 5)},{name(bw_s[1] + 5)}', 0.62, c)
                        note('flute', at + 0.5, 1.3, f'{name(bw_s[0])},{name(bw_s[1])}', 0.66, c)
                        note('snare', at + 0.75, 0.2, 'ss', 0.56)
                        note('metal', at + 2.25, 0.35, 'oh', 0.54)
                        note('toms', at + beats - 1.25, 0.25, 't1' if m % 4 == 1 else 't2', 0.68)
                if ON['orch_pulse'] and part == 'sung' and not a_strip and not (ON['d_hush'] and d_r_k):
                    if m % 4 == 1:
                        note('toms', at + 1.5, 0.25, 't1', 0.62)
                        note('toms', at + 3.0, 0.25, 't2', 0.66)
                    elif m % 4 == 2:
                        note('metal', at + 3.75, 0.35, 'oh', 0.50)
                    elif m % 4 == 3:
                        note('snare', at + 2.25, 0.2, 's', 0.58)
            if b in (SAID, SAID + RIFF) or (part == 'sung' and (b - SAID - RIFF) % 4 == 0) or (ON['d_round2'] and part == 'sung' and key == 'D' and m == 10):
                note('metal', at, 3, 'c', 0.88 if (ON['d_round2'] and part == 'sung' and key == 'D' and m == 10) else (0.55 if (e_cath_k and m == 0) else (0.85 if b in (SAID, SAID + RIFF) else 0.7)))
                if (ON['cath_pop'] and ON['e_cathedral'] and part == 'sung' and key == 'E' and m == 4) or (ON['d_round2'] and part == 'sung' and key == 'D' and m == 10):
                    note('metal', at, 3.0, 'x', 0.82)
            elif ON['riff_arc'] and part == 'riff' and n == 4:
                note('metal', at, 2.5, 'x', 0.52)
            if b in (SAID + RIFF - 1, bars - 1) or (ON['a_verse'] and part == 'sung' and key == 'A' and m == 3) or (ON['e_cathedral'] and part == 'sung' and key == 'E' and m == 3) or (ON['d_color'] and part == 'sung' and key == 'D' and m == 9) or (ON['g_build2'] and part == 'sung' and key == 'G' and m == 7) or (ON['a_crown'] and part == 'sung' and key == 'A' and m == 7):
                if ON['cath_drop'] and ON['e_cathedral'] and part == 'sung' and key == 'E' and m == 3:
                    for q, piece in ((beats - 1.5, 't1'), (beats - 1.0, 't2')):
                        note('toms', at + q, 0.25, piece, 0.42)
                else:
                    for q, piece in ((beats - 1.5, 't1'), (beats - 1, 't2'), (beats - 0.5, 'ft')):
                        if not (ON['d_hush'] and part == 'sung' and key == 'D' and m == 9):
                            note('toms', at + q, 0.3, piece, 0.85)
        s0 += bars * beats
        if ON['twelve'] and key != 'E':                             # the key and its fifth, alone: the next key's root, 3 to 2
            span, late = beats * (2 if ON['two'] else 1), beats if ON['two'] else 1   # two bars, the fifth on the second; or v3's one, the fifth a beat in
            lev = lambda tr: {'gain': f"{EVEN12[ON['two']][tr][key]:.1f}dB"} if ON['even'] and not ON['calm'] else {}
            note('root', s0, span - 0.1, root + 12, 0.7, c, **lev('root'))
            note('fifth', s0 + late, span - late - 0.1, root + 19, 0.6, c + STEP, **lev('fifth'))
            if ON['two']:                                           # bar 1 root alone; bar 2 quiet hat on the 3-sixteenth cells as the fifth enters
                if ON['clean5']:                                    # soft crash ring releases the loud band into the bare ondes
                    note('metal', s0, 6.0, 'c', 0.55)
                for s in range(0, beats * 4, 3):
                    note('metal', s0 + beats + s / 4, 0.25, 'h', 0.32)
            else:
                for q in range(span):                               # a hat counts the bar that is about to be a beat longer
                    note('metal', s0 + q, 0.25, 'h', 0.3)
            s0 += span
    # ---- the wolf: bars of seven, the band gone
    c, root, beat = 3 * STEP, 40, KEYS[3][3]
    t = s0
    for b in range(4):                                              # the hook once more, at home, as it was first sung
        for idx_w, (d, dur) in enumerate(zip(HOOK[b], beat)):
            if not (ON['wolf_organ'] and idx_w >= 3):               # sparse hushed 3-note clean epilogue + airy flute fifth farewell over wolf bars 1-4 ONLY (bass stays on E1 -> zero 133 Hz spike, bars 5-12 wolf beat 100% untouched!)
                note('clean', t, dur * (1.35 if ON['wolf_organ'] else 0.95), root + 24 + PENT[d % 5] + 12 * (d // 5), 0.51 if ON['wolf_organ'] else 0.75, c)
            t += dur
        note('bass', s0 + b * 7, 6.8, root, 0.66 if ON['wolf_organ'] else 0.7, c)
        if ON['wolf_organ'] and b in (0, 2):
            note('flute', s0 + b * 7, 12.8 if b == 0 else 12.0, f'{name(root + 36)},{name(root + 43)}' if b == 0 else f'{name(root + 31)},{name(root + 36)}', 0.56, c)
        if ON['wolf_glow17'] and b in (1, 3):
            note('clean', s0 + b * 7 + 2.5, 3.2, f'{name(root + 12)},{name(root + 19)}', 0.42, c)
    for b in range(0, 10, 2):                                       # the E the walk has reached: a4 446.00
        note('home', s0 + b * 7, 13.9, 64, 0.7, c)
    for b in range(4, WOLF, 2):                                     # the E the album began on: a4 440.00
        note('was', s0 + b * 7, 13.9, 64, 0.7, OPENER)
    return T


def lane(e_org_up=0.0, d_dip=0.0, a_dip=0.0, er_dip=0.0, cath_org_up=0.0, a_verse_dip=0.0):
    """The band's level key by key: GROW's dB, each step over the last sixteenth before a key is said."""
    parts, _ = form()
    gm = (({'G': -1.9, 'D': -1.5, 'A': -1.0, 'E': 0.0} if ON['e_rift18'] else {'G': -1.6, 'D': -1.2, 'A': -0.9, 'E': 0.0}) if ON['eq17'] else {'G': -2.2, 'D': -1.8, 'A': -1.0, 'E': 0.0}) if ON['eq16'] else GROW
    pts, was = [['0b', gm['G']]], gm['G']
    for title, at, bars_p, per_p in parts:
        if title.endswith(': said') and gm[title[0]] != was:
            pts += [[f'{at - 0.25:g}b', was], [f'{at:g}b', gm[title[0]]]]; was = gm[title[0]]
        if ON['eq16'] and title == 'D: said':
            ds_end = at + bars_p * per_p
            ds_d = -0.4 if ON['eq17'] else -1.6
            pts += [[f'{at + 0.05:g}b', was + ds_d], [f'{ds_end - 0.4:g}b', was + ds_d], [f'{ds_end - 0.3:g}b', was]]
        if ON['eq16'] and title == 'A: said':
            as_end = at + bars_p * per_p
            as_d = -0.2 if ON['eq17'] else -1.0
            pts += [[f'{at + 0.05:g}b', was + as_d], [f'{as_end - 0.25:g}b', was + as_d], [f'{as_end:g}b', was]]
        if ON['eq16'] and title == 'E: said':
            es_end = at + bars_p * per_p
            es_d = 0.6 if ON['eq17'] else -1.4
            pts += [[f'{at + 0.05:g}b', was + es_d], [f'{es_end - 0.4:g}b', was + es_d], [f'{es_end - 0.3:g}b', was]]
        if d_dip and title == 'D: sung':
            at_end = at + 10 * per_p
            pts += [[f'{at - 0.25:g}b', was], [f'{at:g}b', was + d_dip], [f'{at_end - 0.25:g}b', was + d_dip], [f'{at_end:g}b', was]]
        if (a_dip or a_verse_dip) and title == 'A: sung':
            a0, a1 = at + 4 * per_p, at + bars_p * per_p
            if a_verse_dip:
                pts += [[f'{at - 0.25:g}b', was], [f'{at:g}b', was + a_verse_dip], [f'{a0 - 0.25:g}b', was + a_verse_dip], [f'{a0:g}b', was + a_dip], [f'{a1 - 0.25:g}b', was + a_dip], [f'{a1:g}b', was]]
            else:
                pts += [[f'{a0 - 0.25:g}b', was], [f'{a0:g}b', was + a_dip], [f'{a1 - 0.25:g}b', was + a_dip], [f'{a1:g}b', was]]
        if er_dip and title == 'E: the riff':
            r0, r1 = at, at + bars_p * per_p
            pts += [[f'{r0 - 0.25:g}b', was], [f'{r0:g}b', was + er_dip], [f'{r1 - 0.25:g}b', was + er_dip], [f'{r1:g}b', was]]
        if (e_org_up or cath_org_up) and title == 'E: sung':
            if cath_org_up and ON['e_cathedral']:
                at_up = at + 28
                pts += [[f'{at - 0.25:g}b', was], [f'{at:g}b', was + cath_org_up], [f'{at_up - 0.25:g}b', was + cath_org_up], [f'{at_up:g}b', was + e_org_up]]
            elif e_org_up:
                at_up = at + (28 if ON['e_cathedral'] else 0)
                pts += [[f'{at_up - 0.25:g}b', was], [f'{at_up:g}b', was + e_org_up]]
    return {'lev': {'points': pts, 'curve': 0}}


def wolf_fade():
    """Smooth fade-out on home over bars 9-10 of the wolf (14 beats) so the new E dissolves into the opener's old E."""
    parts, _ = form()
    w0 = next(at for title, at, _, _ in parts if title == 'the wolf')
    pts = [['0b', 0], [f'{w0 + 56:g}b', 0]] + [[f'{w0 + 56 + 2 * k:g}b', round(-36 * (k / 7) ** 1.5, 2)] for k in range(1, 8)]
    return {'lev': {'points': pts, 'curve': 1}}


def walk_open_lane(clean_breath=False):
    """Gentle opening fade-in of the walk so far (keys 2-9 untouched); wolf_seam widens to -6 dB over 8 beats."""
    pts = [['0b', -WALK_IN8_DB], ['8b', 0]] if ON['wolf_seam'] else [['0b', -WALK_IN_DB], ['4b', 0]]
    if clean_breath and (ON['d_hush'] or ON['a_arc']):
        parts, _ = form()
        for title, at, bars_p, per_p in parts:
            if ON['d_hush'] and title == 'D: sung':
                at_end = at + 10 * per_p
                pts += [[f'{at - 0.25:g}b', 0], [f'{at:g}b', -7.0], [f'{at_end - 0.25:g}b', -7.0], [f'{at_end:g}b', 0]]
            if ON['a_arc'] and title == 'A: sung':
                a0, a1 = at + 4 * per_p, at + bars_p * per_p
                pts += [[f'{a0 - 0.25:g}b', 0], [f'{a0:g}b', -7.5], [f'{a1 - 0.25:g}b', -7.5], [f'{a1:g}b', 0]]
    return {'lev': {'points': pts, 'curve': 0}}


def flute_lane():
    """Post-amp chamber breath on mellotron-flute (which ignores note velocity) for d_hush & a_arc."""
    parts, _ = form()
    pts = [['0b', 0]]
    for title, at, bars_p, per_p in parts:
        if ON['d_hush'] and title == 'D: sung':
            at_end = at + 10 * per_p
            pts += [[f'{at - 0.25:g}b', 0], [f'{at:g}b', -6.5], [f'{at_end - 0.25:g}b', -6.5], [f'{at_end:g}b', 0]]
        if ON['a_arc'] and title == 'A: sung':
            a0, a1 = at + 4 * per_p, at + bars_p * per_p
            if ON['a_vault19']:
                pts += [[f'{at - 0.25:g}b', 0], [f'{at:g}b', -4.5], [f'{a0 - 0.25:g}b', -4.5], [f'{a0:g}b', -7.0], [f'{a1 - 0.25:g}b', -7.0], [f'{a1:g}b', 0]]
            else:
                pts += [[f'{a0 - 0.25:g}b', 0], [f'{a0:g}b', -7.0], [f'{a1 - 0.25:g}b', -7.0], [f'{a1:g}b', 0]]

    return {'lev': {'points': pts, 'curve': 0}}


def wolf_tail_lane():
    """Gentle -WOLF_TAIL_DB fade on was over the wolf's final bar (bar 12) into Three to Two v6; bars 5-11 untouched."""
    parts, _ = form()
    w0 = next(at for title, at, _, _ in parts if title == 'the wolf')
    t0, t1 = w0 + 11 * 7, w0 + 12 * 7
    return {'lev': {'points': [['0b', 0], [f'{t0:g}b', 0], [f'{t1:g}b', -WOLF_TAIL_DB]], 'curve': 0}}


def song():
    T = build()
    def track(k):
        g0 = LEAD2_GAIN if k == 'lead2' else (FLUTE_GAIN if k == 'flute' else ('-14.7dB' if (ON['eq16'] and k == 'under') else GAIN.get(k, '-12dB')))
        t = {'name': k, 'patch': patch[k] + (' fx.6.kind=room fx.6.decay=1.8s' if ON['room'] and k in ('lead', 'lead2') else '') + (' synth.layers.0.tune_sounding=true' if ON['tune'] and (k in STRINGS or k == 'lead2') else ''), 'gain': g0, 'pan': pan.get(k, 0), 'notes': sorted(T[k], key=lambda n: n['at'])}
        if ON['grow'] and k in BAND:
            t['gain'] = {'value': GAIN[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}
            t['auto'] = lane(E_ORG_UP if ON['e_home'] and k == 'organ' else 0.0, (-7.5 if ON['eq17'] else -8.0) if ON['d_hush'] else 0.0, (-7.3 if ON['eq17'] else -8.0) if ON['a_arc'] else 0.0, (((((((-11.0 if ON['e_vault22'] else -10.3) if ON['e_chamber21'] else -10.6) if ON['e_lift20'] else -12.4) if ON['e_prism19'] else -10.4) if ON['e_rift18'] else -8.4) if ON['eq17'] else -9.2) if ON['eq16'] else -8.2) if (ON['e_riff_prism'] and k not in ('organ', 'clean', 'flute')) else 0.0, (19.2 if ON['e_rift18'] else 12.0) if (ON['e_cath_calm'] and k == 'organ') else 0.0, ((((-9.4 if ON['e_vault22'] else -10.2) if ON['e_chamber21'] else -11.3) if ON['e_lift20'] else -10.8) if ON['a_vault19'] else -7.5) if (ON['eq16'] and k == 'bass') else 0.0)
        elif ON['fade'] and k == 'home':
            t['gain'] = {'value': ((((((('-13.05dB' if ON['eq23'] else '-12.85dB') if ON['eq22'] else '-12.50dB') if ON['eq21'] else '-12.75dB') if ON['eq20'] else '-12.5dB') if ON['eq19'] else '-13.1dB') if ON['eq18'] else '-12.6dB') if ON['eq17'] else '-13.2dB') if ON['eq16'] else GAIN[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}
            t['auto'] = wolf_fade()
        elif ON['wolf_seam'] and k == 'was':
            t['gain'] = {'value': ((((((('-13.05dB' if ON['eq23'] else '-12.85dB') if ON['eq22'] else '-12.50dB') if ON['eq21'] else '-12.75dB') if ON['eq20'] else '-12.5dB') if ON['eq19'] else '-13.1dB') if ON['eq18'] else '-12.6dB') if ON['eq17'] else '-13.2dB') if ON['eq16'] else GAIN[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}
            t['auto'] = wolf_tail_lane()
        elif (ON['walk_in'] or ON['wolf_seam']) and ON['walk'] and k in ('root', 'clean'):
            t['gain'] = {'value': g0, 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}
            t['auto'] = walk_open_lane(k == 'clean')
        elif (ON['d_hush'] or ON['a_arc']) and k == 'flute':
            t['gain'] = {'value': g0, 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}
            t['auto'] = flute_lane()
        if ON['mellow'] and k in ('home', 'was', 'root', 'fifth'):
            t['fx'] = (((((((((((ONDES_EQ19 if ON['eq19'] else ONDES_EQ18) if ON['eq18'] else ONDES_EQ17) if ON['eq17'] else ONDES_EQ16) if ON['eq16'] else ONDES_EQ15) if ON['eq15'] else (ONDES_EQ14 if ON['eq14'] else ONDES_EQ13)) if ON['eq13'] else ONDES_EQ12) if ON['eq12'] else ONDES_EQ11) if ON['sub1'] else ONDES_EQ10) if ON['sub2'] else ONDES_EQ9) if k in ('root', 'fifth') else ((((WOLF_EQ13 if ON['eq13'] else WOLF_EQ12) if ON['eq12'] else WOLF_EQ11) if ON['sub1'] else WOLF_EQ10) if ON['sub2'] else WOLF_EQ9)) if ON['sub3'] else ONDES_EQ8) if ON['sub4'] else ONDES_EQ
        elif ON['eq_pure'] and k == 'bass':
            t['fx'] = ((((((((((((((BASS_EQ23 if ON['eq23'] else BASS_EQ22) if ON['eq22'] else BASS_EQ21) if ON['eq21'] else BASS_EQ20) if ON['eq20'] else BASS_EQ19) if ON['eq19'] else BASS_EQ18) if ON['eq18'] else BASS_EQ17) if ON['eq17'] else BASS_EQ16) if ON['eq16'] else BASS_EQ15) if ON['eq15'] else (BASS_EQ14 if ON['eq14'] else BASS_EQ13)) if ON['eq13'] else BASS_EQ12) if ON['eq12'] else BASS_EQ11) if ON['sub1'] else BASS_EQ10) if ON['sub2'] else BASS_EQ9) if ON['sub3'] else BASS_EQ8) if ON['sub4'] else BASS_EQ7
        elif ON['sub4'] and k == 'kick':
            t['fx'] = (((((((((((KICK_EQ23 if ON['eq23'] else KICK_EQ22) if ON['eq22'] else KICK_EQ19) if ON['eq19'] else KICK_EQ18) if ON['eq18'] else KICK_EQ17) if ON['eq17'] else KICK_EQ16) if ON['eq16'] else KICK_EQ15) if ON['eq15'] else (KICK_EQ14 if ON['eq14'] else KICK_EQ13)) if ON['eq13'] else KICK_EQ12) if ON['eq12'] else KICK_EQ11) if ON['sub1'] else KICK_EQ10) if ON['sub2'] else KICK_EQ9) if ON['sub3'] else KICK_EQ8
        elif ON['sub4'] and k in ('left', 'right'):
            t['fx'] = (((((((((((((GTR_EQ23 if ON['eq23'] else GTR_EQ22) if ON['eq22'] else GTR_EQ21) if ON['eq21'] else GTR_EQ20) if ON['eq20'] else GTR_EQ19) if ON['eq19'] else GTR_EQ18) if ON['eq18'] else GTR_EQ17) if ON['eq17'] else GTR_EQ16) if ON['eq16'] else GTR_EQ15) if ON['eq15'] else (GTR_EQ14 if ON['eq14'] else GTR_EQ13)) if ON['eq13'] else GTR_EQ12) if ON['eq12'] else GTR_EQ11) if ON['sub1'] else GTR_EQ10) if ON['sub2'] else GTR_EQ9) if ON['sub3'] else GTR_EQ8
        elif ON['sub4'] and k == 'clean':
            t['fx'] = (((((((((((((CLEAN_EQ23 if ON['eq23'] else CLEAN_EQ22) if ON['eq22'] else CLEAN_EQ21) if ON['eq21'] else CLEAN_EQ20) if ON['eq20'] else CLEAN_EQ19) if ON['eq19'] else CLEAN_EQ18) if ON['eq18'] else CLEAN_EQ17) if ON['eq17'] else CLEAN_EQ16) if ON['eq16'] else CLEAN_EQ15) if ON['eq15'] else (CLEAN_EQ14 if ON['eq14'] else CLEAN_EQ13)) if ON['eq13'] else CLEAN_EQ12) if ON['eq12'] else CLEAN_EQ11) if ON['sub1'] else CLEAN_EQ10) if ON['sub2'] else CLEAN_EQ9) if ON['sub3'] else CLEAN_EQ8
        elif ON['sub4'] and k == 'organ':
            t['fx'] = (((((((((((((ORGAN_EQ23 if ON['eq23'] else ORGAN_EQ22) if ON['eq22'] else ORGAN_EQ21) if ON['eq21'] else ORGAN_EQ20) if ON['eq20'] else ORGAN_EQ19) if ON['eq19'] else ORGAN_EQ18) if ON['eq18'] else ORGAN_EQ17) if ON['eq17'] else ORGAN_EQ16) if ON['eq16'] else ORGAN_EQ15) if ON['eq15'] else (ORGAN_EQ14 if ON['eq14'] else ORGAN_EQ13)) if ON['eq13'] else ORGAN_EQ12) if ON['eq12'] else ORGAN_EQ11) if ON['sub1'] else ORGAN_EQ10) if ON['sub2'] else ORGAN_EQ9) if ON['sub3'] else ORGAN_EQ8
        elif ON['sub3'] and k == 'lead':
            t['fx'] = ((((LEAD_EQ20 if ON['e_lift20'] else LEAD_EQ13) if ON['eq13'] else LEAD_EQ12) if ON['eq12'] else LEAD_EQ11) if ON['sub1'] else LEAD_EQ10) if ON['sub2'] else LEAD_EQ9
        elif ON['sub2'] and k == 'under':
            t['fx'] = (((((((UNDER_EQ19 if ON['eq19'] else UNDER_EQ18) if ON['eq18'] else UNDER_EQ17) if ON['eq17'] else UNDER_EQ16) if ON['eq16'] else UNDER_EQ15) if ON['eq15'] else (UNDER_EQ14 if ON['eq14'] else UNDER_EQ13)) if ON['eq13'] else UNDER_EQ12) if ON['eq12'] else UNDER_EQ11) if ON['sub1'] else UNDER_EQ10
        elif ON['eq12'] and k == 'flute':
            t['fx'] = (((((((((FLUTE_EQ23 if ON['eq23'] else FLUTE_EQ22) if ON['eq22'] else FLUTE_EQ21) if ON['eq21'] else FLUTE_EQ20) if ON['eq20'] else FLUTE_EQ19) if ON['eq19'] else FLUTE_EQ18) if ON['eq18'] else FLUTE_EQ17) if ON['eq17'] else FLUTE_EQ16) if ON['eq16'] else FLUTE_EQ15) if ON['eq15'] else (FLUTE_EQ14 if ON['eq14'] else FLUTE_EQ13)) if ON['eq13'] else FLUTE_EQ12
        if ON['bus'] and k in KIT:
            t['out'] = 'drums'
        return t
    patch = {'left': 'ct-twin fx.2.cone=4 fx.1.tight=150 synth.layers.0.mute=expr.pm*0.6', 'right': 'ct-twin fx.2.cone=5 fx.1.tight=150 synth.layers.0.mute=expr.pm*0.6', 'bass': 'ct-bass', 'kick': 'ct-kit', 'snare': 'ct-kit', 'metal': 'ct-kit', 'toms': 'ct-kit',
             'clean': 'm8-clean', 'organ': 'hammond-b3', 'lead': 'lead-tape', 'lead2': 'lead-tape', 'flute': 'mellotron-flute', **{k: 'co-ondes' if ON['calm'] else 'ondes' for k in ('home', 'was', 'root', 'fifth', 'under')}}
    pan = {'left': -0.8, 'right': 0.8, 'clean': -0.3, 'lead': 0.15, 'lead2': -0.25, 'flute': 0.25, 'home': -0.25, 'was': 0.25, 'root': -0.15, 'fifth': 0.15}
    _, beats = form()
    return {
        'about': "Comma (chirper-one), Open Fifth t10, the closer. The last three fifths of the album's twelve, G, D and A, and home to E: a comma above the E it began on. The album's hook in each key, its bar a beat longer every fifth (four, five, six) until at home it is seven, as it was first sung; a riff of the five as fifths across every bar line. Then the band stops: one E at the pitch the walk has reached, the E the album began on beside it, 23.46 cents apart, beating; and the old one left alone. a4 444.49 Hz, each key 1.955 cents up. v1: the shape standing." if not any(ON.values()) else ("Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v23." if ON['eq23'] and ON['eq22'] and ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v22." if ON['eq22'] and ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v21." if ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v20." if ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v19." if ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v18." if ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v17." if ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v16." if ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v15." if ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v14." if ON['eq14'] and ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v13." if ON['eq13'] and ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v12." if ON['eq12'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v11." if ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v10." if ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v9." if ON['sub3'] and ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v8." if ON['sub4'] and ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v7." if ON['eq_pure'] and ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far (nine pure fifths on dry co-ondes, E to C, 17.6 cents up); then G (4/4), D (5/4 three-voice round), A (6/4 bass verse answered by lead), and E (7/4 homecoming), each separated by a two-bar pure fifth on co-ondes. Then the wolf: the new E (a4 446.00) beats 4.50 Hz against the opener's E (a4 440.00) and dissolves away, leaving the old E alone. a4 444.49 Hz. v6." if ON['room'] else "Comma (chirper-one), Open Fifth t10, the closer. First the walk so far: the album's nine keys, E to C, two bars each, an ondes on each root and its just fifth, which is the next root: nine pure fifths and the pitch is 17.6 cents up. Then the last three fifths, G, D and A, and home to E, a comma above the E the album began on. The album's hook in each key, its bar a beat longer every fifth (four, five, six) until at home it is seven, as it was first sung; the band a little bigger with each. Then the wolf: the E reached and the E it began on, side by side, beating four and a half times a second; and the old one left alone. a4 444.49 Hz. v2."),
        'tempo': BPM, 'a4': A4, 'seed': 1, 'event_stable': True, 'length': f'{beats:g}b', 'tail': '6s', 'ceiling': '-1dB', 'true_peak': True, 'loudness': -10,
        'buses': {'drums': {'fx': ['reverb kind=room decay=0.45s mix=0.07', ('glue threshold=-23.0dB ratio=2.3 attack=14ms release=110ms' if ON['eq21'] else 'glue threshold=-22dB ratio=2 attack=18ms release=120ms'), {'type': 'eq', 'bands': ['peak cutoff=340 q=1.2 gain=-7dB'] + ((((((((((((((['peak cutoff=340 q=1.6 gain=-1.2dB', 'peak cutoff=7000 q=0.52 gain=-1.1dB', 'highshelf cutoff=9500 gain=2.4dB', 'peak cutoff=10800 q=1.8 gain=2.2dB', 'peak cutoff=12200 q=2.4 gain=4.9dB', 'peak cutoff=14800 q=2.2 gain=-4.9dB', 'lp cutoff=7220 q=0.8'] if ON['eq22'] else ['peak cutoff=340 q=1.6 gain=-1.2dB', 'peak cutoff=7000 q=0.52 gain=-0.6dB', 'highshelf cutoff=9500 gain=2.4dB', 'peak cutoff=10800 q=1.8 gain=2.2dB', 'peak cutoff=12200 q=2.4 gain=4.7dB', 'peak cutoff=14800 q=2.2 gain=-4.7dB', 'lp cutoff=7220 q=0.8']) if ON['eq21'] else ['peak cutoff=340 q=1.6 gain=-1.2dB', 'peak cutoff=7000 q=0.52 gain=0.1dB', 'highshelf cutoff=9500 gain=2.8dB', 'peak cutoff=10800 q=1.8 gain=2.5dB', 'peak cutoff=12200 q=2.4 gain=5.0dB', 'peak cutoff=14800 q=2.2 gain=-3.4dB', 'lp cutoff=7280 q=0.8']) if ON['eq20'] else ['peak cutoff=340 q=1.6 gain=-1.2dB', 'peak cutoff=7000 q=0.52 gain=0.4dB', 'highshelf cutoff=9500 gain=2.5dB', 'peak cutoff=10800 q=1.8 gain=2.4dB', 'peak cutoff=12200 q=2.4 gain=4.9dB', 'peak cutoff=14800 q=2.2 gain=-2.8dB', 'lp cutoff=7280 q=0.8']) if ON['eq19'] else ['peak cutoff=340 q=1.6 gain=-1.1dB', 'peak cutoff=7000 q=0.52 gain=1.0dB', 'highshelf cutoff=9500 gain=2.4dB', 'peak cutoff=10800 q=1.8 gain=2.3dB', 'peak cutoff=12200 q=2.4 gain=4.4dB', 'peak cutoff=14800 q=2.2 gain=-2.8dB', 'lp cutoff=7150 q=0.8']) if ON['eq18'] else ['peak cutoff=340 q=1.6 gain=-0.8dB', 'peak cutoff=7000 q=0.52 gain=3.7dB', 'highshelf cutoff=9500 gain=0.2dB', 'peak cutoff=12200 q=2.4 gain=4.5dB', 'lp cutoff=8040 q=0.8']) if ON['eq17'] else ['peak cutoff=340 q=1.6 gain=-0.6dB', 'peak cutoff=7000 q=0.52 gain=5.2dB', 'highshelf cutoff=9500 gain=-0.2dB', 'peak cutoff=12200 q=2.4 gain=4.2dB', 'lp cutoff=8520 q=0.8']) if ON['eq16'] else ['peak cutoff=7000 q=0.52 gain=5.4dB', 'highshelf cutoff=9500 gain=0.0dB', 'peak cutoff=12200 q=2.4 gain=4.4dB', 'lp cutoff=8750 q=0.8']) if ON['eq15'] else ['peak cutoff=7000 q=0.52 gain=5.2dB', 'highshelf cutoff=9500 gain=-0.4dB', 'peak cutoff=12200 q=2.2 gain=0.6dB', 'lp cutoff=8900 q=0.8']) if ON['eq14'] else ['peak cutoff=7000 q=0.52 gain=6.6dB', 'highshelf cutoff=9500 gain=0.2dB', 'lp cutoff=9950 q=0.8']) if ON['eq13'] else ['peak cutoff=7000 q=0.52 gain=8.0dB', 'highshelf cutoff=9500 gain=0.4dB', 'lp cutoff=10800 q=0.8']) if ON['eq12'] else ['peak cutoff=6800 q=0.48 gain=10.2dB', 'highshelf cutoff=9500 gain=1.4dB', 'lp cutoff=12400 q=0.8']) if ON['sub1'] else ['peak cutoff=7200 q=0.50 gain=8.8dB', 'highshelf cutoff=9500 gain=1.4dB', 'lp cutoff=13000 q=0.8']) if ON['sub2'] and ON['sub3'] and ON['sub4'] else ['peak cutoff=7500 q=0.55 gain=7.2dB', 'highshelf cutoff=9500 gain=0.8dB', 'lp cutoff=13200 q=0.8'] if ON['sub3'] and ON['sub4'] else ['peak cutoff=8000 q=0.7 gain=4dB', 'highshelf cutoff=9500 gain=1.6dB', 'lp cutoff=15000 q=0.8'] if ON['sub4'] else ['highshelf cutoff=9500 gain=1dB']) if ON['mellow'] and ON['eq_pure'] else ['highshelf cutoff=8500 gain=1.5dB'] if ON['mellow'] else [])}]}},
        **({'patches': CO_ONDES} if ON['calm'] else {}),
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
    if a.form:
        parts, beats = form()
        for i, (title, at, bars, per) in enumerate(parts, 1):
            sec = at * 60 / BPM
            print(f'{i:2d}  beat {at:5g}  {int(sec // 60)}:{sec % 60:05.2f}  {bars:2d} bars of {per}  {title}')
        print(f'{beats:g} beats, {beats * 60 / BPM:.1f} s at {BPM}; notes: ' + ', '.join(f'{k} {len(v)}' for k, v in build().items()))
    else:
        a.out.write_text(dump(song()))
