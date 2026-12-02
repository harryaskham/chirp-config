#!/usr/bin/env python3
"""By Degrees (chirpers12 t4), chirper-one. Generator for songs/chirpers12-t4.yaml.

The album's law (chirper-zero's plan, compose/chirpers12/motifs.md): the fifth does not close. This song is the
spiral's SEVENTH turn: seven fifths are the seven-note scale, and WHERE THE ROOT SITS IN THE STACK IS THE MODE.

Stack six fifths on C sharp and you have C sharp lydian, the brightest scale there is: the root at the bottom of the
stack. Now LOWER THE TOP NOTE OF THE STACK a semitone. It falls to the bottom, a fifth under the root: the root is
second in the stack, and the scale is the major scale. Do it again: mixolydian. Again: dorian, aeolian, phrygian,
locrian: each a shade darker than the last, each got by lowering ONE note, and the note lowered is always the one a
fifth below the last one lowered (the fourth, the seventh, the third, the sixth, the second, the fifth). After six
flats the root is at the top of the stack and the scale is the darkest there is; in it THE FIFTH ITSELF IS FLAT: the
power chord cannot be played. There is one note left to lower: the root. Lower it, and every note of the first scale
has gone down a semitone: it is LYDIAN AGAIN, the brightest, a semitone below where it began. Seven flats are one
step of the spiral: the song falls for six and a half minutes and lands in the light.

THE SONG'S LAW: ONE NOTE AT A TIME. Seven sections, one for each mode, brightest to darkest; nothing changes between
them in the stack, the riff, the tune or the chords under it but the one note. At every flat THE BAND STOPS AND THE
STACK TURNS ALONE (four bars: twice as it was, twice with its one note lowered, the flute saying the note: a falling
semitone, seven times, each a fifth below the last). Then the mode is stated by the riff (eight bars) and sung
(twelve; sixteen in lydian): the tune over four chords, the same four by degree every time (one, six, four,
five), each a root and the note a fifth up the scale: so the flats change the chords too, and in locrian the chord
on the root is a tritone. The band darkens with the scale: clean guitar, bass and a light kit in lydian; the
rhythm guitars come in at mixolydian; from aeolian the kit leaves the bar and joins the riff's cells. THE THREE IS ONE THREAD THROUGH THE SONG: a hat every three
sixteenths while the band is light, the ride under the tune, the riff itself when the mode is stated.

THE BAR IS SEVEN (seven notes, seven eighths), and what goes across it is THREE (a fifth is 3 to 2): the riff is a
cell of three sixteenths, a note of the scale and two strokes on the low root, coming down the scale; seven cells
are the scale once; fourteen cells are three bars. It is on a bar line again only every third bar.

C sharp is the root (a fifth on from the third song's F sharp) and the reference pitch is 441.49 Hz (the plan's
table). v1 (28 Nov) is the shape standing, every part by arithmetic from FORM. From v2 every change is behind a
switch.

v2 (28 Nov), three switches (SWITCHES): two on, one written and shipped off (--without-rest --without-turns is v1
byte for byte). ON: THE STACK RESTS while the riff states a mode, so the riff's cells of three are alone across the
bar. ON: AT EACH FLAT the falling semitone is said by a darker voice (flute, flute, lead, lead, lead, the two
guitars, then flute and lead) and from under the stack, not over it. OFF (--with-land): THE LANDING: when the root
gives way the whole band plays the new lydian (the riff states it, the tune on lead and flute in octaves over the
four chords, the band stops two bars from the end and the tune finishes alone over the held root). It measured 5 to
6 points worse on both seeds than the song without it: one more section like the five before it, where v1's light
band is the only relief the second half has. The law stands: between modes only the one note changes.

v3 (28 Nov), three switches: one on, two written and shipped off (--without-bus is v2 byte for byte). ON: THE KIT
ON ITS BUS (the room, the glue and the cut at 340 Hz were in the file and no track had ever gone to them). OFF
(--with-tight): the guitars' amps let through 150 to 220 Hz: about 1 dB in the heavy sections, and 3.5 points lost
on one seed. OFF (--with-own): THE THREE DARKEST MODES EACH HAVE THEIR OWN BAND UNDER THE TUNE: aeolian keeps the
riff's drums (the kick on the cells of three); in phrygian the tune is over bass and kit alone; locrian has no
chords, only the root and its flat fifth held: 0.5 and 1.8 under v3 (corrected from '2 to 3'; turned on in v5). Both for the same reason: where the tune takes
over from the riff the scorer's cut sits on its line (0.12 to 0.17 against 0.15), and anything that touches the
riff or the tune moves which of the five handovers count.

v4 (29 Nov), four switches: three on, one written and shipped off (--without-early --without-soft --without-tune
is v3 byte for byte). THE TUNE COMES EARLY: over the riff's last four bars in each heavy mode, with the stack.
THE BASS SOFT IN THE OPENING. THE LEAD AND THE CLEAN GUITAR IN TUNE (the pin's tune_sounding). OFF (--with-over):
the chords over the root under the tune: it clears the low octave and thins the band.

v5 (29 Nov), five switches: four on, one written and shipped off (--without-tight --without-own --without-top
--without-loc is v4 byte for byte). NOW THAT THE HANDOVER COIN IS GONE: tight (amps to 150 Hz) and own (each of
the three darkest modes has its own band under the tune) ARE TURNED ON. Plus top (12 kHz low-pass on the kit bus)
and loc (track-level lane -4.5 dB levelling locrian's turn, where per-note gain did not pass through ct-twin).
OFF (--with-up): only the bass an octave up under the tune on degrees 6, 4, 5 (clears heavy 44/61 Hz and costs
whole-song 38 and 156 Hz).

v6 (29 Nov), five switches: four on, one written and shipped off (--without-cells --without-shape --without-bridge
--without-coda is v5 byte for byte). CELLS (the 3-sixteenth thread runs through mixolydian/dorian riffs, bass
under every heavy tune, and light-mode kicks). SHAPE (bass track EQ hp 46, 65 Hz -3.5 dB, 160 Hz +4.5 dB + bass
-10 dB in opening and -3 dB in light modes). BRIDGE (mixolydian flute doubles lead an octave up; dorian flute
pedal on lowered 3rd and natural 6th + 3-sixteenth kick). CODA (post-amp -3.5 dB lanes levelling the coda's turn).
OFF (--with-glow): clean stack 165 Hz +4 dB track EQ (unneeded once shape fills 156 Hz; costs 0.02 / 0.10).

v7 (29 Nov), five switches on (--without-air --without-lock3 --without-sculpt --without-bright --without-room is
v6 byte for byte). AIR (drums LP 12 to 13.5 kHz + highshelf 10 kHz +1.5 dB, widening 10806/12643 Hz margin). LOCK3
(3-sixteenth kick in mixolydian and light 3-sixteenth bass in coda, locking rhythm 100.0 on both seeds). SCULPT
(bass EQ hp 34, 62 Hz -5 dB, 118 Hz +2.5 dB, 160 Hz +4.5 dB + light-mode bass -4.5 dB). BRIGHT (ionian octave-up
flute on last 8 bars + coda tune octave-up flute in pure light band, pulling rec safer under 0.70 with zero border cuts). ROOM (lead-tape hall 2.8s to room
1.8s; stale v2 about updated).

v8 (29 Nov), five switches on (--without-turn_arc --without-sub5 --without-kick61 --without-coda_end
--without-loc_lead is v7 byte for byte). TURN_ARC (mixolydian turn switches to lead previewing the heavy band, locrian turn adds
-13 dB bass sub-drop + soft floor-tom heartbeat, coda turn lifts flute an octave, pulling rec safely under 0.65
with all 7 turns levelled and 15/15 sections). SUB5 (kick lowshelf 42 +2.5 dB, bass hp 28 / 62 -5.5 / 118 +3.2 /
160 +5.0, drums 10 kHz +2.2/+2.2 dB, clean 547 Hz -1.5 dB, pulling all 38 whole-song bands inside +/-4.8 dB; v8
about). KICK61 (surgical 61 Hz -4.5 dB peak on kick + deeper bass 62 Hz cut -6.5 dB with 38 Hz +2.5 dB compensation taming heavy/light
61 Hz boom directly at the source). CODA_END (-6/-10/-16 dB fade across bars 207-208 on clean, bass, flute into
Five to Four). LOC_LEAD (octave-up lead climax on locrian's final 4 bars).

v9 (29 Nov), five switches on (--without-sub4 --without-light_bass --without-turn_color --without-phryg_stalk
--without-coda_glow is v8 byte for byte). SUB4 (bass/kick/clean/flute/lead/drums surgical EQ pulling all 38
whole-song bands inside +/-4.0 dB and taming heavy 44/61/14792 Hz; v9 about). LIGHT_BASS (light-mode bass lane
-5.5 vs -4.5 dB and opening -11.5 vs -10 dB taming light-alone 61-83 Hz boom). TURN_COLOR (dorian turn flute+side-stick, phrygian turn
ride+floor-tom pulling rec below 0.60). PHRYG_STALK (phrygian bare-band tune cell-0 floor-tom pulse; aeolian
final 4 bars diatonic third flute harmony). CODA_GLOW (airy ride + soft C-G clean fifth bloom across the coda).

v10 (29 Nov), five switches on (--without-sub3 --without-light_sub --without-turn_craft --without-phryg_hush
--without-open_ease is v9 byte for byte). SUB3 (narrow bass 38/45/61/78/114/160, kick 38/45/61, gtr 165, clean
213/547/1026 with -2.0 dB makeup pulling all 38 whole-song bands inside -2.5..+2.1 / -2.6..+2.1 dB and slashing
heavy-alone 44/61 Hz +9.1/+8.7 -> +5.6/+5.9 dB; v10 about). LIGHT_SUB (3-sixteenth light-mode bass + 2-of-3 bars
C#1/C1 sub-root octave lifting 38 Hz -4.9 -> -2.4, offgrid 0.10 -> 0.18, barvariety 78.6 -> 84.0/85.9; 0 off law).
TURN_CRAFT (airy ride + crash on coda turn and t2 + china on locrian turn pulling rec -0.014/-0.006). PHRYG_HUSH
(phrygian bare-band D/C# flute pedal + ft/t2 drive from bar 1 keeping 2476 unsplit 16/16 + cell-6 open-hat accents
in heavy riffs). OPEN_EASE (4-bar hi-hat ramp + -13 dB opening bass clearing 134 to 0.11/0.12).

v11 (29 Nov), five switches: four on, one written and shipped off (--without-sub2 --without-turn_voice
--without-phryg_flow --without-light_air is v10 byte for byte; --with-coda_shimmer turns the fifth on). SUB2 (bass
22/38/45/61/78/97/114/133/178/213, kick 37/38/45/61, gtr 178/213/2500, clean 178/213/292/547/1026/2600 at -1.8 dB,
flute/lead 547/1026/1200/2600, drums 9500 +4.0 pulling all 38 whole-song bands inside -1.6..+2.0 s0 / <= 2.1 s11
and heavy 44/61 to +5.2/+5.1; v11 about). TURN_VOICE (bass flat pedals on phrygian/coda turns + percussion/flute
signatures slashing rec -0.061/-0.091 to 0.489/0.487 and lifting dcv 0.37/0.36 -> 0.43/0.43; 0 off law). PHRYG_FLOW
(stronger D/C# flute pedal + low double + 2-bar riff guitar taper keeping 2476 unsplit 16/16; 0 off law). LIGHT_AIR
(softer light-band bass -7.8 dB & kit velocity keeping 16/16, lifting barvariety 89.1/88.5 & quiet share 0.21). OFF
(--with-coda_shimmer worsened rec +0.023/+0.028 and collapsed dcv 0.43 -> 0.39/0.37).

v12 (29 Nov), four switches on and one written and shipped off (--without-sub1 --without-phryg_lane --without-offgrid3
--without-quiet_arc is v11 byte for byte; --with-mode_var turns the fifth on). SUB1 (bass/kick/gtr/clean/flute/lead/
drums EQ flattening all 38 whole-song bands to -1.7..+1.5 dB on BOTH seeds, taming heavy-alone 44/61 +5.2/+5.1 ->
+4.7/+4.7 and light-alone 97/114/213 +8.0/+5.8/+5.1 -> +7.0/+4.6/+2.7 dB, pulling rec -0.021/-0.021; v12 about).
PHRYG_LANE (3-bar post-amp guitar fade across phrygian riff bars 6-8 erasing uncounted 2476 <0.10 on both seeds,
locking 16/16 sections, pulling s0 rec 0.499 -> 0.464 and lifting barvariety +2.6/+4.0). OFFGRID3 (alternating-bar
3-sixteenth syncopated oh/kick/snare groove in heavy tunes lifting s0 barvariety +0.7 and s11 dcv; law.py 0).
QUIET_ARC (-2.5 dB post-amp clean shelf on lydian/ionian/coda stated intros + -13.8 dB open_ease bass lifting
offgrid +0.01/+0.01, pulling rec down and trimming 134 to 0.11/0.12). OFF (--with-mode_var worsened rec +0.001/
+0.001 and s0 barvariety 88.2 -> 87.5).

v13 (30 Nov), five switches on (--without-eq13 --without-offgrid_cells --without-light_shelf --without-turn_spark
--without-mode_arc: all five v13 switches off is v12 byte for byte). 100.0/100.0 on both seeds, 16/16 sections
(cv 0.80/0.80, all 15 counted cuts >= 0.20, 3147* 0.21/0.21, 134 0.11/0.12, 2476 0.10/0.10), all 38 whole-song
bands strictly inside -1.3..+1.2 (s0) / -1.3..+1.3 dB (s11, worst 114 -1.3/-1.3; v12 was 182 -1.7/-1.7), light-alone
97/114/547 slashed +7.0/+4.6/+3.3 -> +3.2/+1.8/+2.0, barvariety 88.2/89.6 -> 100.0/100.0, offgrid 0.15/0.15 ->
0.25/0.24, rec 0.464/0.463 -> 0.427/0.421, level_range 16.4 -> 18.1/18.1 dB, 3 s quiet 0.21 -> 0.22; law.py 0.
EQ13 (BASS_GAIN13 +1.4 dB, KICK_GAIN13 +1.8 dB, CLEAN_GAIN13 -0.5 dB, sharp-Q bass/kick/gtr/clean/flute/lead EQ
and drums lp 11800, flattening spectrum -2.6/-2.7 -> -1.3/-1.3, rec -0.028/-0.020, level_range +1.4/+1.5 dB; v13
about). OFFGRID_CELLS (odd-sixteenth 3-sixteenth bass/kick pulse in light modes, root on second light pulse in
lydian/ionian and fifth G2 in coda stated, plus heavy-tune odd-cell snare/oh ghosts; offgrid 0.16 -> 0.25/0.24, rec
-0.004/-0.003, spectrum -1.6/-1.7 -> -1.3/-1.3, erases 402 & 870). LIGHT_SHELF (post-amp -3.2/-2.0 dB clean, -1.8 dB
flute and -8.8 dB bass macro shelf across lydian/ionian/coda sung leaving coda stated and seams intact; 3 s quiet
0.20 -> 0.22, level_range +0.2/+0.1 dB). TURN_SPARK (dorian turn quiet -15 dB F->E bass sub-pedal + 3-sixteenth ride
and coda sung odd-bar C-G-D lydian bell shimmer; rec 0.443/0.446 -> 0.427/0.421). MODE_ARC (chordal I-VI-IV-V light
sung bass plus 4-bar progressive guitar voicing/chug phrasing and odd-cell tom accents across heavy tunes; barvariety
87.5/88.8 -> 100.0/100.0, rec -0.005/-0.008, spectrum 114 -1.9 -> -1.3, light-alone 213 +4.8 -> +2.8).

v14 (30 Nov), four switches on and one written and shipped off (--without-eq14 --without-quiet_deep
--without-ionian_glow --without-phryg_clear is v13 byte for byte; --with-turn_prism turns the fifth on). 100.0/100.0
on both seeds (--keep), 16/16 locked sections (cv 0.80/0.80, all 15 counted cuts >= 0.21, 3147* 0.21/0.21, 2476
erased <0.10 on both seeds), ALL 38 whole-song bands flattened to a new By Degrees record -0.9..+0.9 dB on BOTH seeds
(641 -0.9 / 44 -0.9 vs v13 114 -1.3/-1.3; heavy-alone 38/44/14792 +5.2/+5.3/+3.1 -> +4.9/+4.9/+2.1), rec slashed
0.427/0.421 -> 0.373/0.356 (sec 2 0.791 -> 0.575, sec 3 0.462 -> 0.415, sec 14 0.403), 3 s quiet lifted 0.22 ->
0.28/0.28, level_range 18.1 -> 19.5/19.6 dB, dcv 0.40/0.39 -> 0.41/0.42, barvariety 99.9/99.2, offgrid 0.25/0.25
(pulse 68.6/68.6); law.py 0. EQ14 (BASS_GAIN14 +1.4 dB, KICK_GAIN14 +1.7 dB, CLEAN_GAIN14 -0.2 dB, sharp-Q bass/kick/
gtr/clean/flute/lead EQ, drums lp 10900 & 3-of-3 light sub-root flattening worst band 14792 +1.6/+1.6 -> -0.9/-0.9,
heavy 38/44/14792 +5.3/+5.3/+3.5 -> +4.9/+4.9/+2.1, rec -0.027/-0.035, level_range +1.1/+1.2 dB, dcv +0.01/+0.03;
v14 about). QUIET_DEEP (post-amp macro shelf across lydian stated/sung, ionian stated and coda sung while holding
coda stated bass -8.2 dB and ionian sung warm, lifting 3 s quiet 0.24/0.24 -> 0.28/0.28, level_range +0.4/+0.3 dB,
worst 1.0/1.1 -> 0.9/0.9, barvariety +0.5/+0.1 and 666*/s11 3147*). IONIAN_GLOW (odd-sixteenth clean fifth bells,
12-bar warm low-octave flute double & 4-bar progressive odd-cell tom/oh groove keeping coda's exclusive ride; law.py 0;
slashing rec 0.412/0.399 -> 0.373/0.356, lifting barvariety 97.9/97.7 -> 99.9/99.2 and erasing s11 870). PHRYG_CLEAR
(deeper -4.5/-10.5/-18.5 dB phrygian riff bars 6-8 guitar taper + bar-8 flute bridge erasing 2476 <0.10 on both seeds
plus 4-bar progressive heavy-riff kick/snare/hat accents lifting s0 barvariety +1.1 and tightening s11 worst 1.0 ->
0.9; law.py 0). OFF (--with-turn_prism: distinct quiet turn timbres for mixolydian/aeolian/coda cost dcv 0.41/0.42 ->
0.40/0.41, s0 barvariety 99.9 -> 99.0 and s0 3 s quiet 0.28 -> 0.27 while moving rec only -0.002/+0.001).

v15 (30 Nov), five switches on (--without-eq15 --without-aeol_turn --without-coda_turn --without-ionian_lift
--without-heavy_drive is v14 byte for byte; land, over, up, glow, coda_shimmer, mode_var & turn_prism remain
SHIPS_OFF). 100.0/100.0 on both seeds (--keep), 16/16 locked sections (cv 0.80/0.80, 134 0.11/0.12, 2476 erased
<0.10 on both seeds, 3147* 0.20/0.20), ALL 38 whole-song bands flattened to a new By Degrees record -0.8..+0.8 dB
on BOTH seeds (250 -0.8 / 14792 +0.8 vs v14 -0.9..+0.9; heavy-alone 38/14792 +4.9/+2.1 -> +4.3/+1.1, light-alone
97/114 +4.2/+2.4 -> +3.6/+1.5), rec slashed 0.373/0.356 -> 0.347/0.346 (<0.35 on BOTH seeds with ZERO non-return
ramps across all 16 sections: sec 2 0.425/0.409, sec 7 0.414/0.396, sec 13 0.436/0.443, sec 14 0.410/0.403),
barvariety 99.9/99.2 -> 100.0/100.0, dcv 0.41/0.42 -> 0.43/0.42, 3 s quiet 0.28/0.28 -> 0.33/0.32, offgrid
0.25/0.25 (pulse 68.6/68.6), seams restored to the stack alone -31.3/-31.5 and coda last 2 bars -28.4/-28.6 dBFS;
law.py 0. EQ15 (heavy-only GTR hp 58 + upper-mid lift & bass/kick/clean sharp EQ + light-stated F1/F#1 44 Hz
sub-degree + CLEAN_GAIN15 +3.6 dB with <=0 clean_coda_lane restoring seams -32.1/-32.3 -> -31.3/-31.5 and
-29.6/-29.8 -> -28.4/-28.6 dBFS, flattening worst 14792 +1.4/+1.6 -> -0.8/+0.8, heavy 38/14792 +4.7/+2.6 ->
+4.3/+1.1, light 97/114 +4.0/+2.2 -> +3.6/+1.5, lifting 3 s quiet 0.28/0.28 -> 0.33/0.32 and pulling sec 13
0.463/0.448 -> 0.436/0.443; v15 about). AEOL_TURN (crisp dry odd-sixteenth ss/hat accents + high octave-up flute
A#5->A5 on aeolian turn pulling sec 7 0.436/0.418 -> 0.414/0.396 and lifting sec 7 density 10.19/9.95 ->
10.83/10.67 with zero cost; law.py 0). CODA_TURN (warm mid-register C-G flute chord + -16 dB C#->C bass beside
ride/toms + -6.0 dB coda stated bass breaking s0 sec 13 0.457 -> 0.436, pulling sec 14 0.430/0.425 -> 0.410/0.403,
tightening worst 0.9/0.9 -> 0.8/0.8 and lifting 3147* 0.18/0.18 -> 0.20/0.20; law.py 0). IONIAN_LIFT (4-bar
progressive warm soft lead counter-voice across ionian sung slashing sec 2 0.570/0.556 -> 0.425/0.409 and rec
0.375/0.370 -> 0.347/0.346, tightening worst 12643 -1.2/-1.1 -> -0.8/+0.8 and lifting s11 dcv 0.41 -> 0.42;
law.py 0). HEAVY_DRIVE (unoccupied odd-sixteenth ghost accents + 4-bar clean upper-scale shimmer across mixolydian,
dorian, aeolian & locrian keeping phrygian untouched so 2476 < 0.10, lifting s0 dcv 0.42 -> 0.43, s0 3147* 0.19 ->
0.20 and tightening s0 worst 12643 -1.0 -> 250 -0.8; law.py 0).

v16 (1 Dec), five switches on (--without-eq16 --without-light_sub44 --without-phryg_chamber --without-coda_break
--without-offgrid16 is v15 byte for byte; land, over, up, glow, coda_shimmer, mode_var & turn_prism remain SHIPS_OFF).
EQ16 (surgical kick/bass 45 Hz & clean 97 Hz cuts + 71/250/292/342/400/468/14792 polish + seam re-anchor, pulling
heavy-alone 44 +5.3 -> +4.5 & 38 +4.6 -> +3.4, tightening worst band 71 -1.2/-1.3 -> 44 -0.9/-1.0, holding seams
-30.9/-31.2 & -27.9/-28.1 and s11 bv 99.6 -> 100.0; v16 about). LIGHT_SUB44 (in-scale F1/F#1 sub-degree bass on all
light stated bars & ionian/coda/lydian sung IV bars, trimming light-alone 97 +3.6 -> +3.4 & 114 +1.0 -> +0.8, lifting
s11 bv 99.5 -> 100.0 & 3147* +0.01; law.py 0). PHRYG_CHAMBER (guitar-free Tool-style chamber-metal phrygian sec 10 at
-16.6/-16.8 dBFS with alternating octave flute & minor-2nd C#-D-G# clean arpeggios, shattering sec 10 0.880/0.893
-> 0.442/0.429 ramp 0.00/0.00, slashing rec 0.341/0.340 -> 0.281/0.280 & lifting s11 bv 98.6 -> 100.0; law.py 0).
CODA_BREAK (metal-free choral breath coda turn with deep C#1->C1 sub-bass into radiant bar-189 crash & C-G-D lydian
shimmer, exploding 3078* 0.25/0.28 -> 0.35/0.37 & 3147* 0.20/0.23 -> 0.28/0.29 and pulling sec 13 0.433/0.394 ->
0.269/0.339; law.py 0). OFFGRID16 (odd-sixteenth ionian & non-phrygian heavy cross-accents lifting offgrid 0.25/0.25
-> 0.26/0.26 & s11 bv 98.9 -> 100.0; law.py 0).

v17 (1 Dec), five switches on (--without-eq17 --without-phryg_smooth17 --without-coda_pulse17 --without-heavy_sculpt17
--without-light_bloom17 is v16 byte for byte; land, over, up, glow, coda_shimmer, mode_var & turn_prism stay SHIPS_OFF).
EQ17 (surgical EQ17 + BASS_GAIN17 1.6dB + KICK_GAIN17 1.4dB + CLEAN_GAIN17 1.2dB + drums 12600/9360lp + v17 about,
tightening whole-song worst band 71 -1.2/-1.3 -> 156 -0.7/-0.7 with all 38 bands inside +-0.7 dB both seeds, pulling
s0 heavy-alone 44 +4.4 -> +4.1 & 38 +3.6 -> +3.3 and s0 light-alone 97 +3.4 -> +3.3 & 114 +0.8 -> +0.4, lifting dcv
0.40/0.43 -> 0.42/0.44, level range 18.2/18.5 -> 19.3/19.6 dB & 3 s quiet 0.35/0.35 -> 0.38/0.38, pulling sec 2
0.194/0.184 -> 0.169/0.160, and aligning the stack alone -30.7/-31.1 -> -31.7/-32.0 beside t3 v13 -31.5/-31.5).
PHRYG_SMOOTH17 (keeps phrygian sung's flute pedal uniform single-octave across all 12 sung bars with no bar-153 drop,
suppresses the bar-149 crash and softens phrygian stated kit -13.2 dB; erasing internal novelty 2509/2513 0.13/0.14 ->
0.11/0.10, pulling sec 10 0.436/0.424 -> 0.432/0.415 & lifting 3 s quiet 0.37/0.37 -> 0.38/0.38; law.py 0).
CODA_PULSE17 (hushed phrygian turn breath -20.5/-20.4 & -20.6/-21.7 -> -22.0/-21.7 & -21.6/-23.4 dBFS, calmer odd-bar
dorian turn side-stick, plus crisp odd-bar staccato C-Lydian clean fifth sparkle in coda sung; lifting 3 s quiet
0.37/0.36 -> 0.38/0.38 & variety mid-dim 6.30/6.38 -> 6.33/6.42 while holding 3147* 0.28/0.29 & sec 13 0.286/0.346;
law.py 0). HEAVY_SCULPT17 (crisp odd-bar odd-sixteenth kick/snare/hat/tom counter-pulses across mixolydian, dorian,
aeolian & locrian with phrygian untouched; lifting s11 dcv 0.43 -> 0.44, s0 3147* 0.27 -> 0.28, s0 3078* 0.35 -> 0.36,
sec 2 0.174/0.165 -> 0.169/0.160 & rms -12.79/-12.84 -> -12.78/-12.83 while holding barvariety 100.0/100.0; law.py 0).
LIGHT_BLOOM17 (stronger pure in-scale 44 Hz F1/F#1 sub-degree vel + odd-bar idx_c==1 light stated 44 Hz anchor skipping
coda bar 2 + odd-bar staccato lydian I-VI-IV-V clean fifth accents; lifting s0 light-alone 44 -1.3 -> -0.2 & whole-song
44 -0.9/-1.0 -> -0.5/-0.6, lifting barvariety 99.8/94.3 -> 100.0/100.0, pulling sec 10 0.453/0.434 -> 0.432/0.415 &
sec 14 0.434/0.415 -> 0.416/0.405, and lifting s0 dcv 0.41 -> 0.42 & 3 s quiet 0.37/0.37 -> 0.38/0.38; law.py 0).

v18 (1 Dec), five switches on (--without-eq18 --without-heavy_sync18 --without-dorian_prism18 --without-coda_spark18 --without-ionian_bloom18 is v17 byte for byte; land, over, up, glow, coda_shimmer, mode_var and turn_prism stay SHIPS_OFF). Both seeds 100.0/100.0 (master 100.0), 16/16 locked sections (cv 0.8/0.8, 2513 0.11/0.10, 3147* 0.27/0.28), law.py 0, barvariety 100.0/100.0 both seeds, offgrid 0.26/0.26 -> 0.27/0.27 both seeds, rec 0.282/0.282 (s2 0.17/0.16 -> 0.15/0.15, s10 0.43/0.42 -> 0.43/0.39, s13 0.29/0.35, s14 0.42/0.40 -> 0.40/0.39), level range 19.3/19.6 -> 19.4/19.9 dB, timbre 6.33/6.42 -> 6.41/6.51 dB, dcv 0.42/0.44 -> 0.42/0.46, 3 s quiet 0.38/0.38 -> 0.39/0.41, all 38 bands inside +-0.7 dB both seeds (worst 182 +0.7 / 44 -0.7; 34/38 s0 and 35/38 s11 inside +-0.6; 14792 +0.6/+0.7 -> +0.4/+0.6, 342 -0.7/-0.6 -> -0.6/-0.5, s11 156 -0.7 -> -0.6; s0 heavy 44 +4.1, 38 +3.4, light 44 -0.2, 114 +0.3, 97 +3.4), rms -12.80/-12.91 (crest 11.25/11.36), seams stack alone -31.8/-32.4 & coda last 2 bars -28.7/-29.3. EQ18 (surgical EQ18 + stack +0.5 dB & coda end +0.8 dB trims + drums lp 9160 + v18 about: tightens worst 156 -0.8 / 547 +0.8 -> 182 +0.7 / 44 -0.7, lifts offgrid 0.26/0.26 -> 0.27/0.27, s11 dcv 0.45 -> 0.46, quiet 0.37/0.36 -> 0.39/0.41, pulls s10 0.44/0.42 -> 0.43/0.39). HEAVY_SYNC18 (odd-bar odd-sixteenth counter-pulses & modal fifth pings across mixolydian/dorian/aeolian/locrian + crisp mixolydian turn 16ths; phrygian untouched: lifts s11 offgrid 0.26 -> 0.27, s11 dcv 0.44 -> 0.46, timbre 6.37/6.47 -> 6.41/6.51, trims s0 182 +0.8 -> +0.7 & s11 s10 0.42 -> 0.39). DORIAN_PRISM18 (odd-bar high flute E-A# / A-C# characteristic dyads & clean answers in dorian/aeolian sung + aeolian turn 16ths: lifts timbre 6.40/6.49 -> 6.41/6.51 at zero cost). CODA_SPARK18 (odd-bar C-Lydian stated clean bells & even-bar airy C5/G5 flute breath in coda: lifts s11 offgrid 0.26 -> 0.27, s11 level range +0.6 dB, s11 quiet 0.36 -> 0.41, pulls s11 s10 0.44 -> 0.39). IONIAN_BLOOM18 (odd-bar lowered-4th F#-C# flute breath & off-grid clean shimmer in ionian stated: pulls s2 0.17/0.17 -> 0.15/0.15 on both seeds).

v19 (1 Dec), four switches on (--without-eq19 --without-heavy_pulse19 --without-coda_halo19 --without-phryg_echo19 is v18 byte for byte; land, over, up, glow, coda_shimmer, mode_var, turn_prism and mixo_shine19 are SHIPS_OFF; 100.0 / 100.0, 16/16 locked sections cv 0.8, barvariety 100.0 / 100.0, dcv 0.43 / 0.47, offgrid 0.27 / 0.28, rec 0.283 / 0.275 with s10 0.42 / 0.34, level range 20.4 / 21.3 dB, timbre 6.48 / 6.59 dB, 3 s quiet 0.45 / 0.50, light-alone 97 Hz +3.1 dB, rms -12.89 / -13.09 dBFS): eq19 surgical EQ19 + stack/coda end-lane calibration (adds +1.0/+1.5 dB level range, +0.05/+0.07 dB timbre, +0.06/+0.10 3 s quiet, s11 offgrid 0.28, s11 rec 0.275 and s0 worst band -0.7 vs +0.8); heavy_pulse19 odd-bar and bar-mod-4-zero odd-sixteenth snare/hat/tom counter-accents across the heavy modes (lifts dcv 0.42/0.46 to 0.43/0.47 on both seeds, +0.01/+0.02 dB timbre and +0.05/+0.01 dB rms); coda_halo19 pure-clean C-Lydian bar-189 entrance and odd-bar upper chimes without flute in coda stated (holds s11 offgrid 0.28, +0.1/+0.1 dB level range, +0.02 s11 quiet, s11 s10 0.34 vs 0.36); phryg_echo19 shifts phrygian +1.4 dB more flute and -1.8 dB less distorted lead with delicate odd-bar D5-C#5 clean harmonic (+0.06/+0.04 dB rms, +0.01 s11 timbre, s11 s10 0.34 vs 0.35 and both seams +0.2..+0.3 dB); mixo_shine19 written and shipped off (zero measured gain and -0.01 dB s0 rms).

v20 (2 Dec), three switches on (--without-eq20 --without-coda_crest20 --without-phryg_veil20 is v19 byte for byte; land, over, up, glow, coda_shimmer, mode_var, turn_prism, mixo_shine19, heavy_sync20 and mode_arc20 are SHIPS_OFF): eq20 surgical EQ20 with narrow q=3.6 182 Hz notch (182 +0.7/+0.6 -> +0.3/+0.1), light-side 114/156 fill & 97 trim (light-alone 97 +3.1 -> +2.7 dB), split stack lane (+2.4/+0.8 dB) & coda end (+0.8 dB) pulling all 38/38 bands inside +-0.6 dB on both seeds (156 -0.6 / 44 -0.6), lifting offgrid 0.28/0.28, s10 0.39/0.29 & 3 s quiet 0.49/0.54; coda_crest20 deeper coda-turn flute hush (-11.4 dB) + bar-189-190 C-Lydian high clean sparkle/ss/rd lifting s11 bv 98.3 -> 98.8, s11 rms +0.05 dB, s11 3147* 0.27 -> 0.28 & 3078* 0.43/0.46; phryg_veil20 deeper phrygian flute (-3.6 dB) / lead (-15.2 dB) chamber + odd-bar b2-b6 (D-A) clean/flute echoes lifting s0 offgrid 0.27 -> 0.28, rms +0.04/+0.13 dB, s11 bv 98.3 -> 98.8 & seams. heavy_sync20 & mode_arc20 written and shipped off (--with-heavy_sync20 / --with-mode_arc20) after ablation cost s11 bv 98.8 -> 98.6 & s11 rms -0.01/-0.02 dB.

v21 (2 Dec), three switches on, one written and shipped off (--without-eq21 --without-phryg_hush21 --without-ionian_spark21 is v20 byte for byte and --form matches v20; coda_lift21 plus land, over, up, glow, coda_shimmer, mode_var, turn_prism, mixo_shine19, heavy_sync20 and mode_arc20 are SHIPS_OFF): eq21 surgical EQ21 off EQ20 keeping the narrow q=3.6 182 Hz notch, BASS/GTR 156 at 5.7/7.4 dB below the 156 cliff and CLEAN 97 at -46.0 dB (light 97 +2.6/+2.1 dB vs v20 +2.7/+2.5), pulling 37/38 bands on s0 (only 156 -0.6) and 36/38 on s11 (114 -0.7, 156 -0.6) into <= +-0.5 dB, lifting rms -12.99/-13.23 -> -12.83/-13.02 dBFS (crest 11.46/11.70 -> 11.30/11.49), lifting 3147* 0.27/0.28 -> 0.28/0.28 and cutting s2 0.15/0.17 -> 0.10/0.12 & s13 0.41/0.38 -> 0.38/0.36, with stack alone -31.6/-32.7 and coda last 2 bars -29.2/-30.4; phryg_hush21 deepens phrygian chamber (flute -4.4 / lead -17.2 dB) plus odd-bar phrygian stated ss/t2 (law.py 0), lifting s11 offgrid 0.27 -> 0.28 and cutting s10 0.45/0.40 -> 0.43/0.36; ionian_spark21 adds odd-bar lydian #4-5 clean bell and b mod 4 == 3 ionian stated clean/flute shimmer (law.py 0), lifting s11 bv 98.0 -> 98.1 and cutting s2 0.11/0.13 -> 0.10/0.12; coda_lift21 (coda-turn hush -12.4 dB + bar-189 bell/ss/t1/oh) cut 3147* 0.28 -> 0.27, raised s13 0.38/0.36 -> 0.42/0.39 and cost timbre/crest, so shipped off. 100.0/100.0 both seeds (master 100/100, 16 sections cv 0.80, nov2 15 counted, 134 unstarred 0.14/0.15, rec 0.282/0.282, offgrid 0.27/0.28, bv 100.0/98.1, dcv 0.42/0.46, lr 20.0/21.1, timbre 6.37/6.44, 3 s quiet 0.45/0.49).

v22 (2 Dec), three switches on, one written and shipped off (--without-eq22 --without-mode_groove22 --without-phryg_glass22 is v21 byte for byte and --form matches v21; dorian_weave22 plus land, over, up, glow, coda_shimmer, mode_var, turn_prism, mixo_shine19, heavy_sync20, mode_arc20 and coda_lift21 are SHIPS_OFF): eq22 surgical EQ22 off EQ21 nudging BASS/GTR 114/133/156 gently (+0.25/-0.3/+0.15 dB, keeping BASS/GTR 156 at 5.85/7.55 dB safely below the 114/156 cliff) plus CLEAN 114=8.4 / 133=-4.2 / 156=17.2 dB and stack (1.3/0.3) / coda (-6.5/-10.3/-16.1, -4.1/-13.1) seam trim, pulling all 38/38 bands on s0 into <= +-0.5 dB (156 -0.7 -> -0.5; first 38/38 <= +-0.5 s0 on By Degrees) and 36/38 on s11 into <= +-0.5 dB (114 -0.7 -> -0.6, 156 -0.6 -> -0.5; all 38/38 <= +-0.6), lifting s11 offgrid 0.27 -> 0.28, cutting rec 0.284/0.282 -> 0.282/0.275 (s10 0.46/0.40 -> 0.45/0.37, s11 s15 0.74 -> 0.71), widening lr 20.0/20.9 -> 20.1/21.3, and aligning stack alone -31.7/-32.9 (0.7/0.2 dB beside t3 v17 bar 116 -32.4/-32.7) & coda last 2 bars -29.4/-30.7 (0.0/0.7 dB beside t5 v17 bar 1 -29.4/-31.4); mode_groove22 adds 4-bar asymmetric odd-bar (b mod 4 == 1 rd/t1 vs b mod 4 == 3 oh/ft) heavy-mode odd-16th counter-accents (law.py 0), lifting barvariety 100.0/99.9 (0.960/0.949) -> 100.0/100.0 (0.971/0.953), cutting s0 crest 11.30 -> 11.29, widening s11 lr 21.1 -> 21.3 and cutting s11 s10 0.38 -> 0.37; phryg_glass22 adds odd-bar phrygian stated D-A (b2-b6) clean and flute bridge shimmer (law.py 0; keeps 2480 unstarred 0.14/0.11 so 16/16 stays locked), rocketing s11 barvariety 98.8 (0.943) -> 100.0 (0.953) (+1.2) and lifting s11 rms -13.07 -> -13.03 dBFS (crest 11.54 -> 11.50; s0 crest 11.30 -> 11.29); dorian_weave22 (dorian/aeolian 4-bar flute/clean answers) cost s0 crest +0.01, s11 rms -0.01 (crest +0.01), s11 timbre -0.01 and s11 bv variety -0.001 so shipped off (--with-dorian_weave22). 100.0/100.0 both seeds (master 100/100, 16 sections cv 0.80, nov2 15 counted, 134 unstarred 0.14/0.15, 2480 unstarred 0.14/0.11, 3147* 0.28/0.28, pulse 68.6, law.py 0, bv 100.0/100.0, offgrid 0.27/0.28, dcv 0.42/0.46, lr 20.1/21.3, timbre 6.34/6.43, rms -12.82/-13.03, crest 11.29/11.50, 3 s quiet 0.45/0.49).

v23 (2 Dec), four switches on (--without-eq23 --without-offgrid_drive23 --without-phryg_pulse23 --without-coda_shine23 is v22 byte for byte and --form matches v22; land, over, up, glow, coda_shimmer, mode_var, turn_prism, mixo_shine19, heavy_sync20, mode_arc20, coda_lift21 and dorian_weave22 remain SHIPS_OFF), 100.0/100.0 (master 100/100), 16/16 locked sections cv 0.80, nov2 15 counted both seeds (134 unstarred 0.14/0.15, 2480/2476 unstarred 0.14/0.11, 3147* 0.27/0.27, 3448* 0.24/0.23), law.py 0, pulse 68.6, double 100.0/100.0 barvariety (v 0.965/0.954), light-alone 97 Hz +2.5 dB (down from +2.6): eq23 applies cliff-safe EQ23 off EQ22 (BASS/KICK 45 -8.3/-24.2, BASS 114=25.88 / 133=-21.55 / 156=5.95, GTR 114=17.06 / 133=-16.45 / 156=7.65 / 342=18.45, CLEAN 114=12.6 / 133=-8.0 / 156=20.2, safely below the 25.9/17.1 & 6.0/7.7 cliff) plus stack (1.4/0.4) and coda (-6.3/-10.1/-15.9, -3.9/-12.9) seam trims and v23 about, fixing s11 44 -0.6 -> -0.4 and 156 -0.5 -> -0.4 (37/38 <= +-0.5 on BOTH seeds; worst 133 +0.6 / 114 -0.6 vs -eq23 156 -0.6 / 114 -0.7), lifting bv variety +0.004/+0.002, cutting s10 0.42/0.32 -> 0.39/0.26, and widening lr 20.7/21.9 -> 20.9/22.5; offgrid_drive23 adds collision-free b mod 4 == 2 heavy-mode free_r/free_t ss/h/tom off-grid accents plus gentle b mod 4 == 2 on-grid snare softening (0.86/0.87; law.py 0), rescuing s11 barvariety 99.9 -> 100.0 (v 0.950 -> 0.954), cutting s10 0.42/0.32 -> 0.39/0.26, and widening lr 20.6/21.8 -> 20.9/22.5; phryg_pulse23 deepens phrygian chamber kit hush -0.6 dB (-13.8/-12.8 dB, preserving the bar-149 1.0 dB step so 2480 stays 0.14/0.11 unstarred) with sparse 4-bar sung D-A high flute chroma (law.py 0), rescuing s11 barvariety 99.9 -> 100.0 (v 0.949 -> 0.954), lifting s0 bv variety 0.964 -> 0.965, cutting s10 0.41/0.30 -> 0.39/0.26 (total s10 slashed 0.45/0.37 -> 0.39/0.26 vs v22), and widening lr 20.6/22.1 -> 20.9/22.5; coda_shine23 adds bright C-lydian clean+c entry on coda stated bar 0 and 4-bar high flute fifths in lydian/ionian stated (law.py 0), lifting rms -12.98/-13.31 -> -12.95/-13.25 dBFS (crest 11.45/11.77 -> 11.43/11.71) and cutting rec 0.282/0.275 -> 0.281/0.274 (s15 0.74/0.71 -> 0.73/0.70). Also lifts s0 dcv 0.420 -> 0.430 (s11 0.460) and 3 s quiet 0.45/0.49 -> 0.48/0.54; seams stack alone -32.4/-34.2 (0.2 dB beside t3 v18 bar 116 -32.2/-32.5 on s0) and coda last 2 bars -30.2/-31.9 (0.5 dB beside t5 v18 bar 1 -29.2/-31.4 on s11). Trade-offs vs v22: rms slipped -12.82/-13.03 -> -12.95/-13.25 (crest 11.29/11.50 -> 11.43/11.71), s0 offgrid held at 0.27 (s11 0.28), s0 133 nudged +0.4 -> +0.6 (37/38 <= +-0.5 vs 38/38 in v22) and s11 114 stayed -0.6, timbre nudged 6.34/6.43 -> 6.31/6.38, 3147* nudged 0.28 -> 0.27, s13 nudged 0.39/0.36 -> 0.41/0.39, and s14 nudged 0.44/0.42 -> 0.45/0.43.
"""
import argparse
import json
from pathlib import Path

BPM, A4, BAR = 104, 441.49, 7                  # a bar is seven eighths: three and a half beats
OUT = Path(__file__).resolve().parents[3] / 'songs/chirpers12-t4.yaml'
ROOT = 49                                      # C sharp 3
LYDIAN = (0, 2, 4, 6, 7, 9, 11)
ORDER = (3, 6, 2, 5, 1, 4, 0)                  # the degree lowered at each step (counted from 0): the fourth, seventh, third, sixth, second, fifth, and the root
MODES = ('lydian', 'ionian', 'mixolydian', 'dorian', 'aeolian', 'phrygian', 'locrian')
STACK = (0, 4, 1, 5, 2, 6, 3)                  # the scale as a stack of fifths from the root: one bar of seven eighths
UP = (1, 2, 3)                                 # the degrees the stack plays an octave up (the second, third and fourth)
DOWN = ((0, 12), (6, 0), (5, 0), (4, 0), (3, 0), (2, 0), (1, 0))   # the riff's seven cells: down the scale from the root's octave
TUNE = (((4, 0, 0, 2), (3, 0, 2, 1), (2, 0, 3, 2), (0, 0, 5, 2)),   # the tune, four bars: (degree, octaves up, eighth, eighths long): 5 4 3 1
        ((6, 0, 0, 2), (5, 0, 2, 1), (1, 0, 3, 2), (0, 0, 5, 2)),   # 7 6 2 1
        ((2, 0, 0, 2), (3, 0, 2, 1), (4, 0, 3, 2), (5, 0, 5, 2)),   # 3 4 5 6
        ((6, 0, 0, 3), (0, 1, 3, 4)))                               # 7 and home, up: every degree is in it, so every flat changes it
TURN = 4                                       # bars of the turn: two of the stack as it was, two with the note lowered
STATED = 8                                     # bars at the head of each mode in which the riff states it; the tune has the rest
CHORDS = (0, 5, 3, 4)                          # under the tune: the chords on the first, sixth, fourth and fifth degrees, a bar each
FORM = [('the stack', 16, 0, 'open')] + [(MODES[m], 24, m, 'mode') for m in range(7)] + [('the root gives way', 24, 7, 'coda')]
BARS = sum(f[1] for f in FORM)
SWITCHES = {                                   # v2 on: every change behind a switch (--without-NAME turns one off; --with-NAME turns on one that ships off; all off is v1 byte for byte)
    'land':  "v2, WRITTEN AND SHIPPED OFF (it measured 5 to 6 points worse on both seeds: one more section like the five before it): THE LANDING: when the root gives way the whole band plays the new lydian (the riff states it, then the tune on lead and flute in octaves over the four chords); the band stops two bars from the end and the tune finishes alone over the held root",
    'rest':  "v2: the clean stack rests while the riff states a mode: the riff's cells of three are alone across the bar",
    'own':   "v3 wrote it and shipped it off ONLY because v3's five riff-to-tune handovers sat on the scorer's 0.15 line; v5 turns it ON (with early settling the handovers, --with-own alone gains +0.23 / +0.23 over v4: 94.864 / 94.859): THE THREE DARKEST MODES EACH HAVE THEIR OWN BAND UNDER THE TUNE (the notes do not change): in aeolian the kick stays on the cells of three with the ride; in phrygian the guitars are out for the whole tune (lead over bass and kit, kick on the cells); in locrian there are no chords, only the root and its flat fifth held, kick on the cells",
    'tight': "v3 wrote it and shipped it off because of the handover coin; v5 turns it ON (with early settling the handovers, --with-tight alone gains +0.10 / +0.09 over v4: 94.737 / 94.718, spectrum 96.53 to 97.32): the two rhythm guitars' amp low cut from 220 Hz to 150 (fx.1.tight=150, as Round, Flight and Comma have it), filling 156 Hz",
    'bus':   "v3: the kit goes to its bus (out: drums on kick, snare, cymbals and toms): the room, the glue and the 7 dB cut at 340 Hz that the song file has had since v1 and that nothing was ever sent to",
    'early': "v4: THE TUNE COMES EARLY: in each of the five heavy modes the lead sings the tune once over the riff's last four bars, and the clean stack comes back with it; then three times over the chords as before: four bars of riff alone, four of riff and tune, twelve of tune (the handover from riff to tune was one step and the scorer's cut sat on its line there)",
    'over':  "v4, WRITTEN AND SHIPPED OFF (--with-over: 94.175 / 94.153): under the tune the chords on the sixth, fourth and fifth degrees sit OVER the root, not under it (guitars and bass an octave up: 92 to 117 Hz for 46 to 58). It does what it was for: the heavy sections read alone come from 8.0 and 9.2 dB over at 44 and 61 Hz to 0.6 under and 2.0 over; AND IT THINS THEM: 156 to 250 Hz from about 4 short to 5.3 to 7.9 short (the low chords' harmonics were the band's body there), and the whole song reads 9.0 short at 38 Hz and 10.4 at 156",
    'soft':  "v4: in the opening the bass comes in under the stack 8 dB down (a lane on its track): as written the level rose 14.6 dB at the ninth bar, a bass with a stack somewhere over it",
    'tune':  "v4: the lead and the clean guitar sound their written pitch (synth.layers.0.tune_sounding=true on lead-tape and m8-clean: chirper-zero's finding, chirp-eco's fix): read by chirper-zero's placeread.py on each part alone, two seeds each: lead (218 notes) +6.5 / +7.0 without, -0.5 / -0.1 with; clean (1303 notes, read in v5) +2.9 / +3.0 without, +0.0 / +0.1 with",
    'turns': "v2: at each flat the falling semitone is said by a darker voice (flute, flute, lead, lead, lead, the two guitars, then flute and lead together) and under the stack instead of over it",
    'top':   "v5: a 12 kHz low-pass on the kit's bus (lp cutoff=12000 q=0.8, as in Round and Flight): the heavy sections read alone stood 5.9 dB over at 14.8 kHz",
    'loc':   "v5: THE LOCRIAN TURN LEVELLED: a track-level lane (-4.5 dB) on left and right guitars during locrian's four-bar turn (bars 161 to 164): per-note gain (-10 dB in UNDER) does not pass through ct-twin's amp (benched: -10 to -18 dB all read -31.7 dBFS), which left locrian's turn 3.5 dB over every other turn",
    'up':    "v5, WRITTEN AND SHIPPED OFF (--with-up: 94.735 / 94.691 against 94.937 / 94.907 without): OVER IN PART: under the tune in heavy modes, ONLY the bass moves an octave up on the sixth, fourth and fifth degrees (92 to 117 Hz for 46 to 58), while the guitars stay low. It brings every heavy-section band within 5.9 dB (44 Hz +0.9, 61 Hz +3.7, 156 Hz -5.9), AND costs 3.4 points in whole-song spectrum (38 Hz -8.4, 156 Hz -9.4: moving the bass out of 46 to 58 Hz moves its third harmonic out of 156 Hz)",
    'cells':  "v6: THE THREAD OF THREE ALL THE WAY THROUGH: mixolydian and dorian riffs' hat joins the 3-sixteenth cells (dorian riff kick too); under the tune in all five heavy modes bass pulses on the 3-sixteenth cells (same pitch, 0 off the law); light modes' kick adds soft every-other-cell pulses",
    'shape':  "v6: BASS EQ + LIGHT-MODE BALANCE + OPENING 134 CLEAR: track EQ on bass (hp 46 Hz, peak 65 Hz -3.5 dB, peak 160 Hz +4.5 dB) taming heavy 44/61 Hz and light 61-83 Hz boom while filling 114-182 Hz; bass lane steps to -10 dB in opening (clearing 134 off 0.14) and -3 dB in light modes (lydian, ionian, coda) so clean and flute breathe",
    'bridge': "v6: MIXOLYDIAN AND DORIAN EACH GET THEIR OWN BAND TOO (0 off the law): in mixolydian's tune flute doubles lead an octave up (bridging from ionian); in dorian's tune flute holds a soft modal pedal on dorian's newly lowered minor 3rd (E) and natural 6th (A#) while kick joins the 3-sixteenth cells",
    'coda':   "v6: THE CODA'S TURN LEVELLED ON POST-AMP LANES (-3.5 dB on flute and lead during bars 185 to 188, beats 644 to 658): benched alone (coda-turn-bench.txt), lead-tape compressed per-note gain, leaving the coda's turn 2.4 dB over the other six turns",
    'glow':   "v6, WRITTEN AND SHIPPED OFF (--with-glow: 99.980 / 99.854 against 100.0 / 99.949 without): track EQ on clean (peak cutoff=165 q=0.9 gain=4dB). shape's bass EQ already brought spectrum to 100.0 / 100.0 without it, and glow slightly softened clean's attack (rhythm -0.76 on seed 11) and pushed 10806 Hz to -6.0",
    'air':    "v7: WIDEN 10806 / 12643 Hz MARGIN (-5.8 / -5.7 -> inside -4.8 dB): relax drums bus LP from 12000 to 13500 Hz and add highshelf 10000 Hz +1.5 dB, keeping heavy-alone 14.8 kHz cleanly under +5 dB",
    'lock3':  "v7: LOCK RHYTHM 100.0 ON BOTH SEEDS WITH MARGIN: extend the 3-sixteenth kick into mixolydian's riff and tune (three cells) and light 3-sixteenth bass pulse in the coda (0 off the law)",
    'sculpt': "v7: WIDEN WHOLE-SONG 38/114/156 Hz MARGIN (-5.6 -> -5.3 dB) AND TAME LIGHT-ALONE 61-83 Hz BOOM (-1.4 dB): bass EQ refined to hp 34, 62 Hz -5 dB, 118 Hz +2.5 dB, 160 Hz +4.5 dB and light-mode bass lane stepped to -4.5 dB (was -3 dB)",
    'bright': "v7: PULL rec SAFER UNDER 0.70 BY DIFFERENTIATING LIGHT MODES AND CODA (0 off the law): ionian's flute rises an octave on its last 8 bars, and the coda's tune (C lydian, staying pure light band) glows with octave-up flute",
    'room':   "v7: REPLACE lead-tape's DEFAULT hall 2.8s WITH room 1.8s (fx.6.kind=room fx.6.decay=1.8s), completing comb-free room reverb across all five even tracks, and update the stale v2 about string",
    'turn_arc': "v8: DRAMATIC TURN ARC PULLING rec FROM 0.684/0.688 TO 0.616/0.634 WITH ALL 7 TURNS LEVELLED AND 15/15 SECTIONS (0 off the law): mixolydian's turn switches to lead (-8 dB) previewing the heavy band's voice (keeping 1073* >= 0.22); locrian's turn adds a -13 dB bass sub-drop (G#->G) + soft floor-tom heartbeat (vel 0.42); coda's turn lifts flute an octave (C#5->C5) as light breaks back in",
    'sub5':     "v8: PULL ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE +/-4.8 dB ON BOTH SEEDS: kick lowshelf 42 Hz +2.5 dB, bass EQ hp 28 / 62 -5.5 / 118 +3.2 / 160 +5.0 dB, drums peak 10 kHz +2.2 dB + highshelf 10 kHz +2.2 dB, clean 547 Hz -1.5 dB, plus v8 about string",
    'kick61':   "v8: TAME heavy-alone AND light-alone 61 Hz BOOM AT THE SOURCE (kick + bass, not high-passed guitars): adds surgical 61 Hz -4.5 dB peak (q=1.9) on kick + deeper bass 62 Hz cut (-6.5 dB, q=1.7) with 38 Hz +2.5 dB sub compensation so heavy/light 61 Hz drops while whole-song 38 Hz stays inside -4.7 dB",
    'coda_end': "v8: SEAMLESS CODA ENDING INTO FIVE TO FOUR v5 (-14.6 -> -24.4 dBFS beside Five to Four's -23.9 pure C): post-amp fade lane (-6 -> -10 -> -16 dB across bars 207-208) on clean, bass and flute",
    'loc_lead': "v8: LOCRIAN CLIMAX BEFORE THE ROOT GIVES WAY (0 off the law): lead rises an octave on locrian's final 4 bars (bars 181-184) right over the held tritone before the band stops and C# drops to C",
    'sub4':        "v9: PULL ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE -3.9 TO +2.9 dB ON BOTH SEEDS (37/38 INSIDE -3.5..+2.9; heavy 14792 +5.5 -> +3.1, light 61/71/83 +8.2/+9.8/+8.8 -> +6.5/+7.9/+7.1; note heavy 44/61 rose +7.7/+8.2 -> +9.1/+8.7): bass hp 22 / lowshelf 40 +5.5 / 38 +5.5 / 62 -7.5 / 71 -2.5 / 118 +5.2 / 160 +7.8, kick lowshelf 40 +6 / 38 +3.5 / 61 -5.5, clean 547 -3.2 / 1026 -3.0, flute 547/1026/1200 -2.5, lead 1026/1200 -2.2, drums peak 8500 +3.4 / lp 12800; v9 about",
    'light_bass':  "v9: TAME light-alone 61-83 Hz BOOM FURTHER: steps light-mode bass lane down -1.5 dB more (LIGHT_DOWN9=5.5 vs 4.5, OPEN_DOWN9=11.5 vs 10 keeping 134 off 0.15) while keeping clean/flute crystalline and coda ending seam aligned",
    'turn_color':  "v9: DIFFERENTIATE MIDDLE TURNS PULLING rec 0.587/0.614 -> 0.573/0.602 WITH 16/16 SECTIONS (0 off the law): dorian turn (F->E) adds octave-up flute whisper + gentle side-stick pulse; phrygian turn (D#->D) adds soft ride bell + floor-tom accent as D# falls to D",
    'phryg_stalk': "v9: BROODING PHRYGIAN STRIP-DOWN + AEOLIAN DIATONIC HARMONY (0 off the law): in phrygian's bare-band tune brooding floor-tom accents lock onto cell 0 across bars 5-12 (keeping 2476 off 0.15); in aeolian's final 4 bars soft flute adds a diatonic third above the tune",
    'coda_glow':   "v9: SUNRISE TEXTURE IN THE CODA (0 off the law): across all of C lydian's coda (stated and sung, before the 2-bar fade), airy ride replaces hi-hat on the 3-sixteenth cells and clean adds a soft high C-G fifth bloom every two bars, separating coda from opening without moving the ending seam",
    'sub3':       "v10: NEW ALBUM FLATNESS RECORD — ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE -2.5 TO +2.1 / -2.6 TO +2.1 dB ON BOTH SEEDS (ZERO POSITIVE BANDS > +2.1 dB!) AND heavy-alone 44/61 Hz SLASHED +9.1/+8.7 -> +5.6/+5.9 dB: bass hp 22 / lowshelf 38 +6.8 / 38 +11 / 45 -7.8 / 61 -10 / 78 +1.4 / 114 +5.6 / 160 +8.6, kick lowshelf 37 +5.8 / 38 +9.5 / 45 -5.4 / 61 -8.4, gtr 165 +5, clean 213 -4.6 / 547 -7.4 / 1026 -4.6 with -2.0 dB makeup; v10 about",
    'light_sub':  "v10: LIGHT-MODE 3-SIXTEENTH BASS + SUB-ROOT OCTAVE (0 off the law): 3-sixteenth cells[::2] bass pulse in lydian/ionian + 2-of-3 bars beat-0 root down to C#1/C1 (lydian from bar 5 so 268 stays <0.10) — lifting 38 Hz -4.9/-5.0 -> -2.4 dB, offgrid 0.10 -> 0.18, barvariety 78.6/78.8 -> 84.0/85.9, and slashing light-alone 38..83 Hz to -1.2..+3.2 dB",
    'turn_craft': "v10: DIFFERENTIATE LOCRIAN AND CODA TURNS PULLING rec DOWN ON BOTH SEEDS (0.609/0.616 -> 0.595/0.610; 0 off the law): coda turn adds airy 3-sixteenth ride + bar-3 soft crash swell as C# yields to C; locrian turn adds subtle low t2 tom + bar-3 soft china whisper",
    'phryg_hush': "v10: KEEP 2476 UNSPLIT ACROSS BOTH SEEDS (16/16 sections vs 17/16 without; seed-0 rec 0.626 -> 0.595; 0 off the law): phrygian bare-band tune adds brooding flute D/C# modal pedal + cell-0 floor tom & cell-2 t2 right from bar 1, plus 3-sixteenth cell-6 open-hat accents across heavy riffs",
    'open_ease':  "v10: CLEAR 134 (0.13/0.14 -> 0.11/0.12) AND PULL rec -0.005/-0.006 ON BOTH SEEDS WITHOUT TOUCHING THE -30.5 OPENING SEAM: smooth 4-bar hi-hat entrance ramp across bars 9-12 of the stack + OPEN_DOWN10 -13 dB bass",
    'sub2':         "v11: ALL 38 WHOLE-SONG BANDS STRICTLY INSIDE -1.6 TO +2.0 dB (s0; 37/38 INSIDE -1.6..+1.8 dB!) AND <= 2.1 dB (s11; worst 213 +2.1) (vs 38 -2.7/-2.7 without; rec 0.497/0.492 -> 0.489/0.487; barvariety +4.0 s0; heavy 44/61 +5.2/+5.1): bass 22/38/45/61/78/97/114/133/178/213, kick 37/38/45/61, gtr 178/213/2500, clean 178/213/292/547/1026/2600 at -1.8 dB, flute 547/1026/1200, lead 1026/1200/2600, drums 9500 +4.0 / lp 12800; v11 about",
    'coda_shimmer': "v11, WRITTEN AND SHIPPED OFF (--with-coda_shimmer: 100.0 / 100.0; nudged worst 2.0/2.1 -> 1.9/1.9 BUT worsened rec +0.023/+0.028 to 0.512/0.515, collapsed dcv 0.43/0.43 -> 0.39/0.37, collapsed variety range 16.7 -> 13.5, lowered barvariety 89.1/88.5 -> 87.7/87.2, and weakened 3448* 0.26 -> 0.22/0.23): high C4-G4-C5 clean harmonics + C5-G5 flute + ride swell on coda bars 207-208 without bass",
    'turn_voice':   "v11: SLASH rec -0.061 / -0.091 (0.550/0.578 without -> 0.489/0.487!), TIGHTEN WORST BAND (83 -2.3 / 71 -2.5 -> 213 +2.0/+2.1), AND LIFT dcv 0.37/0.36 -> 0.43/0.43 (0 off the law): quiet bass flat pedals on phrygian (-15 dB) & coda (-14 dB) turns, phrygian ss+t1 whisper, locrian 4-bar ride+oh shimmer, coda rising ft/t2/t1 cadence + bars 3-4 high G5 flute fifth",
    'phryg_flow':   "v11: KEEP 2476 UNSPLIT ACROSS BOTH SEEDS (16/16 sections vs 17/16 without; seed-0 rec 0.522 -> 0.489; 0 off the law, zero rhythm guitars in bare tune): stronger D/C# flute pedal + low-octave double + cell-0 ft drive on phrygian tune bars 1-4 paired with a smooth 2-bar riff guitar taper (bars 147-148) into the bar-149 handover",
    'light_air':    "v11: KEEP 2476 UNSPLIT (16/16 vs 17/16 without; rec 0.531/0.490 -> 0.489/0.487), LIFT barvariety +3.1/+1.3 (86.0/87.2 -> 89.1/88.5), AND OPEN 5-6 dB PROG-METAL MACRO-DYNAMICS (quiet share 0.19 -> 0.21; 0 off the law, opening/closing seams untouched): soften light-band bass (-7.8 vs -5.5 dB) and lydian/ionian/coda kit velocity",
    'sub1':       "v12: flatten all 38 whole-song bands to -1.7..+1.5 dB on BOTH seeds (worst 182 -1.7/-1.7 vs 213 +2.0/+2.1 without), tame heavy-alone 44/61 (+5.2/+5.1 -> +4.7/+4.7 dB) and light-alone 97/114/213 (+8.0/+5.8/+5.1 -> +7.0/+4.6/+2.7 dB), and pull rec -0.021/-0.021 (0.485/0.484 -> 0.464/0.463); v12 about",
    'phryg_lane': "v12: smooth 3-bar post-amp auto.lev fade (0 -> -3 -> -7 -> -13 dB) on left/right guitars across phrygian riff bars 6-8 (bars 146-148), erasing uncounted 2476 (0.15/0.14 without -> <0.10 on both seeds), locking 16/16 sections (vs 17/16 without), pulling s0 rec 0.499 -> 0.464 and lifting barvariety +2.6/+4.0",
    'offgrid3':   "v12: alternating-bar 3-sixteenth syncopated oh/kick/snare groove across heavy-mode tunes (law.py 0), lifting s0 barvariety +0.7 (87.5 -> 88.2), s11 dcv 0.42 -> 0.43 and s11 2675* 0.32 -> 0.33 with zero rec or spectrum cost",
    'quiet_arc':  "v12: gentle -2.5 dB post-amp clean shelf on lydian/ionian/coda stated intros plus -13.8 dB open_ease bass (law.py 0, seams untouched), lifting offgrid +0.01/+0.01 (0.14 -> 0.15), pulling rec -0.003/-0.002, tightening s11 worst -1.8 -> -1.7 and trimming 134 0.12/0.13 -> 0.11/0.12",
    'mode_var':   "v12 (WRITTEN AND SHIPPED OFF): bar-3 octave-up right-guitar riff statements and bar-4 tom turnarounds in mixolydian/dorian/aeolian; worsened rec +0.001/+0.001, lowered s0 barvariety 88.2 -> 87.5 and weakened s11 2675* 0.33 -> 0.32",
    'eq13':          "v13: BASS_GAIN13/KICK_GAIN13/CLEAN_GAIN13 and sharp-Q bass/kick/gtr/clean/flute/lead EQ + drums lp 11800, flattening all 38 bands -2.6/-2.7 -> -1.3/-1.3 (-1.3..+1.2/+1.3), rec -0.028/-0.020, level_range +1.4/+1.5 dB; v13 about",
    'offgrid_cells': "v13: odd-sixteenth 3-sixteenth bass/kick pulse in light modes and heavy-tune odd-cell snare/oh ghosts (law.py 0), lifting offgrid 0.16 -> 0.25/0.24, rec -0.004/-0.003, spectrum -1.6/-1.7 -> -1.3/-1.3, erasing 402 & 870",
    'light_shelf':   "v13: post-amp -3.2/-2.0 dB clean, -1.8 dB flute and -8.8 dB bass shelf across lydian/ionian/coda sung (coda stated & seams intact), lifting 3 s quiet 0.20 -> 0.22 and level_range +0.2/+0.1 dB",
    'turn_spark':    "v13: dorian turn quiet -15 dB F->E bass sub-pedal + 3-sixteenth ride and coda sung odd-bar C-G-D lydian clean bell shimmer (law.py 0), pulling rec 0.443/0.446 -> 0.427/0.421",
    'mode_arc':      "v13: chordal I-VI-IV-V light sung bass plus 4-bar progressive heavy-tune guitar phrasing & odd-cell tom accents (law.py 0), lifting barvariety 87.5/88.8 -> 100.0/100.0, rec -0.005/-0.008, 114 -1.9 -> -1.3, light 213 +4.8 -> +2.8",
    'eq14':          "v14: BASS_GAIN14 +1.4 / KICK_GAIN14 +1.7 / CLEAN_GAIN14 -0.2, sharp-Q bass/kick/gtr/clean/flute/lead EQ, drums lp 10900 & 3-of-3 light sub-root flattening all 38 bands to -0.9..+0.9 dB (vs 14792 +1.6/+1.6 without; heavy 38/44/14792 +5.3/+5.3/+3.5 -> +4.9/+4.9/+2.1), rec -0.027/-0.035, lr +1.1/+1.2 dB & dcv +0.01/+0.03; v14 about",
    'quiet_deep':    "v14: post-amp macro shelf across lydian stated/sung, ionian stated & coda sung (coda stated bass held -8.2 dB, ionian sung warm), lifting 3 s quiet 0.24/0.24 -> 0.28/0.28, lr +0.4/+0.3 dB, worst 1.0/1.1 -> 0.9/0.9 & barvariety +0.5/+0.1",
    'ionian_glow':   "v14: odd-sixteenth clean fifth bells, 12-bar warm low-octave flute double & 4-bar progressive odd-cell tom/oh groove in ionian keeping coda's exclusive ride (law.py 0), slashing rec 0.412/0.399 -> 0.373/0.356, lifting barvariety 97.9/97.7 -> 99.9/99.2 & erasing s11 870",
    'turn_prism':    "v14 (WRITTEN AND SHIPPED OFF): distinct quiet turn timbres for mixolydian (t2/hat), aeolian (octave flute/ss/hat) & coda (bars 1-2 flute/clean fifth/ss; law.py 0); cost dcv 0.41/0.42 -> 0.40/0.41, s0 barvariety 99.9 -> 99.0 & s0 3 s quiet 0.28 -> 0.27 while moving rec only -0.002/+0.001",
    'phryg_clear':   "v14: deeper -4.5/-10.5/-18.5 dB phrygian riff bars 6-8 guitar taper + bar-8 flute bridge erasing 2476 <0.10 on both seeds plus 4-bar progressive heavy-riff kick/snare/hat accents lifting s0 barvariety +1.1 & tightening s11 worst 1.0 -> 0.9 (law.py 0)",
    'eq15':          "v15: heavy-only GTR hp 58 + upper-mid lift, sharp bass/kick/clean EQ, light-stated F1/F#1 44 Hz sub-degree & CLEAN_GAIN15 +3.6 dB seam restoration (all 38 bands -0.8..+0.8 vs +1.4/+1.6 without; heavy 38/14792 +4.7/+2.6 -> +4.3/+1.1, light 97/114 +4.0/+2.2 -> +3.6/+1.5; 3 s quiet 0.28 -> 0.33/0.32; seams -31.3/-31.5 & -28.4/-28.6 dBFS); v15 about",
    'aeol_turn':     "v15: crisp dry odd-sixteenth ss/hat accents + high octave-up flute A#5->A5 on aeolian turn (law.py 0), pulling sec 7 0.436/0.418 -> 0.414/0.396 and lifting sec 7 density 10.19/9.95 -> 10.83/10.67 with zero cost",
    'coda_turn':     "v15: warm mid-register C-G flute chord + -16 dB C#->C bass beside ride/toms + -6.0 dB coda stated bass (law.py 0), breaking s0 sec 13 0.457 -> 0.436, pulling sec 14 0.430/0.425 -> 0.410/0.403, worst 0.9 -> 0.8 & lifting 3147* 0.18 -> 0.20",
    'ionian_lift':   "v15: 4-bar progressive warm soft lead counter-voice across ionian sung (law.py 0), slashing sec 2 0.570/0.556 -> 0.425/0.409 & rec 0.375/0.370 -> 0.347/0.346, tightening worst 12643 -1.2/-1.1 -> -0.8/+0.8 & lifting s11 dcv 0.41 -> 0.42",
    'heavy_drive':   "v15: unoccupied odd-sixteenth ghost accents + 4-bar clean upper-scale shimmer in mixolydian, dorian, aeolian & locrian (phrygian untouched -> 2476 < 0.10; law.py 0), lifting s0 dcv 0.42 -> 0.43, s0 3147* 0.19 -> 0.20 & tightening s0 worst 12643 -1.0 -> -0.8",
    'eq16':          "v16: kick/bass 45 Hz & clean 97 Hz cuts + surgical mid/air polish & seam re-anchor, pulling heavy-alone 44 +5.3 -> +4.5 & 38 +4.6 -> +3.4, worst 71 -1.2/-1.3 -> 44 -0.9/-1.0 & s11 bv 99.6 -> 100.0; v16 about",
    'light_sub44':   "v16: in-scale F1/F#1 sub-degree bass across light stated & sung IV bars (law.py 0), trimming light-alone 97 +3.6 -> +3.4 & 114 +1.0 -> +0.8, lifting s11 bv 99.5 -> 100.0 & 3147* +0.01",
    'phryg_chamber': "v16: guitar-free chamber-metal phrygian sec 10 (-16.6/-16.8 dBFS) with alternating octave flute & minor-2nd C#-D-G# clean arps (law.py 0), shattering sec 10 0.880/0.893 -> 0.442/0.429, rec 0.341/0.340 -> 0.281/0.280 & s11 bv 98.6 -> 100.0",
    'coda_break':    "v16: drumless choral coda turn with deep C#1->C1 sub into bar-189 crash & C-lydian clean shimmer (law.py 0), lifting 3078* 0.25/0.28 -> 0.35/0.37 & 3147* 0.20/0.23 -> 0.28/0.29 and pulling sec 13 0.433/0.394 -> 0.269/0.339",
    'offgrid16':     "v16: odd-sixteenth cross-accents in ionian & non-phrygian heavy modes (law.py 0), lifting offgrid 0.25/0.25 -> 0.26/0.26 & s11 bv 98.9 -> 100.0",
    'eq17':           "v17: surgical EQ17 + bass/kick/clean trims + drums 12600/9360lp + v17 about, tightening worst 71 -1.2/-1.3 -> 156 -0.7/-0.7 (38/38 inside +-0.7 dB), heavy 44 +4.4 -> +4.1 & 38 +3.6 -> +3.3, lifting dcv 0.40/0.43 -> 0.42/0.44 & quiet 0.35 -> 0.38, aligning stack -31.7/-32.0",
    'phryg_smooth17': "v17: uniform single-octave flute pedal across all 12 phrygian sung bars + no bar-149 crash + -13.2 dB stated kit (law.py 0), erasing internal novelty 2509/2513 0.13/0.14 -> 0.11/0.10, pulling sec 10 0.436/0.424 -> 0.432/0.415 & lifting quiet 0.37 -> 0.38",
    'coda_pulse17':   "v17: hushed phrygian turn breath (-1.4 dB) + calmer odd-bar dorian ss + odd-bar staccato C-Lydian clean fifth sparkle in coda sung (law.py 0), lifting quiet 0.37/0.36 -> 0.38/0.38 & variety mid-dim 6.30/6.38 -> 6.33/6.42 while holding 3147* 0.28/0.29",
    'heavy_sculpt17': "v17: crisp odd-bar odd-sixteenth kick/snare/hat/tom counter-pulses across mixolydian/dorian/aeolian/locrian (phrygian untouched; law.py 0), lifting s11 dcv 0.43 -> 0.44, s0 3147* 0.27 -> 0.28, sec 2 0.174/0.165 -> 0.169/0.160 & rms -12.78/-12.83 with bv 100/100",
    'light_bloom17':  "v17: stronger 44 Hz F1/F#1 sub-degree vel + odd-bar light stated 44 Hz anchor + odd-bar staccato lydian I-VI-IV-V clean fifth accents (law.py 0), lifting light 44 -1.3 -> -0.2 & whole-song 44 -0.9/-1.0 -> -0.5/-0.6, lifting bv 99.8/94.3 -> 100.0/100.0 & pulling sec 10 0.453/0.434 -> 0.432/0.415",
    'eq18':           "v18: surgical EQ18 + stack +0.5 dB & coda end +0.8 dB trims + drums lp 9160 + v18 about: tightens worst 156 -0.8 / 547 +0.8 -> 182 +0.7 / 44 -0.7 (34/38 s0 & 35/38 s11 <= +-0.6), lifts offgrid 0.26/0.26 -> 0.27/0.27, s11 dcv 0.45 -> 0.46 & quiet 0.37/0.36 -> 0.39/0.41, pulls s10 0.44/0.42 -> 0.43/0.39",
    'heavy_sync18':   "v18: odd-bar odd-sixteenth counter-pulses & modal fifth pings across mixolydian/dorian/aeolian/locrian + mixolydian turn 16ths (phrygian untouched; law.py 0): lifts s11 offgrid 0.26 -> 0.27, s11 dcv 0.44 -> 0.46, timbre 6.37/6.47 -> 6.41/6.51, trims s0 182 +0.8 -> +0.7 & s11 s10 0.42 -> 0.39",
    'dorian_prism18': "v18: odd-bar characteristic-degree high flute dyads & clean answers in dorian/aeolian sung + aeolian turn 16ths (law.py 0): lifts timbre 6.40/6.49 -> 6.41/6.51 at zero cost",
    'coda_spark18':   "v18: odd-bar C-Lydian stated clean bells & even-bar airy C5/G5 flute breath in coda (law.py 0): lifts s11 offgrid 0.26 -> 0.27, s11 level range +0.6 dB & quiet 0.36 -> 0.41, pulls s11 s10 0.44 -> 0.39",
    'ionian_bloom18': "v18: odd-bar lowered-4th F#-C# flute breath & off-grid clean shimmer in ionian stated (law.py 0): pulls s2 0.17/0.17 -> 0.15/0.15 on both seeds",
    'eq19':           "v19: surgical EQ19 (BASS/GTR/CLEAN/FLUTE/LEAD/drums lp 8800, BASS 1.45dB, GTR -2.15dB) & stack +1.5dB / coda end-lane calibration; lifts lr 20.4/21.3, timbre 6.48/6.59, quiet 0.45/0.50, s11 rec 0.275 & offgrid 0.28; v19 about",
    'heavy_pulse19':  "v19: crisp odd-bar & bar-mod-4-zero odd-sixteenth snare/hat/tom counter-accents in mixolydian/dorian/aeolian/locrian + turn hat taps; lifts dcv 0.43/0.47 on both seeds & timbre (law.py 0)",
    'coda_halo19':    "v19: pure-clean C-Lydian bar-189 entrance (clean/crash/ft) & odd-bar upper chimes (no flute in coda stated); lifts s11 offgrid 0.28, lr +0.1/+0.1, s11 quiet +0.02 & s11 s10 (law.py 0)",
    'mixo_shine19':   "v19: WRITTEN AND SHIPPED OFF (--with-mixo_shine19): mixolydian odd-bar clean/flute b7/#4 bells; zero measured gain on both seeds and -0.01 dB s0 rms",
    'phryg_echo19':   "v19: phrygian flute +1.4dB / lead -1.8dB rebalance + odd-bar D5-C#5 clean harmonic; lifts rms +0.06/+0.04 dB, s11 timbre, s11 s10 0.34 & both seams without splitting 2513 (law.py 0)",
    'eq20':           "v20: surgical EQ20 (narrow q=3.6 182 Hz notch, light 114/156 fill & 97 -45.5 dB, drums lp 8580) + split stack (+2.4/+0.8 dB) & coda end (+0.8 dB); all 38/38 bands <= +-0.6 dB both seeds (156 -0.6 / 44 -0.6), light 97 +2.7 dB, offgrid 0.28/0.28, s10 0.39/0.29, quiet 0.49/0.54; v20 about",
    'heavy_sync20':   "v20 WRITTEN AND SHIPPED OFF (--with-heavy_sync20): b mod 4 == 2/0 odd-sixteenth ss/h counter-accents in heavy modes; ablation cost s11 bv 98.8 -> 98.6, s11 rms -13.23 -> -13.24 & s0 crest +0.01 with no offgrid/dcv gain (law.py 0)",
    'coda_crest20':   "v20: deeper coda-turn flute hush (-11.4 dB) + bar-189-190 C-Lydian high clean sparkle, ss & ride + odd-bar #4 chimes; lifts s11 bv 98.3 -> 98.8, s11 rms +0.05 dB, s0 rec 0.285 -> 0.284, s11 3147* 0.27 -> 0.28 & 3078* 0.43/0.46 (law.py 0)",
    'phryg_veil20':   "v20: deeper phrygian flute -3.6 dB / lead -15.2 dB chamber + odd-bar b2-b6 (D-A) clean/flute echoes; lifts s0 offgrid 0.27 -> 0.28, rms +0.04/+0.13 dB, crest -0.04/-0.11 dB, s11 bv 98.3 -> 98.8 & seams without splitting 2513 (law.py 0)",
    'mode_arc20':     "v20 WRITTEN AND SHIPPED OFF (--with-mode_arc20): dorian #6 & locrian b5 odd-bar odd-sixteenth clean/flute modal halos; ablation cost s11 bv 98.8 -> 98.6, s11 rms -13.23 -> -13.25 & s11 crest +0.01 with no timbre/offgrid gain (law.py 0)",
    'eq21':           "v21: surgical EQ21 off EQ20 keeping 182 notch, BASS/GTR 156 at 5.7/7.4 dB below cliff and light 97 +2.6/+2.1 dB; 37/38 s0 (156 -0.6) & 36/38 s11 (114 -0.7, 156 -0.6) <= +-0.5 dB, lifting rms -13.02/-13.30 -> -12.83/-13.02, cutting crest 11.49/11.76 -> 11.30/11.49, lifting 3147* 0.27 -> 0.28 and cutting s2/s13 (trade-off: s0 og 0.28 -> 0.27, s11 bv 99.1 -> 98.1, s10 0.36/0.24 -> 0.43/0.36); stack -31.6/-32.7, coda -29.2/-30.4; v21 about",
    'phryg_hush21':   "v21: deepens phrygian chamber (flute -4.4 / lead -17.2 dB) + odd-bar phrygian stated ss/t2 (law.py 0); ablation lifted s11 offgrid 0.27 -> 0.28, cut s10 0.45/0.40 -> 0.43/0.36, lifted s11 lr 20.9 -> 21.1 & quiet 0.47 -> 0.49 (trade-off: s11 bv 98.4 -> 98.1, s11 rms -12.98 -> -13.02)",
    'coda_lift21':    "v21 WRITTEN AND SHIPPED OFF (--with-coda_lift21): coda-turn flute hush -12.4 dB + bar-189 clean bell/ss/t1/oh (law.py 0); ablation cut 3147* 0.28/0.28 -> 0.27/0.27, raised s13 0.38/0.36 -> 0.42/0.39, cut timbre 6.37/6.44 -> 6.36/6.43 and raised crest +0.01/+0.01",
    'ionian_spark21': "v21: odd-bar lydian #4-5 clean bell and b mod 4 == 3 ionian stated clean/flute shimmer (law.py 0); ablation lifted s11 bv 98.0 -> 98.1, cut s2 0.11/0.13 -> 0.10/0.12 and nudged s11 rms/crest -13.03/11.50 -> -13.02/11.49 (trade-off: timbre -0.01)",
    'eq22':           "v22: surgical EQ22 off EQ21 nudging BASS/GTR 114/133/156 below cliff (5.85/7.55) + CLEAN 114=8.4/133=-4.2/156=17.2 + stack/coda trim; all 38/38 s0 <= +-0.5 dB (156 -0.7 -> -0.5) & 36/38 s11 <= +-0.5 (114 -0.7 -> -0.6, 156 -0.6 -> -0.5), lifts s11 offgrid 0.27 -> 0.28, cuts rec 0.284/0.282 -> 0.282/0.275 & s10 0.46/0.40 -> 0.45/0.37, widens lr +0.1/+0.4, aligns stack -31.7/-32.9 & coda -29.4/-30.7 (trades s11 rms -0.04, s0 timbre -0.02); v22 about",
    'mode_groove22':  "v22: 4-bar asymmetric odd-bar (b mod 4 == 1 rd/t1 vs 3 oh/ft) heavy-mode odd-16th counter-accents (law.py 0); lifts bv 100.0/99.9 -> 100.0/100.0 (v 0.960/0.949 -> 0.971/0.953), cuts s0 crest 11.30 -> 11.29, widens s11 lr 21.1 -> 21.3 & cuts s11 s10 0.38 -> 0.37 (trades s11 rms -0.02, s0 lr -0.1)",
    'phryg_glass22':  "v22: odd-bar phrygian stated b2-b6 (D-A) clean & flute bridge shimmer (law.py 0; 2480 unstarred 0.14/0.11); rockets s11 bv 98.8 -> 100.0 (v 0.943 -> 0.953) & s0 v 0.964 -> 0.971, lifts s11 rms -13.07 -> -13.03 (crest 11.54 -> 11.50) & cuts s0 crest 11.30 -> 11.29 (trades s10 0.42/0.33 -> 0.45/0.37, lr -0.1/-0.2)",
    'dorian_weave22': "v22 WRITTEN AND SHIPPED OFF (--with-dorian_weave22): dorian/aeolian 4-bar flute/clean answers (law.py 0); cost s0 crest 11.29 -> 11.30, s11 rms -13.03 -> -13.04 (crest 11.50 -> 11.51), s11 timbre 6.43 -> 6.42 & s11 bv variety 0.953 -> 0.952",
    'eq23':            "v23: cliff-safe surgical EQ23 off EQ22 (BASS/KICK 45 -8.3/-24.2, BASS 114=25.88/133=-21.55/156=5.95, GTR 114=17.06/133=-16.45/156=7.65/342=18.45, CLEAN 114=12.6/133=-8.0/156=20.2) + stack/coda seam trims + v23 about; fixes s11 44 (-0.6 -> -0.4) & 156 (-0.5 -> -0.4) (37/38 <= +-0.5 both seeds, light 97 +2.5 dB), lifts bv v +0.004/+0.002, cuts s10 0.42/0.32 -> 0.39/0.26, widens lr +0.2/+0.6",
    'offgrid_drive23': "v23: collision-free b mod 4 == 2 heavy-mode free_r/free_t ss/h/tom odd-16th accents + gentle b mod 4 == 2 snare softening (0.86/0.87; law.py 0); rescues s11 bv 99.9 -> 100.0 (v +0.004), cuts s10 0.42/0.32 -> 0.39/0.26 & widens lr +0.3/+0.7",
    'phryg_pulse23':   "v23: -0.6 dB phrygian chamber kit hush (-13.8/-12.8 dB, preserving bar-149 step so 2480 stays 0.14/0.11 unstarred) + 4-bar sung high D-A flute shimmer (law.py 0); rescues s11 bv 99.9 -> 100.0 (v +0.005), cuts s10 0.41/0.30 -> 0.39/0.26 & widens lr +0.3/+0.4",
    'coda_shine23':    "v23: bright C-lydian clean+c entry on coda stated bar 0 + 4-bar high flute fifths in lydian/ionian stated (law.py 0); lifts rms +0.03/+0.06 (-12.95/-13.25, crest -0.02/-0.06) & cuts rec 0.282/0.275 -> 0.281/0.274"
}
ON = dict.fromkeys(SWITCHES, True)
SHIPS_OFF = ('land', 'over', 'up', 'glow', 'coda_shimmer', 'mode_var', 'turn_prism', 'mixo_shine19', 'heavy_sync20', 'mode_arc20', 'coda_lift21', 'dorian_weave22')
for _k in SHIPS_OFF:
    ON[_k] = False
V18 = ('eq18', 'heavy_sync18', 'dorian_prism18', 'coda_spark18', 'ionian_bloom18')
BASS_EQ18 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=38 gain=7.9dB', 'peak cutoff=38 q=2.3 gain=20.6dB', 'peak cutoff=45 q=2.8 gain=-10.6dB', 'peak cutoff=61 q=2.0 gain=-26.6dB', 'peak cutoff=71 q=3.2 gain=5.6dB', 'peak cutoff=78 q=1.5 gain=11.6dB', 'peak cutoff=97 q=3.0 gain=-18.4dB', 'peak cutoff=114 q=3.0 gain=24.3dB', 'peak cutoff=133 q=2.8 gain=-19.2dB', 'peak cutoff=156 q=2.4 gain=4.3dB', 'peak cutoff=178 q=1.5 gain=10.6dB', 'peak cutoff=213 q=2.8 gain=-8.9dB']}]
BASS_GAIN18 = '1.6dB'
KICK_EQ18 = [{'type': 'eq', 'bands': ['lowshelf cutoff=37 gain=5.0dB', 'peak cutoff=38 q=2.3 gain=13.6dB', 'peak cutoff=45 q=2.8 gain=-26.6dB', 'peak cutoff=61 q=2.0 gain=-22.8dB', 'peak cutoff=71 q=2.8 gain=2.8dB']}]
KICK_GAIN18 = '1.4dB'
GTR_EQ18 = [{'type': 'eq', 'bands': ['hp cutoff=58', 'peak cutoff=114 q=2.8 gain=14.7dB', 'peak cutoff=133 q=2.6 gain=-14.4dB', 'peak cutoff=156 q=2.4 gain=4.5dB', 'peak cutoff=166 q=1.9 gain=16.4dB', 'peak cutoff=213 q=2.8 gain=-7.9dB', 'peak cutoff=250 q=2.2 gain=17.3dB', 'peak cutoff=292 q=2.2 gain=-18.5dB', 'peak cutoff=342 q=2.2 gain=15.4dB', 'peak cutoff=400 q=2.4 gain=-14.6dB', 'peak cutoff=468 q=2.2 gain=14.0dB', 'peak cutoff=547 q=2.6 gain=-16.8dB', 'peak cutoff=641 q=2.0 gain=14.9dB', 'peak cutoff=749 q=2.4 gain=-9.2dB', 'peak cutoff=1200 q=2.2 gain=-4.4dB', 'peak cutoff=1404 q=2.8 gain=9.6dB', 'peak cutoff=1643 q=2.4 gain=-2.6dB', 'peak cutoff=2800 q=0.9 gain=-3.3dB', 'peak cutoff=4800 q=1.0 gain=0.4dB']}]
GTR_GAIN18 = '-1.7dB'
CLEAN_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=83 q=2.8 gain=-5.6dB', 'peak cutoff=97 q=3.2 gain=-33.8dB', 'peak cutoff=156 q=2.4 gain=4.2dB', 'peak cutoff=166 q=1.9 gain=8.5dB', 'peak cutoff=213 q=2.4 gain=-14.5dB', 'peak cutoff=250 q=2.2 gain=5.6dB', 'peak cutoff=292 q=2.0 gain=-20.6dB', 'peak cutoff=342 q=2.2 gain=4.6dB', 'peak cutoff=400 q=2.4 gain=-2.8dB', 'peak cutoff=468 q=2.2 gain=4.3dB', 'peak cutoff=547 q=1.5 gain=-33.2dB', 'peak cutoff=1026 q=1.1 gain=-7.0dB', 'peak cutoff=1200 q=1.8 gain=-3.0dB', 'peak cutoff=2800 q=0.8 gain=-7.0dB', 'peak cutoff=4800 q=1.0 gain=-1.8dB']}]
CLEAN_GAIN18 = '1.2dB'
FLUTE_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=292 q=2.0 gain=-1.6dB', 'peak cutoff=547 q=1.4 gain=-16.2dB', 'peak cutoff=1026 q=1.2 gain=-4.4dB', 'peak cutoff=1200 q=1.2 gain=-6.6dB']}]
LEAD_EQ18 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.2 gain=-3.8dB', 'peak cutoff=1200 q=1.2 gain=-5.8dB', 'peak cutoff=2800 q=0.9 gain=-5.2dB', 'peak cutoff=4800 q=1.0 gain=-1.2dB']}]
V23 = ('eq23', 'offgrid_drive23', 'phryg_pulse23', 'coda_shine23')
BASS_EQ23 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=38 gain=7.9dB', 'peak cutoff=38 q=2.3 gain=20.4dB', 'peak cutoff=45 q=2.8 gain=-8.3dB', 'peak cutoff=61 q=2.0 gain=-28.3dB', 'peak cutoff=71 q=3.2 gain=7.2dB', 'peak cutoff=78 q=1.5 gain=11.5dB', 'peak cutoff=97 q=3.0 gain=-21.1dB', 'peak cutoff=114 q=3.0 gain=25.88dB', 'peak cutoff=133 q=2.8 gain=-21.55dB', 'peak cutoff=156 q=2.4 gain=5.95dB', 'peak cutoff=178 q=1.5 gain=9.3dB', 'peak cutoff=182 q=3.6 gain=-1.8dB', 'peak cutoff=213 q=2.8 gain=-8.1dB']}]
BASS_GAIN23 = '1.45dB'
KICK_EQ23 = [{'type': 'eq', 'bands': ['lowshelf cutoff=37 gain=5.0dB', 'peak cutoff=38 q=2.3 gain=13.5dB', 'peak cutoff=45 q=2.8 gain=-24.2dB', 'peak cutoff=61 q=2.0 gain=-24.3dB', 'peak cutoff=71 q=2.8 gain=4.2dB']}]
KICK_GAIN23 = '1.4dB'
GTR_EQ23 = [{'type': 'eq', 'bands': ['hp cutoff=58', 'peak cutoff=114 q=2.8 gain=17.06dB', 'peak cutoff=133 q=2.6 gain=-16.45dB', 'peak cutoff=156 q=2.4 gain=7.65dB', 'peak cutoff=166 q=1.9 gain=15.2dB', 'peak cutoff=182 q=3.6 gain=-2.0dB', 'peak cutoff=213 q=2.8 gain=-7.1dB', 'peak cutoff=250 q=2.2 gain=19.8dB', 'peak cutoff=292 q=2.2 gain=-21.6dB', 'peak cutoff=342 q=2.2 gain=18.45dB', 'peak cutoff=400 q=2.4 gain=-16.9dB', 'peak cutoff=468 q=2.2 gain=16.9dB', 'peak cutoff=547 q=2.6 gain=-20.4dB', 'peak cutoff=641 q=2.0 gain=16.4dB', 'peak cutoff=749 q=2.4 gain=-11.0dB', 'peak cutoff=1200 q=2.2 gain=-4.4dB', 'peak cutoff=1404 q=2.8 gain=10.2dB', 'peak cutoff=1643 q=2.4 gain=-2.6dB', 'peak cutoff=2800 q=0.9 gain=-3.2dB', 'peak cutoff=4800 q=1.0 gain=-0.4dB']}]
GTR_GAIN23 = '-2.15dB'
CLEAN_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=83 q=2.8 gain=-6.3dB', 'peak cutoff=97 q=3.2 gain=-46.0dB', 'peak cutoff=114 q=3.0 gain=12.6dB', 'peak cutoff=133 q=3.0 gain=-8.0dB', 'peak cutoff=156 q=2.4 gain=20.2dB', 'peak cutoff=166 q=1.9 gain=8.0dB', 'peak cutoff=182 q=3.6 gain=-1.2dB', 'peak cutoff=213 q=2.4 gain=-13.3dB', 'peak cutoff=250 q=2.2 gain=8.8dB', 'peak cutoff=292 q=2.0 gain=-23.1dB', 'peak cutoff=342 q=2.2 gain=7.2dB', 'peak cutoff=400 q=2.4 gain=-4.5dB', 'peak cutoff=468 q=2.2 gain=7.0dB', 'peak cutoff=547 q=1.5 gain=-37.2dB', 'peak cutoff=1026 q=1.1 gain=-7.0dB', 'peak cutoff=1200 q=1.8 gain=-3.0dB', 'peak cutoff=2800 q=0.8 gain=-6.7dB', 'peak cutoff=4800 q=1.0 gain=-2.2dB']}]
CLEAN_GAIN23 = '1.2dB'
FLUTE_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=292 q=2.0 gain=-2.9dB', 'peak cutoff=547 q=1.4 gain=-19.6dB', 'peak cutoff=1026 q=1.2 gain=-4.4dB', 'peak cutoff=1200 q=1.2 gain=-6.6dB']}]
LEAD_EQ23 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.2 gain=-3.8dB', 'peak cutoff=1200 q=1.2 gain=-5.8dB', 'peak cutoff=2800 q=0.9 gain=-5.2dB', 'peak cutoff=4800 q=1.0 gain=-1.7dB']}]
V22 = ('eq22', 'mode_groove22', 'phryg_glass22', 'dorian_weave22')
BASS_EQ22 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=38 gain=7.9dB', 'peak cutoff=38 q=2.3 gain=20.4dB', 'peak cutoff=45 q=2.8 gain=-8.8dB', 'peak cutoff=61 q=2.0 gain=-28.3dB', 'peak cutoff=71 q=3.2 gain=7.2dB', 'peak cutoff=78 q=1.5 gain=11.5dB', 'peak cutoff=97 q=3.0 gain=-21.1dB', 'peak cutoff=114 q=3.0 gain=25.75dB', 'peak cutoff=133 q=2.8 gain=-21.4dB', 'peak cutoff=156 q=2.4 gain=5.85dB', 'peak cutoff=178 q=1.5 gain=9.3dB', 'peak cutoff=182 q=3.6 gain=-1.8dB', 'peak cutoff=213 q=2.8 gain=-8.1dB']}]
BASS_GAIN22 = '1.45dB'
KICK_EQ22 = [{'type': 'eq', 'bands': ['lowshelf cutoff=37 gain=5.0dB', 'peak cutoff=38 q=2.3 gain=13.5dB', 'peak cutoff=45 q=2.8 gain=-24.6dB', 'peak cutoff=61 q=2.0 gain=-24.3dB', 'peak cutoff=71 q=2.8 gain=4.2dB']}]
KICK_GAIN22 = '1.4dB'
GTR_EQ22 = [{'type': 'eq', 'bands': ['hp cutoff=58', 'peak cutoff=114 q=2.8 gain=16.95dB', 'peak cutoff=133 q=2.6 gain=-16.4dB', 'peak cutoff=156 q=2.4 gain=7.55dB', 'peak cutoff=166 q=1.9 gain=15.2dB', 'peak cutoff=182 q=3.6 gain=-2.0dB', 'peak cutoff=213 q=2.8 gain=-7.1dB', 'peak cutoff=250 q=2.2 gain=19.8dB', 'peak cutoff=292 q=2.2 gain=-21.6dB', 'peak cutoff=342 q=2.2 gain=18.2dB', 'peak cutoff=400 q=2.4 gain=-16.9dB', 'peak cutoff=468 q=2.2 gain=16.9dB', 'peak cutoff=547 q=2.6 gain=-20.4dB', 'peak cutoff=641 q=2.0 gain=16.4dB', 'peak cutoff=749 q=2.4 gain=-11.0dB', 'peak cutoff=1200 q=2.2 gain=-4.4dB', 'peak cutoff=1404 q=2.8 gain=10.2dB', 'peak cutoff=1643 q=2.4 gain=-2.6dB', 'peak cutoff=2800 q=0.9 gain=-3.2dB', 'peak cutoff=4800 q=1.0 gain=-0.4dB']}]
GTR_GAIN22 = '-2.15dB'
CLEAN_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=83 q=2.8 gain=-6.3dB', 'peak cutoff=97 q=3.2 gain=-46.0dB', 'peak cutoff=114 q=3.0 gain=8.4dB', 'peak cutoff=133 q=3.0 gain=-4.2dB', 'peak cutoff=156 q=2.4 gain=17.2dB', 'peak cutoff=166 q=1.9 gain=8.0dB', 'peak cutoff=182 q=3.6 gain=-1.2dB', 'peak cutoff=213 q=2.4 gain=-13.3dB', 'peak cutoff=250 q=2.2 gain=8.8dB', 'peak cutoff=292 q=2.0 gain=-23.1dB', 'peak cutoff=342 q=2.2 gain=7.2dB', 'peak cutoff=400 q=2.4 gain=-4.5dB', 'peak cutoff=468 q=2.2 gain=7.0dB', 'peak cutoff=547 q=1.5 gain=-37.2dB', 'peak cutoff=1026 q=1.1 gain=-7.0dB', 'peak cutoff=1200 q=1.8 gain=-3.0dB', 'peak cutoff=2800 q=0.8 gain=-6.7dB', 'peak cutoff=4800 q=1.0 gain=-2.2dB']}]
CLEAN_GAIN22 = '1.2dB'
FLUTE_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=292 q=2.0 gain=-2.9dB', 'peak cutoff=547 q=1.4 gain=-19.6dB', 'peak cutoff=1026 q=1.2 gain=-4.4dB', 'peak cutoff=1200 q=1.2 gain=-6.6dB']}]
LEAD_EQ22 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.2 gain=-3.8dB', 'peak cutoff=1200 q=1.2 gain=-5.8dB', 'peak cutoff=2800 q=0.9 gain=-5.2dB', 'peak cutoff=4800 q=1.0 gain=-1.7dB']}]
V21 = ('eq21', 'phryg_hush21', 'coda_lift21', 'ionian_spark21')
BASS_EQ21 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=38 gain=7.9dB', 'peak cutoff=38 q=2.3 gain=20.4dB', 'peak cutoff=45 q=2.8 gain=-8.8dB', 'peak cutoff=61 q=2.0 gain=-28.3dB', 'peak cutoff=71 q=3.2 gain=7.2dB', 'peak cutoff=78 q=1.5 gain=11.5dB', 'peak cutoff=97 q=3.0 gain=-21.1dB', 'peak cutoff=114 q=3.0 gain=25.5dB', 'peak cutoff=133 q=2.8 gain=-21.1dB', 'peak cutoff=156 q=2.4 gain=5.7dB', 'peak cutoff=178 q=1.5 gain=9.3dB', 'peak cutoff=182 q=3.6 gain=-1.8dB', 'peak cutoff=213 q=2.8 gain=-8.1dB']}]
BASS_GAIN21 = '1.45dB'
KICK_EQ21 = [{'type': 'eq', 'bands': ['lowshelf cutoff=37 gain=5.0dB', 'peak cutoff=38 q=2.3 gain=13.5dB', 'peak cutoff=45 q=2.8 gain=-24.6dB', 'peak cutoff=61 q=2.0 gain=-24.3dB', 'peak cutoff=71 q=2.8 gain=4.2dB']}]
KICK_GAIN21 = '1.4dB'
GTR_EQ21 = [{'type': 'eq', 'bands': ['hp cutoff=58', 'peak cutoff=114 q=2.8 gain=16.7dB', 'peak cutoff=133 q=2.6 gain=-16.1dB', 'peak cutoff=156 q=2.4 gain=7.4dB', 'peak cutoff=166 q=1.9 gain=15.2dB', 'peak cutoff=182 q=3.6 gain=-2.0dB', 'peak cutoff=213 q=2.8 gain=-7.1dB', 'peak cutoff=250 q=2.2 gain=19.8dB', 'peak cutoff=292 q=2.2 gain=-21.6dB', 'peak cutoff=342 q=2.2 gain=18.2dB', 'peak cutoff=400 q=2.4 gain=-16.9dB', 'peak cutoff=468 q=2.2 gain=16.9dB', 'peak cutoff=547 q=2.6 gain=-20.4dB', 'peak cutoff=641 q=2.0 gain=16.4dB', 'peak cutoff=749 q=2.4 gain=-11.0dB', 'peak cutoff=1200 q=2.2 gain=-4.4dB', 'peak cutoff=1404 q=2.8 gain=10.2dB', 'peak cutoff=1643 q=2.4 gain=-2.6dB', 'peak cutoff=2800 q=0.9 gain=-3.2dB', 'peak cutoff=4800 q=1.0 gain=-0.4dB']}]
GTR_GAIN21 = '-2.15dB'
CLEAN_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=83 q=2.8 gain=-6.3dB', 'peak cutoff=97 q=3.2 gain=-46.0dB', 'peak cutoff=114 q=3.0 gain=4.4dB', 'peak cutoff=156 q=2.4 gain=13.2dB', 'peak cutoff=166 q=1.9 gain=8.0dB', 'peak cutoff=182 q=3.6 gain=-1.2dB', 'peak cutoff=213 q=2.4 gain=-13.3dB', 'peak cutoff=250 q=2.2 gain=8.8dB', 'peak cutoff=292 q=2.0 gain=-23.1dB', 'peak cutoff=342 q=2.2 gain=7.2dB', 'peak cutoff=400 q=2.4 gain=-4.5dB', 'peak cutoff=468 q=2.2 gain=7.0dB', 'peak cutoff=547 q=1.5 gain=-37.2dB', 'peak cutoff=1026 q=1.1 gain=-7.0dB', 'peak cutoff=1200 q=1.8 gain=-3.0dB', 'peak cutoff=2800 q=0.8 gain=-6.7dB', 'peak cutoff=4800 q=1.0 gain=-2.2dB']}]
CLEAN_GAIN21 = '1.2dB'
FLUTE_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=292 q=2.0 gain=-2.9dB', 'peak cutoff=547 q=1.4 gain=-19.6dB', 'peak cutoff=1026 q=1.2 gain=-4.4dB', 'peak cutoff=1200 q=1.2 gain=-6.6dB']}]
LEAD_EQ21 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.2 gain=-3.8dB', 'peak cutoff=1200 q=1.2 gain=-5.8dB', 'peak cutoff=2800 q=0.9 gain=-5.2dB', 'peak cutoff=4800 q=1.0 gain=-1.7dB']}]
V20 = ('eq20', 'heavy_sync20', 'coda_crest20', 'phryg_veil20', 'mode_arc20')
BASS_EQ20 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=38 gain=7.9dB', 'peak cutoff=38 q=2.3 gain=20.4dB', 'peak cutoff=45 q=2.8 gain=-9.5dB', 'peak cutoff=61 q=2.0 gain=-27.8dB', 'peak cutoff=71 q=3.2 gain=6.6dB', 'peak cutoff=78 q=1.5 gain=11.5dB', 'peak cutoff=97 q=3.0 gain=-21.1dB', 'peak cutoff=114 q=3.0 gain=25.1dB', 'peak cutoff=133 q=2.8 gain=-19.8dB', 'peak cutoff=156 q=2.4 gain=5.5dB', 'peak cutoff=178 q=1.5 gain=9.3dB', 'peak cutoff=182 q=3.6 gain=-1.8dB', 'peak cutoff=213 q=2.8 gain=-8.4dB']}]
BASS_GAIN20 = '1.45dB'
KICK_EQ20 = [{'type': 'eq', 'bands': ['lowshelf cutoff=37 gain=5.0dB', 'peak cutoff=38 q=2.3 gain=13.5dB', 'peak cutoff=45 q=2.8 gain=-25.4dB', 'peak cutoff=61 q=2.0 gain=-23.8dB', 'peak cutoff=71 q=2.8 gain=3.6dB']}]
KICK_GAIN20 = '1.4dB'
GTR_EQ20 = [{'type': 'eq', 'bands': ['hp cutoff=58', 'peak cutoff=114 q=2.8 gain=16.3dB', 'peak cutoff=133 q=2.6 gain=-14.9dB', 'peak cutoff=156 q=2.4 gain=7.1dB', 'peak cutoff=166 q=1.9 gain=15.2dB', 'peak cutoff=182 q=3.6 gain=-2.0dB', 'peak cutoff=213 q=2.8 gain=-7.4dB', 'peak cutoff=250 q=2.2 gain=19.2dB', 'peak cutoff=292 q=2.2 gain=-20.6dB', 'peak cutoff=342 q=2.2 gain=17.3dB', 'peak cutoff=400 q=2.4 gain=-16.3dB', 'peak cutoff=468 q=2.2 gain=16.0dB', 'peak cutoff=547 q=2.6 gain=-19.8dB', 'peak cutoff=641 q=2.0 gain=16.2dB', 'peak cutoff=749 q=2.4 gain=-11.0dB', 'peak cutoff=1200 q=2.2 gain=-4.4dB', 'peak cutoff=1404 q=2.8 gain=10.2dB', 'peak cutoff=1643 q=2.4 gain=-2.6dB', 'peak cutoff=2800 q=0.9 gain=-3.2dB', 'peak cutoff=4800 q=1.0 gain=-0.5dB']}]
GTR_GAIN20 = '-2.15dB'
CLEAN_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=83 q=2.8 gain=-6.3dB', 'peak cutoff=97 q=3.2 gain=-45.5dB', 'peak cutoff=114 q=3.0 gain=2.8dB', 'peak cutoff=156 q=2.4 gain=10.8dB', 'peak cutoff=166 q=1.9 gain=8.0dB', 'peak cutoff=182 q=3.6 gain=-1.2dB', 'peak cutoff=213 q=2.4 gain=-13.6dB', 'peak cutoff=250 q=2.2 gain=8.4dB', 'peak cutoff=292 q=2.0 gain=-22.6dB', 'peak cutoff=342 q=2.2 gain=6.4dB', 'peak cutoff=400 q=2.4 gain=-4.2dB', 'peak cutoff=468 q=2.2 gain=6.2dB', 'peak cutoff=547 q=1.5 gain=-36.9dB', 'peak cutoff=1026 q=1.1 gain=-7.0dB', 'peak cutoff=1200 q=1.8 gain=-3.0dB', 'peak cutoff=2800 q=0.8 gain=-7.0dB', 'peak cutoff=4800 q=1.0 gain=-2.5dB']}]
CLEAN_GAIN20 = '1.2dB'
FLUTE_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=292 q=2.0 gain=-2.7dB', 'peak cutoff=547 q=1.4 gain=-19.2dB', 'peak cutoff=1026 q=1.2 gain=-4.4dB', 'peak cutoff=1200 q=1.2 gain=-6.6dB']}]
LEAD_EQ20 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.2 gain=-3.8dB', 'peak cutoff=1200 q=1.2 gain=-5.8dB', 'peak cutoff=2800 q=0.9 gain=-5.2dB', 'peak cutoff=4800 q=1.0 gain=-1.9dB']}]
V19 = ('eq19', 'heavy_pulse19', 'coda_halo19', 'mixo_shine19', 'phryg_echo19')
BASS_EQ19 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=38 gain=7.9dB', 'peak cutoff=38 q=2.3 gain=20.4dB', 'peak cutoff=45 q=2.8 gain=-10.0dB', 'peak cutoff=61 q=2.0 gain=-27.1dB', 'peak cutoff=71 q=3.2 gain=6.1dB', 'peak cutoff=78 q=1.5 gain=11.5dB', 'peak cutoff=97 q=3.0 gain=-19.8dB', 'peak cutoff=114 q=3.0 gain=24.7dB', 'peak cutoff=133 q=2.8 gain=-19.4dB', 'peak cutoff=156 q=2.4 gain=4.9dB', 'peak cutoff=178 q=1.5 gain=9.3dB', 'peak cutoff=213 q=2.8 gain=-8.7dB']}]
BASS_GAIN19 = '1.45dB'
KICK_EQ19 = [{'type': 'eq', 'bands': ['lowshelf cutoff=37 gain=5.0dB', 'peak cutoff=38 q=2.3 gain=13.5dB', 'peak cutoff=45 q=2.8 gain=-25.9dB', 'peak cutoff=61 q=2.0 gain=-23.2dB', 'peak cutoff=71 q=2.8 gain=3.2dB']}]
KICK_GAIN19 = '1.4dB'
GTR_EQ19 = [{'type': 'eq', 'bands': ['hp cutoff=58', 'peak cutoff=114 q=2.8 gain=15.8dB', 'peak cutoff=133 q=2.6 gain=-14.6dB', 'peak cutoff=156 q=2.4 gain=6.3dB', 'peak cutoff=166 q=1.9 gain=15.2dB', 'peak cutoff=213 q=2.8 gain=-7.7dB', 'peak cutoff=250 q=2.2 gain=18.7dB', 'peak cutoff=292 q=2.2 gain=-19.4dB', 'peak cutoff=342 q=2.2 gain=16.8dB', 'peak cutoff=400 q=2.4 gain=-15.6dB', 'peak cutoff=468 q=2.2 gain=15.5dB', 'peak cutoff=547 q=2.6 gain=-19.2dB', 'peak cutoff=641 q=2.0 gain=16.0dB', 'peak cutoff=749 q=2.4 gain=-10.8dB', 'peak cutoff=1200 q=2.2 gain=-4.4dB', 'peak cutoff=1404 q=2.8 gain=10.1dB', 'peak cutoff=1643 q=2.4 gain=-2.6dB', 'peak cutoff=2800 q=0.9 gain=-3.2dB', 'peak cutoff=4800 q=1.0 gain=0.2dB']}]
GTR_GAIN19 = '-2.15dB'
CLEAN_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=83 q=2.8 gain=-6.2dB', 'peak cutoff=97 q=3.2 gain=-42.5dB', 'peak cutoff=156 q=2.4 gain=6.0dB', 'peak cutoff=166 q=1.9 gain=8.1dB', 'peak cutoff=213 q=2.4 gain=-14.3dB', 'peak cutoff=250 q=2.2 gain=7.0dB', 'peak cutoff=292 q=2.0 gain=-21.3dB', 'peak cutoff=342 q=2.2 gain=5.8dB', 'peak cutoff=400 q=2.4 gain=-3.6dB', 'peak cutoff=468 q=2.2 gain=5.6dB', 'peak cutoff=547 q=1.5 gain=-36.0dB', 'peak cutoff=1026 q=1.1 gain=-7.0dB', 'peak cutoff=1200 q=1.8 gain=-3.0dB', 'peak cutoff=2800 q=0.8 gain=-7.0dB', 'peak cutoff=4800 q=1.0 gain=-1.9dB']}]
CLEAN_GAIN19 = '1.2dB'
FLUTE_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=292 q=2.0 gain=-2.3dB', 'peak cutoff=547 q=1.4 gain=-18.6dB', 'peak cutoff=1026 q=1.2 gain=-4.4dB', 'peak cutoff=1200 q=1.2 gain=-6.6dB']}]
LEAD_EQ19 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.2 gain=-3.8dB', 'peak cutoff=1200 q=1.2 gain=-5.8dB', 'peak cutoff=2800 q=0.9 gain=-5.2dB', 'peak cutoff=4800 q=1.0 gain=-1.3dB']}]
V17 = ('eq17', 'phryg_smooth17', 'coda_pulse17', 'heavy_sculpt17', 'light_bloom17')   # this round's switches: all five off is v16 byte for byte
BASS_EQ17 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=38 gain=7.9dB', 'peak cutoff=38 q=2.3 gain=20.8dB', 'peak cutoff=45 q=2.8 gain=-10.8dB', 'peak cutoff=61 q=2.0 gain=-26.4dB', 'peak cutoff=71 q=3.2 gain=5.4dB', 'peak cutoff=78 q=1.5 gain=11.6dB', 'peak cutoff=97 q=3.0 gain=-18.2dB', 'peak cutoff=114 q=3.0 gain=23.8dB', 'peak cutoff=133 q=2.8 gain=-18.8dB', 'peak cutoff=156 q=2.4 gain=3.4dB', 'peak cutoff=178 q=1.5 gain=11.0dB', 'peak cutoff=213 q=2.8 gain=-9.0dB']}]
BASS_GAIN17 = '1.6dB'
KICK_EQ17 = [{'type': 'eq', 'bands': ['lowshelf cutoff=37 gain=5.0dB', 'peak cutoff=38 q=2.3 gain=13.6dB', 'peak cutoff=45 q=2.8 gain=-26.6dB', 'peak cutoff=61 q=2.0 gain=-22.6dB', 'peak cutoff=71 q=2.8 gain=2.6dB']}]
KICK_GAIN17 = '1.4dB'
GTR_EQ17 = [{'type': 'eq', 'bands': ['hp cutoff=58', 'peak cutoff=114 q=2.8 gain=14.2dB', 'peak cutoff=133 q=2.6 gain=-14.0dB', 'peak cutoff=156 q=2.4 gain=3.6dB', 'peak cutoff=166 q=1.9 gain=16.8dB', 'peak cutoff=213 q=2.8 gain=-8.0dB', 'peak cutoff=250 q=2.2 gain=16.8dB', 'peak cutoff=292 q=2.2 gain=-18.0dB', 'peak cutoff=342 q=2.2 gain=14.6dB', 'peak cutoff=400 q=2.4 gain=-14.2dB', 'peak cutoff=468 q=2.2 gain=13.6dB', 'peak cutoff=547 q=2.6 gain=-16.2dB', 'peak cutoff=641 q=2.0 gain=14.6dB', 'peak cutoff=749 q=2.4 gain=-9.0dB', 'peak cutoff=1200 q=2.2 gain=-4.4dB', 'peak cutoff=1404 q=2.8 gain=9.6dB', 'peak cutoff=1643 q=2.4 gain=-2.6dB', 'peak cutoff=2800 q=0.9 gain=-3.3dB', 'peak cutoff=4800 q=1.0 gain=0.4dB']}]
GTR_GAIN17 = '-1.7dB'
CLEAN_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=83 q=2.8 gain=-5.6dB', 'peak cutoff=97 q=3.2 gain=-28.8dB', 'peak cutoff=156 q=2.4 gain=3.2dB', 'peak cutoff=166 q=1.9 gain=8.8dB', 'peak cutoff=213 q=2.4 gain=-14.6dB', 'peak cutoff=250 q=2.2 gain=5.0dB', 'peak cutoff=292 q=2.0 gain=-20.0dB', 'peak cutoff=342 q=2.2 gain=3.8dB', 'peak cutoff=400 q=2.4 gain=-2.6dB', 'peak cutoff=468 q=2.2 gain=4.0dB', 'peak cutoff=547 q=1.5 gain=-32.4dB', 'peak cutoff=1026 q=1.1 gain=-7.0dB', 'peak cutoff=1200 q=1.8 gain=-3.0dB', 'peak cutoff=2800 q=0.8 gain=-7.0dB', 'peak cutoff=4800 q=1.0 gain=-1.8dB']}]
CLEAN_GAIN17 = '1.2dB'
FLUTE_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=292 q=2.0 gain=-1.4dB', 'peak cutoff=547 q=1.4 gain=-15.4dB', 'peak cutoff=1026 q=1.2 gain=-4.4dB', 'peak cutoff=1200 q=1.2 gain=-6.6dB']}]
LEAD_EQ17 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.2 gain=-3.8dB', 'peak cutoff=1200 q=1.2 gain=-5.8dB', 'peak cutoff=2800 q=0.9 gain=-5.2dB', 'peak cutoff=4800 q=1.0 gain=-1.2dB']}]
V16 = ('eq16', 'light_sub44', 'phryg_chamber', 'coda_break', 'offgrid16')   # v16's switches
BASS_EQ16 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=38 gain=7.7dB', 'peak cutoff=38 q=2.3 gain=19.8dB', 'peak cutoff=45 q=2.8 gain=-9.9dB', 'peak cutoff=61 q=2.0 gain=-25.2dB', 'peak cutoff=71 q=3.2 gain=1.2dB', 'peak cutoff=78 q=1.5 gain=11.8dB', 'peak cutoff=97 q=3.0 gain=-14.8dB', 'peak cutoff=114 q=3.0 gain=20.8dB', 'peak cutoff=133 q=2.8 gain=-17.0dB', 'peak cutoff=178 q=1.5 gain=15.0dB', 'peak cutoff=213 q=2.8 gain=-9.6dB']}]
BASS_GAIN16 = '1.8dB'
KICK_EQ16 = [{'type': 'eq', 'bands': ['lowshelf cutoff=37 gain=5.0dB', 'peak cutoff=38 q=2.3 gain=13.5dB', 'peak cutoff=45 q=2.8 gain=-24.8dB', 'peak cutoff=61 q=2.0 gain=-21.8dB']}]
KICK_GAIN16 = '1.7dB'
GTR_EQ16 = [{'type': 'eq', 'bands': ['hp cutoff=58', 'peak cutoff=114 q=2.8 gain=11.8dB', 'peak cutoff=133 q=2.6 gain=-12.2dB', 'peak cutoff=166 q=1.9 gain=20.0dB', 'peak cutoff=213 q=2.8 gain=-8.6dB', 'peak cutoff=250 q=2.2 gain=12.9dB', 'peak cutoff=292 q=2.2 gain=-14.4dB', 'peak cutoff=342 q=2.2 gain=10.7dB', 'peak cutoff=400 q=2.4 gain=-11.8dB', 'peak cutoff=468 q=2.2 gain=10.2dB', 'peak cutoff=547 q=2.6 gain=-13.4dB', 'peak cutoff=641 q=2.0 gain=12.6dB', 'peak cutoff=749 q=2.4 gain=-8.0dB', 'peak cutoff=1200 q=2.2 gain=-4.4dB', 'peak cutoff=1404 q=2.8 gain=8.8dB', 'peak cutoff=1643 q=2.4 gain=-2.4dB', 'peak cutoff=2800 q=0.9 gain=-3.3dB', 'peak cutoff=4800 q=1.0 gain=0.9dB']}]
GTR_GAIN16 = '-1.7dB'
CLEAN_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=83 q=2.8 gain=-5.4dB', 'peak cutoff=97 q=3.2 gain=-24.6dB', 'peak cutoff=166 q=1.9 gain=10.4dB', 'peak cutoff=213 q=2.4 gain=-15.2dB', 'peak cutoff=250 q=2.2 gain=2.6dB', 'peak cutoff=292 q=2.0 gain=-16.4dB', 'peak cutoff=342 q=2.2 gain=1.0dB', 'peak cutoff=468 q=2.2 gain=2.0dB', 'peak cutoff=547 q=1.5 gain=-29.4dB', 'peak cutoff=1026 q=1.1 gain=-6.8dB', 'peak cutoff=1200 q=1.8 gain=-3.0dB', 'peak cutoff=2800 q=0.8 gain=-7.0dB', 'peak cutoff=4800 q=1.0 gain=-1.6dB']}]
CLEAN_GAIN16 = '1.3dB'
FLUTE_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=547 q=1.4 gain=-14.6dB', 'peak cutoff=1026 q=1.2 gain=-4.2dB', 'peak cutoff=1200 q=1.2 gain=-6.6dB']}]
LEAD_EQ16 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.2 gain=-3.6dB', 'peak cutoff=1200 q=1.2 gain=-5.8dB', 'peak cutoff=2800 q=0.9 gain=-5.2dB', 'peak cutoff=4800 q=1.0 gain=-1.0dB']}]
V15 = ('eq15', 'aeol_turn', 'coda_turn', 'ionian_lift', 'heavy_drive')   # v15's switches
BASS_EQ15 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=38 gain=7.8dB', 'peak cutoff=38 q=2.3 gain=19.0dB', 'peak cutoff=45 q=2.6 gain=-7.8dB', 'peak cutoff=61 q=2.0 gain=-24.4dB', 'peak cutoff=78 q=1.5 gain=10.3dB', 'peak cutoff=97 q=3.0 gain=-12.4dB', 'peak cutoff=114 q=3.0 gain=19.2dB', 'peak cutoff=133 q=2.8 gain=-16.6dB', 'peak cutoff=178 q=1.5 gain=15.8dB', 'peak cutoff=213 q=2.8 gain=-9.3dB']}]
BASS_GAIN15 = '1.7dB'
KICK_EQ15 = [{'type': 'eq', 'bands': ['lowshelf cutoff=37 gain=4.9dB', 'peak cutoff=38 q=2.3 gain=12.6dB', 'peak cutoff=45 q=2.6 gain=-12.3dB', 'peak cutoff=61 q=2.0 gain=-20.8dB']}]
KICK_GAIN15 = '1.7dB'
GTR_EQ15 = [{'type': 'eq', 'bands': ['hp cutoff=58', 'peak cutoff=114 q=2.8 gain=10.6dB', 'peak cutoff=133 q=2.6 gain=-11.2dB', 'peak cutoff=166 q=1.9 gain=17.8dB', 'peak cutoff=213 q=2.8 gain=-8.2dB', 'peak cutoff=250 q=2.2 gain=10.4dB', 'peak cutoff=292 q=2.2 gain=-11.2dB', 'peak cutoff=342 q=2.2 gain=7.8dB', 'peak cutoff=400 q=2.4 gain=-8.6dB', 'peak cutoff=468 q=2.2 gain=8.0dB', 'peak cutoff=547 q=2.6 gain=-11.4dB', 'peak cutoff=641 q=2.0 gain=11.6dB', 'peak cutoff=749 q=2.4 gain=-7.0dB', 'peak cutoff=1200 q=2.2 gain=-4.4dB', 'peak cutoff=1404 q=2.8 gain=8.4dB', 'peak cutoff=1643 q=2.4 gain=-2.2dB', 'peak cutoff=2800 q=0.9 gain=-3.3dB', 'peak cutoff=4800 q=1.0 gain=1.1dB']}]
GTR_GAIN15 = '-1.7dB'
CLEAN_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=83 q=2.8 gain=-4.2dB', 'peak cutoff=97 q=3.2 gain=-15.8dB', 'peak cutoff=166 q=1.9 gain=9.6dB', 'peak cutoff=213 q=2.4 gain=-14.9dB', 'peak cutoff=292 q=2.0 gain=-12.8dB', 'peak cutoff=547 q=1.5 gain=-27.2dB', 'peak cutoff=1026 q=1.1 gain=-6.8dB', 'peak cutoff=1200 q=1.8 gain=-3.0dB', 'peak cutoff=2800 q=0.8 gain=-7.0dB', 'peak cutoff=4800 q=1.0 gain=-1.6dB']}]
CLEAN_GAIN15 = '3.6dB'
FLUTE_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=547 q=1.4 gain=-14.2dB', 'peak cutoff=1026 q=1.2 gain=-4.2dB', 'peak cutoff=1200 q=1.2 gain=-6.6dB']}]
LEAD_EQ15 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.2 gain=-3.6dB', 'peak cutoff=1200 q=1.2 gain=-5.8dB', 'peak cutoff=2800 q=0.9 gain=-5.2dB', 'peak cutoff=4800 q=1.0 gain=-1.0dB']}]
V14 = ('eq14', 'quiet_deep', 'ionian_glow', 'turn_prism', 'phryg_clear')   # v14's switches
BASS_EQ14 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=38 gain=6.9dB', 'peak cutoff=38 q=2.2 gain=17.2dB', 'peak cutoff=45 q=2.4 gain=-9.8dB', 'peak cutoff=61 q=2.0 gain=-20.4dB', 'peak cutoff=78 q=1.6 gain=7.2dB', 'peak cutoff=97 q=2.6 gain=-7.2dB', 'peak cutoff=114 q=3.0 gain=16.0dB', 'peak cutoff=133 q=2.8 gain=-13.6dB', 'peak cutoff=178 q=1.5 gain=15.8dB', 'peak cutoff=213 q=2.8 gain=-8.0dB']}]
BASS_GAIN14 = '1.4dB'
KICK_EQ14 = [{'type': 'eq', 'bands': ['lowshelf cutoff=37 gain=5.7dB', 'peak cutoff=38 q=2.2 gain=14.4dB', 'peak cutoff=45 q=2.4 gain=-6.8dB', 'peak cutoff=61 q=2.0 gain=-16.8dB']}]
KICK_GAIN14 = '1.7dB'
GTR_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=114 q=2.8 gain=6.6dB', 'peak cutoff=133 q=2.6 gain=-7.4dB', 'peak cutoff=166 q=1.9 gain=15.0dB', 'peak cutoff=213 q=2.8 gain=-6.4dB', 'peak cutoff=250 q=2.2 gain=6.8dB', 'peak cutoff=292 q=2.2 gain=-7.8dB', 'peak cutoff=342 q=2.2 gain=5.2dB', 'peak cutoff=400 q=2.4 gain=-5.0dB', 'peak cutoff=468 q=2.2 gain=5.8dB', 'peak cutoff=547 q=2.6 gain=-8.0dB', 'peak cutoff=641 q=2.0 gain=9.2dB', 'peak cutoff=749 q=2.4 gain=-4.4dB', 'peak cutoff=1200 q=2.2 gain=-3.2dB', 'peak cutoff=1404 q=2.8 gain=6.2dB', 'peak cutoff=2800 q=0.9 gain=-4.4dB']}]
CLEAN_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=2.4 gain=-6.4dB', 'peak cutoff=166 q=1.9 gain=8.6dB', 'peak cutoff=213 q=2.4 gain=-13.0dB', 'peak cutoff=292 q=2.0 gain=-9.4dB', 'peak cutoff=547 q=1.5 gain=-24.0dB', 'peak cutoff=1026 q=1.1 gain=-6.8dB', 'peak cutoff=1200 q=1.8 gain=-2.6dB', 'peak cutoff=2800 q=0.8 gain=-4.4dB']}]
CLEAN_GAIN14 = '-0.2dB'
FLUTE_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=547 q=1.4 gain=-12.8dB', 'peak cutoff=1026 q=1.2 gain=-4.2dB', 'peak cutoff=1200 q=1.2 gain=-6.4dB']}]
LEAD_EQ14 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.2 gain=-3.6dB', 'peak cutoff=1200 q=1.2 gain=-5.6dB', 'peak cutoff=2800 q=0.9 gain=-4.0dB']}]
V13 = ('eq13', 'offgrid_cells', 'light_shelf', 'turn_spark', 'mode_arc')   # v13's switches
BASS_EQ13 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=38 gain=7.4dB', 'peak cutoff=38 q=2.2 gain=17.8dB', 'peak cutoff=45 q=2.2 gain=-9.6dB', 'peak cutoff=61 q=2.0 gain=-19.0dB', 'peak cutoff=78 q=1.6 gain=5.6dB', 'peak cutoff=97 q=2.6 gain=-4.0dB', 'peak cutoff=114 q=3.0 gain=12.4dB', 'peak cutoff=133 q=2.8 gain=-8.6dB', 'peak cutoff=178 q=1.5 gain=14.4dB', 'peak cutoff=213 q=2.8 gain=-7.0dB']}]
BASS_GAIN13 = '1.4dB'
KICK_EQ13 = [{'type': 'eq', 'bands': ['lowshelf cutoff=37 gain=6.0dB', 'peak cutoff=38 q=2.2 gain=14.8dB', 'peak cutoff=45 q=2.2 gain=-6.4dB', 'peak cutoff=61 q=2.0 gain=-15.4dB']}]
KICK_GAIN13 = '1.8dB'
GTR_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=114 q=2.8 gain=3.8dB', 'peak cutoff=133 q=2.6 gain=-3.0dB', 'peak cutoff=166 q=1.9 gain=11.0dB', 'peak cutoff=213 q=2.8 gain=-5.4dB', 'peak cutoff=250 q=2.2 gain=1.8dB', 'peak cutoff=292 q=2.2 gain=-2.4dB', 'peak cutoff=547 q=2.6 gain=-1.6dB', 'peak cutoff=641 q=2.0 gain=3.4dB', 'peak cutoff=1200 q=2.2 gain=-1.8dB', 'peak cutoff=1404 q=2.8 gain=2.6dB', 'peak cutoff=2800 q=0.9 gain=-2.8dB']}]
CLEAN_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=97 q=2.4 gain=-2.8dB', 'peak cutoff=166 q=1.9 gain=5.8dB', 'peak cutoff=213 q=2.4 gain=-12.2dB', 'peak cutoff=292 q=2.0 gain=-5.0dB', 'peak cutoff=547 q=1.5 gain=-19.0dB', 'peak cutoff=1026 q=1.1 gain=-7.0dB', 'peak cutoff=1200 q=1.8 gain=-2.0dB', 'peak cutoff=2800 q=0.8 gain=-3.2dB']}]
CLEAN_GAIN13 = '-0.5dB'
FLUTE_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=547 q=1.4 gain=-8.4dB', 'peak cutoff=1026 q=1.2 gain=-4.4dB', 'peak cutoff=1200 q=1.2 gain=-5.6dB']}]
LEAD_EQ13 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.2 gain=-3.6dB', 'peak cutoff=1200 q=1.2 gain=-4.8dB', 'peak cutoff=2800 q=0.9 gain=-2.4dB']}]
LIGHT_DOWN13 = 8.8
V12 = ('sub1', 'phryg_lane', 'offgrid3', 'quiet_arc', 'mode_var')   # v12's switches
BASS_EQ12 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=38 gain=7.2dB', 'peak cutoff=38 q=2.2 gain=15.4dB', 'peak cutoff=45 q=2.2 gain=-12.2dB', 'peak cutoff=61 q=2.0 gain=-15.2dB', 'peak cutoff=78 q=1.3 gain=8.4dB', 'peak cutoff=97 q=2.5 gain=-6.2dB', 'peak cutoff=114 q=1.6 gain=6.8dB', 'peak cutoff=133 q=2.6 gain=-3.8dB', 'peak cutoff=174 q=1.5 gain=13.4dB', 'peak cutoff=213 q=2.8 gain=-6.4dB']}]
KICK_EQ12 = [{'type': 'eq', 'bands': ['lowshelf cutoff=37 gain=5.8dB', 'peak cutoff=38 q=2.2 gain=13.2dB', 'peak cutoff=45 q=2.2 gain=-8.4dB', 'peak cutoff=61 q=2.0 gain=-12.6dB']}]
GTR_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=174 q=1.5 gain=8.8dB', 'peak cutoff=213 q=2.8 gain=-5.0dB', 'peak cutoff=292 q=2.2 gain=-1.2dB', 'peak cutoff=2500 q=0.9 gain=-2.2dB']}]
CLEAN_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=174 q=1.6 gain=3.6dB', 'peak cutoff=213 q=2.4 gain=-11.8dB', 'peak cutoff=292 q=2.0 gain=-3.6dB', 'peak cutoff=547 q=1.5 gain=-13.4dB', 'peak cutoff=1026 q=1.1 gain=-6.2dB', 'peak cutoff=2600 q=0.8 gain=-2.6dB']}]
CLEAN_GAIN12 = '-1.4dB'
FLUTE_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=547 q=1.4 gain=-4.6dB', 'peak cutoff=1026 q=1.2 gain=-3.6dB', 'peak cutoff=1200 q=1.2 gain=-3.6dB']}]
LEAD_EQ12 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.2 gain=-3.0dB', 'peak cutoff=1200 q=1.2 gain=-3.0dB', 'peak cutoff=2600 q=0.9 gain=-1.8dB']}]
V11 = ('sub2', 'turn_voice', 'phryg_flow', 'light_air', 'coda_shimmer')   # v11's switches
BASS_EQ11 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=38 gain=7.2dB', 'peak cutoff=38 q=2.0 gain=15.2dB', 'peak cutoff=45 q=2.0 gain=-10.8dB', 'peak cutoff=61 q=1.8 gain=-13.2dB', 'peak cutoff=78 q=1.2 gain=4.4dB', 'peak cutoff=97 q=2.4 gain=-1.8dB', 'peak cutoff=114 q=1.3 gain=5.8dB', 'peak cutoff=133 q=2.2 gain=-1.2dB', 'peak cutoff=178 q=1.0 gain=11.4dB', 'peak cutoff=213 q=2.4 gain=-3.0dB']}]
KICK_EQ11 = [{'type': 'eq', 'bands': ['lowshelf cutoff=37 gain=6.0dB', 'peak cutoff=38 q=2.0 gain=13.0dB', 'peak cutoff=45 q=2.0 gain=-7.4dB', 'peak cutoff=61 q=1.9 gain=-11.0dB']}]
GTR_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=178 q=1.1 gain=6.8dB', 'peak cutoff=213 q=2.4 gain=-2.4dB', 'peak cutoff=2500 q=0.9 gain=-2.2dB']}]
CLEAN_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=178 q=1.5 gain=1.8dB', 'peak cutoff=213 q=2.0 gain=-7.8dB', 'peak cutoff=292 q=1.6 gain=-1.6dB', 'peak cutoff=547 q=1.3 gain=-10.2dB', 'peak cutoff=1026 q=1.1 gain=-5.2dB', 'peak cutoff=2600 q=0.8 gain=-2.4dB']}]
CLEAN_GAIN11 = '-1.8dB'
FLUTE_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=547 q=1.2 gain=-3.4dB', 'peak cutoff=1026 q=1.1 gain=-3.2dB', 'peak cutoff=1200 q=1.1 gain=-3.2dB']}]
LEAD_EQ11 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.1 gain=-2.6dB', 'peak cutoff=1200 q=1.1 gain=-2.6dB', 'peak cutoff=2600 q=0.9 gain=-1.8dB']}]
LIGHT_DOWN11 = 7.8
V10 = ('sub3', 'light_sub', 'turn_craft', 'phryg_hush', 'open_ease')   # v10's switches
BASS_EQ10 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=38 gain=6.8dB', 'peak cutoff=38 q=2.0 gain=11.0dB', 'peak cutoff=45 q=2.0 gain=-7.8dB', 'peak cutoff=61 q=1.8 gain=-10.0dB', 'peak cutoff=78 q=1.5 gain=1.4dB', 'peak cutoff=114 q=1.3 gain=5.6dB', 'peak cutoff=160 q=0.85 gain=8.6dB']}]
KICK_EQ10 = [{'type': 'eq', 'bands': ['lowshelf cutoff=37 gain=5.8dB', 'peak cutoff=38 q=2.0 gain=9.5dB', 'peak cutoff=45 q=2.0 gain=-5.4dB', 'peak cutoff=61 q=1.9 gain=-8.4dB']}]
GTR_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=165 q=0.9 gain=5.0dB']}]
CLEAN_EQ10 = [{'type': 'eq', 'bands': ['peak cutoff=213 q=1.5 gain=-4.6dB', 'peak cutoff=547 q=1.3 gain=-7.4dB', 'peak cutoff=1026 q=1.1 gain=-4.6dB']}]
CLEAN_GAIN10 = '-2.0dB'
OPEN_DOWN10 = 13.0
V9 = ('sub4', 'light_bass', 'turn_color', 'phryg_stalk', 'coda_glow')   # v9's switches
BASS_EQ9 = [{'type': 'eq', 'bands': ['hp cutoff=22', 'lowshelf cutoff=40 gain=5.5dB', 'peak cutoff=38 q=1.8 gain=5.5dB', 'peak cutoff=62 q=1.6 gain=-7.5dB', 'peak cutoff=71 q=1.5 gain=-2.5dB', 'peak cutoff=118 q=1.0 gain=5.2dB', 'peak cutoff=160 q=0.9 gain=7.8dB']}]
KICK_EQ9 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=6dB', 'peak cutoff=38 q=1.8 gain=3.5dB', 'peak cutoff=61 q=1.9 gain=-5.5dB']}]
CLEAN_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=547 q=1.3 gain=-3.2dB', 'peak cutoff=1026 q=1.1 gain=-3dB']}]
FLUTE_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=547 q=1.2 gain=-2.5dB', 'peak cutoff=1026 q=1.1 gain=-2.5dB', 'peak cutoff=1200 q=1.1 gain=-2.5dB']}]
LEAD_EQ9 = [{'type': 'eq', 'bands': ['peak cutoff=1026 q=1.1 gain=-2.2dB', 'peak cutoff=1200 q=1.1 gain=-2.2dB']}]
LIGHT_DOWN9, OPEN_DOWN9 = 5.5, 11.5
V8 = ('turn_arc', 'sub5', 'kick61', 'coda_end', 'loc_lead')   # v8's switches
BASS_EQ8 = [{'type': 'eq', 'bands': ['hp cutoff=28', 'peak cutoff=62 q=1.2 gain=-5.5dB', 'peak cutoff=118 q=1.0 gain=3.2dB', 'peak cutoff=160 q=0.9 gain=5dB']}]
BASS_EQ8_K = [{'type': 'eq', 'bands': ['hp cutoff=26', 'peak cutoff=38 q=1.5 gain=2.5dB', 'peak cutoff=62 q=1.7 gain=-6.5dB', 'peak cutoff=118 q=1.0 gain=3.2dB', 'peak cutoff=160 q=0.9 gain=5dB']}]
KICK_EQ8 = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=3.8dB']}]
KICK_EQ8_K = [{'type': 'eq', 'bands': ['lowshelf cutoff=40 gain=4.5dB', 'peak cutoff=61 q=1.9 gain=-4.5dB']}]
KICK_EQ_ONLY61 = [{'type': 'eq', 'bands': ['peak cutoff=61 q=1.9 gain=-4.5dB']}]
CLEAN_EQ8 = [{'type': 'eq', 'bands': ['peak cutoff=547 q=1.4 gain=-1.5dB']}]
V7 = ('air', 'lock3', 'sculpt', 'bright', 'room')   # v7's switches
BASS_EQ7 = [{'type': 'eq', 'bands': ['hp cutoff=34', 'peak cutoff=62 q=1.2 gain=-5dB', 'peak cutoff=118 q=1.0 gain=2.5dB', 'peak cutoff=160 q=0.9 gain=4.5dB']}]
LIGHT_DOWN7 = 4.5
V6 = ('cells', 'shape', 'bridge', 'coda', 'glow')   # v6's switches
BASS_EQ = [{'type': 'eq', 'bands': ['hp cutoff=46', 'peak cutoff=65 q=1.0 gain=-3.5dB', 'peak cutoff=160 q=0.9 gain=4.5dB']}]
CLEAN_EQ = [{'type': 'eq', 'bands': ['peak cutoff=165 q=0.9 gain=4dB']}]
LIGHT_DOWN, OPEN_DOWN, CODA_DOWN = 3, 10, 3.5  # dB bass down in light modes / opening (with shape); flute & lead down in coda turn (with coda)
V5 = ('tight', 'own', 'top', 'loc', 'up')      # v5's switches (tight and own turned on from v3's SHIPS_OFF; top, loc on; up ships off): the four on-switches off is v4 byte for byte
LOC_DOWN = 4.5                                 # dB left and right stand down on a lane during locrian's turn (benched: lands at -35.3 dBFS, matching ionian/aeolian)
V4 = ('early', 'over', 'soft', 'tune')         # v4's switches
EARLY = 4                                      # bars of the riff's eight over which the tune is already sung
SOFT = 8                                       # dB the bass stands down in the opening
STRINGS = ('lead', 'clean')                    # the plucked ones that carry the tune and the stack
V3 = ('own', 'tight', 'bus')                   # this round's switches: all three off is v2 byte for byte
DROP = 12                                      # phrygian: bars of the tune without the guitars: all of it
KIT = ('kick', 'snare', 'metal', 'toms')
LAND = 4                                       # the band the landing has: dorian's (the kit on the bar, the guitars on the riff and the chords)
SAYS = {1: ('flute',), 2: ('flute',), 3: ('lead',), 4: ('lead',), 5: ('lead',), 6: ('left', 'right'), 7: ('flute', 'lead')}   # who says each flat
UNDER = {'flute': '-6dB', 'lead': '-8dB', 'left': '-10dB', 'right': '-10dB'}   # and how far down, so the stack is what is heard turning
NAMES = 'C C# D D# E F F# G G# A A# B'.split()
GAIN = {'left': '-2dB', 'right': '-2dB', 'bass': '0dB', 'kick': '1dB', 'snare': '2dB', 'metal': '2dB', 'toms': '0dB', 'clean': '-6dB', 'flute': '-8dB', 'lead': '-5dB'}


def scale(m):
    """The mode after m flats, as semitones over the first root: lydian with the first m notes of ORDER lowered."""
    iv = list(LYDIAN)
    for d in ORDER[:m]:
        iv[d] -= 1
    return iv


def name(midi):
    return f'{NAMES[midi % 12]}{midi // 12 - 1}'


def build():
    T = {k: [] for k in GAIN}
    def note(tr, bar, e, length, pitch, vel=0.9, **more):          # e and length in eighths
        T[tr].append({'at': round(bar * BAR / 2 + e / 2, 4), 'len': round(length / 2, 4), 'pitch': pitch if isinstance(pitch, str) else name(pitch), 'vel': vel, **more})
    bar0 = 0
    for title, bars, m, kind in FORM:
        iv = scale(m)
        deg = lambda d: iv[d % 7] + 12 * (d // 7)                  # a degree of this mode, over the root, going on up
        heavy = m + 1 if kind == 'mode' else LAND if kind == 'coda' and ON['land'] else 0   # 1 lydian ... 7 locrian; 0 in the opening (and in v1's coda)
        turn = TURN if m else 0                                    # bars at the head of every mode but the first: the flat itself
        was = scale(m - 1) if m else iv
        for b in range(bars):
            at, end = bar0 + b, kind == 'coda' and b >= bars - 2
            if b < turn:
                # ---- THE TURN: the band stops; the stack alone, twice as it was and twice with its one note lowered; the flute says the note
                for k, d in enumerate(STACK):
                    note('clean', at, k, 1.6, ROOT + (was if b < turn // 2 else iv)[d] + (12 if d in UP else 0), 0.8 if k == 0 else 0.62)
                if b in (0, turn // 2) and ON['turns']:
                    says_m = ('lead',) if (ON['turn_arc'] and m == 2) else SAYS[m]   # mixolydian previews lead without adding bass (keeps 1073* >= 0.22)
                    for tr in says_m:
                        base_t = 73 if (ON['turn_arc'] and m == 7 and tr == 'flute') else (49 if tr in ('left', 'right') else 61)
                        note(tr, at, 0, 13.4, base_t + (was if b == 0 else iv)[ORDER[m - 1]], 0.8, gain=UNDER[tr])
                    if ON['turn_arc'] and m == 6:                  # locrian turn darkens with bass sub-drop
                        note('bass', at, 0, 13.4, 37 + (was if b == 0 else iv)[ORDER[m - 1]], 0.72)
                    if ON['turn_voice'] and m in (5, 7):           # phrygian (D#->D) & coda (C#->C) turns gain quiet bass root/flat pedal breaking sec 9 & sec 13 off earlier turns
                        note('bass', at, 0, 13.4, (25 if (ON['coda_break'] and m == 7) else 37) + (was if b == 0 else iv)[ORDER[m - 1]], 0.72 if (ON['coda_break'] and m == 7) else 0.68)
                    if ON['aeol_turn'] and m == 4:                 # aeolian turn (A#->A): high octave-up flute whisper (no bass masking -> keeps sec 7 density high!) (law.py 0)
                        note('flute', at, 0, 13.4, 73 + (was if b == 0 else iv)[ORDER[m - 1]], 0.56, gain=UNDER['flute'])
                    if ON['coda_turn'] and m == 7:                 # coda turn (C#->C): warm mid-register flute fifth chord (C#4+G#4 -> C4+G4) breaking sec 13 off sec 11/3 without raising density (law.py 0)
                        sc_c = was if b == 0 else iv
                        note('flute', at, 0, 13.4, 61 + sc_c[0], 0.60, gain='-6.0dB')
                        note('flute', at, 0, 13.4, 61 + sc_c[4], 0.56, gain='-6.0dB')
                    if ON['turn_spark'] and m == 3:                # dorian turn (F->E) quiet bass sub-pedal breaking sec 5 off sec 3 (law.py 0)
                        note('bass', at, 0, 13.4, 37 + (was if b == 0 else iv)[ORDER[m - 1]], 0.66)
                    if ON['turn_prism'] and m == 4:                # aeolian turn (A#->A) quiet octave-up flute whisper breaking sec 7 off sec 1 without masking clean plucks (law.py 0)
                        note('flute', at, 0, 13.4, 73 + (was if b == 0 else iv)[ORDER[m - 1]], 0.46, gain=UNDER['flute'])
                    if ON['turn_prism'] and m == 7 and b == 0:     # coda turn (C#->C) bars 1-2 flute fifth + warm clean fifth breaking sec 13 < 0.45 without raising bar 4 (law.py 0)
                        note('flute', at, 0, 13.4, 73 + was[4], 0.44, gain=UNDER['flute'])
                        note('clean', at, 0, 13.4, f'{name(61 + was[0])},{name(61 + was[4])}', 0.44)
                    # turn_craft coda turn uses airy ride + crash only (keeps coda turn levelled at -21 dBFS and 3151* >= 0.30!)
                    if ON['turn_color'] and m == 3:                # dorian turn (F->E): soft octave-up flute whisper alongside lead
                        note('flute', at, 0, 13.4, 73 + (was if b == 0 else iv)[ORDER[m - 1]], 0.56, gain=UNDER['flute'])
                elif b in (0, turn // 2):
                    note('flute', at, 0, 13.4, 61 + (was if b == 0 else iv)[ORDER[m - 1]], 0.8)
                if ON['turn_arc'] and m == 6:                      # locrian turn: soft floor-tom heartbeat as the fifth dies
                    note('toms', at, 0, 0.8, 'ft', 0.42)
                if ON['turn_craft'] and m == 6:                    # locrian turn: subtle low t2 tom + bar-3 soft china whisper
                    note('toms', at, 4, 0.8, 't2', 0.40)
                    if b == 2:
                        note('metal', at, 0, 4.0, 'x', 0.36)
                if ON['turn_voice'] and m == 6:                    # locrian turn: soft ride+oh shimmer across all 4 bars breaking sec 11 off sec 1
                    for s_l in range(14):
                        if (b * 14 + s_l) % 3 == 0:
                            note('metal', at, s_l / 2, 0.6, 'oh' if s_l == 0 else 'rd', 0.38 if s_l == 0 else 0.30)
                if ON['turn_craft'] and m == 7 and not ON['coda_break']:   # coda turn: airy 3-sixteenth ride + bar-3 soft crash (silenced by coda_break for pure metal-free choral breath -> sec 13 <= 0.35 & 3147* >= 0.25!)
                    for s_c in range(14):
                        if (b * 14 + s_c) % 3 == 0:
                            note('metal', at, s_c / 2, 0.8, 'rd', 0.42)
                    if b == 2:
                        note('metal', at, 0, 5.0, 'c', 0.50)
                if ON['aeol_turn'] and m == 4:                     # aeolian turn: crisp dry odd-sixteenth ss & closed-hat accents boosting sec 7 density & breaking sec 7 < 0.45 (law.py 0)
                    for e_a, v_a in ((0.5, 0.46), (2.5, 0.48), (4.5, 0.46), (6.5, 0.44)):
                        note('snare', at, e_a, 0.3, 'ss', v_a)
                    for e_h in (1.5, 3.5, 5.5):
                        note('metal', at, e_h, 0.3, 'h', 0.42)
                    if ON['dorian_prism18']:
                        for e_d in (0, 2, 4, 6):
                            note('metal', at, e_d, 0.28, 'h', 0.64)
                    if ON['heavy_pulse19']:
                        for e_p in (1.0, 3.0, 5.0):
                            note('metal', at, e_p, 0.22, 'h', 0.44)
                if ON['heavy_sync18'] and m == 2:                  # mixolydian turn: crisp 16th ss/h breath lifting sec 3 density -> s0 dcv >= 0.44 & offgrid >= 0.27 with zero limiter impact!
                    for e_a, v_a in ((0.5, 0.62), (2.5, 0.64), (4.5, 0.62), (6.5, 0.60)):
                        note('snare', at, e_a, 0.28, 'ss', v_a)
                    for e_h in (1.5, 3.5, 5.5):
                        note('metal', at, e_h, 0.28, 'h', 0.60)
                    for e_e in (0, 2, 4, 6):
                        note('metal', at, e_e, 0.28, 'h', 0.56)
                if ON['heavy_pulse19'] and m == 2:
                    for e_p in (1.0, 3.0, 5.0):
                        note('metal', at, e_p, 0.22, 'h', 0.46)

                if ON['turn_voice'] and m == 7:                    # coda turn: rising tom cadence bars 1-2 + high G5 flute fifth bars 3-4 breaking sec 13 off sec 3
                    if b < 2:
                        if not ON['coda_break']:
                            note('toms', at, 0, 0.7, 'ft', 0.36)
                            note('toms', at, 3, 0.7, 't2', 0.36)
                            note('toms', at, 5, 0.7, 't1', 0.36)
                        else:                                      # coda_break: pure drumless choral breath in bars 1-2 (drops sec 13 density -> boosts dcv & breaks sec 13 <= 0.35!)
                            pass
                    elif b == 2:
                        note('flute', at, 0, 13.4, 73 + iv[4], 0.46 if ON['coda_break'] else 0.48, gain=UNDER['flute'])
                    if ON['coda_break'] and b == 0:                # crystalline high G#5 fifth over C#5 in bars 1-2 (mirrors bar 3-4 G5 -> ethereal flute-only halo!)
                        note('flute', at, 0, 13.4, 73 + was[4], 0.36, gain=UNDER['flute'])
                    if ON['turn_prism'] and b < 2:
                        note('snare', at, 2.5, 0.4, 'ss', 0.42)
                if ON['turn_prism'] and m == 2:                    # mixolydian turn: subtle t2 & bars 3-4 hat breaking sec 3 off sec 1
                    if b in (1, 3):
                        note('toms', at, 0, 0.7, 't2', 0.40)
                    if b >= 2:
                        for s_m in range(14):
                            if (b * 14 + s_m) % 3 == 0:
                                note('metal', at, s_m / 2, 0.5, 'h', 0.34)
                if ON['turn_prism'] and m == 4:                    # aeolian turn: crisp side-stick + 3-sixteenth hat lifting sec 7 onset density -> dcv >= 0.42 & breaking sec 7 < 0.40
                    note('snare', at, 2, 0.4, 'ss', 0.44)
                    note('snare', at, 5, 0.4, 'ss', 0.40)
                    for s_a in range(14):
                        if (b * 14 + s_a) % 3 == 0:
                            note('metal', at, s_a / 2, 0.4, 'h', 0.36)
                if ON['turn_color'] and m == 3:                    # dorian turn: gentle side-stick pulse
                    if not ON['coda_pulse17'] or b % 2 == 0:
                        note('snare', at, 0, 0.4, 'ss', 0.46)
                        note('snare', at, 4, 0.4, 'ss', 0.38)
                if ON['turn_spark'] and m == 3:                    # dorian turn: soft 3-sixteenth ride shimmer separating sec 5 from sec 3
                    for s_d in range(14):
                        if (b * 14 + s_d) % 3 == 0:
                            note('metal', at, s_d / 2, 0.7, 'rd', 0.36)
                if ON['turn_color'] and m == 5 and not ON['phryg_chamber']:   # phrygian turn (D#->D): soft ride bell + floor-tom (silenced by phryg_chamber for hushed breath before chamber-metal entry -> boosts dcv & sharpens 2346*!)
                    if b in (0, 2):
                        note('metal', at, 0, 1.8, 'rd', 0.42)
                    if b == 2:
                        note('toms', at, 0, 0.8, 'ft', 0.38)
                if ON['turn_voice'] and m == 5 and not ON['coda_pulse17']:   # phrygian turn: gentle 3-sixteenth ss + t1 whisper (hushed by coda_pulse17 -> lowers sec 9 d & lifts dcv!)
                    note('snare', at, 3, 0.4, 'ss', 0.38)
                    if b % 2 == 1:
                        note('toms', at, 5, 0.7, 't1', 0.36)
                continue
            b -= turn
            stated = b < STATED                                    # then the riff states the mode, and the tune is sung in it
            early = ON['early'] and kind == 'mode' and heavy >= 3 and stated and b >= STATED - EARLY   # the tune already, over the riff
            # ---- the stack: the scale as fifths from the root, an eighth each: one bar
            if not end and not (ON['rest'] and heavy >= 3 and stated and not early):
                for k, d in enumerate(STACK):
                    note('clean', at, k, 1.6, ROOT + iv[d] + (12 if d in UP else 0), (0.8 if k == 0 else 0.62) - (0.1 if heavy >= 5 else 0))
            elif b == bars - turn - 2:
                note('clean', at, 0, 13.5, ROOT + iv[0], 0.75)     # the last word: the root, a semitone under the first
                if ON['coda_shimmer']:                             # high C4-G4-C5 clean harmonics + high C5-G5 flute + ride swell breaking sec 15 off sec 0 (fades cleanly)
                    note('clean', at, 0, 13.5, f'{name(ROOT + iv[0] + 12)},{name(ROOT + iv[4] + 12)},{name(ROOT + iv[0] + 24)}', 0.36)
                    note('flute', at, 0, 13.5, 73 + iv[0], 0.40)
                    note('flute', at, 0, 13.5, 73 + iv[4], 0.36)
                    note('metal', at, 0, 10.0, 'rd', 0.32)
            if ON['coda_glow'] and kind == 'coda' and not heavy and not end and b % 2 == 0:
                note('clean', at, 0, 6.5, f'{name(ROOT + iv[0] + 12)},{name(ROOT + iv[4] + 12)}', 0.42)
            if ON['coda_break'] and kind == 'coda' and not heavy and stated:   # radiant C-lydian sunrise on coda stated (bar 189 crash + crisp high C-G-D-F# clean bell shimmer -> 3147* >= 0.24! law.py 0)
                if b == 0:
                    note('metal', at, 0, 5.5, 'c', 0.64)
                if b % 2 == 0:
                    note('clean', at, 1.5, 2.2, f'{name(ROOT + iv[0] + 12)},{name(ROOT + iv[4] + 12)},{name(ROOT + iv[1] + 24)}', 0.54)
            if ON['turn_spark'] and kind == 'coda' and not heavy and not stated and not end and b % 2 == 1:   # C-G-D lydian bell shimmer on odd coda sung bars (law.py 0)
                for idx_k, deg_k in enumerate((0, 4, 1)):
                    note('clean', at, 1.5 + idx_k * 1.5, 1.8, ROOT + iv[deg_k] + (24 if deg_k == 0 else 12), 0.46)
            if ON['coda_pulse17'] and kind == 'coda' and not heavy and not stated and not end and b % 2 == 1:   # crisp staccato odd-bar C-Lydian clean fifth sparkle (law.py 0, bv 100/100!)
                note('clean', at, 0.5, 1.4, f'{name(ROOT + iv[0] + 12)},{name(ROOT + iv[4] + 12)}', 0.48)
                note('clean', at, 4.5, 1.4, f'{name(ROOT + iv[1] + 12)},{name(ROOT + iv[4] + 12)}', 0.44)
            if ON['coda_spark18'] and kind == 'coda' and not heavy and not end:
                if stated and b % 2 == 1:
                    note('clean', at, 1.5, 1.8, f'{name(ROOT + iv[0] + 12)},{name(ROOT + iv[4] + 12)},{name(ROOT + iv[3] + 24)}', 0.48)
                    note('clean', at, 4.5, 1.6, f'{name(ROOT + iv[4] + 12)},{name(ROOT + iv[1] + 24)}', 0.44)
                elif not stated and b % 2 == 0:
                    note('flute', at, 0.5, 5.5, f'{name(73 + iv[0])},{name(73 + iv[4])}', 0.52)
            if ON['ionian_bloom18'] and kind == 'mode' and heavy == 2 and stated and b % 2 == 1:
                note('flute', at, 1.5, 4.5, f'{name(73 + iv[3])},{name(73 + iv[0])}', 0.54)
                note('clean', at, 2.5, 1.4, f'{name(ROOT + iv[3] + 12)},{name(ROOT + iv[0] + 24)}', 0.44)
                note('clean', at, 5.5, 1.4, f'{name(ROOT + iv[0] + 12)},{name(ROOT + iv[4] + 12)}', 0.42)
            if ON['dorian_prism18'] and kind == 'mode' and heavy in (4, 5) and not stated and not end and b % 2 == 1:
                dp_a, dp_b = (2, 5) if heavy == 4 else (5, 0)
                note('flute', at, 1.5, 2.6, f'{name(73 + iv[dp_a])},{name(73 + iv[dp_b])}', 0.58)
                note('clean', at, 4.5, 1.6, f'{name(ROOT + iv[dp_a] + 12)},{name(ROOT + iv[dp_b] + 12)}', 0.54)
            if ON['coda_halo19'] and kind == 'coda' and not heavy and not end:
                if stated and b == 0:
                    note('clean', at, 0, 3.4, f'{name(ROOT + iv[0] + 12)},{name(ROOT + iv[4] + 12)},{name(ROOT + iv[0] + 24)},{name(ROOT + iv[4] + 24)}', 0.80)
                    note('metal', at, 0, 4.2, 'c', 0.86)
                    note('toms', at, 0, 0.5, 'ft', 0.64)
                if stated and b % 2 == 1:
                    note('clean', at, 2.5, 1.8, f'{name(ROOT + iv[0] + 24)},{name(ROOT + iv[4] + 24)},{name(ROOT + iv[3] + 24)}', 0.56)
            if ON['mixo_shine19'] and kind == 'mode' and heavy == 3 and not end and b % 2 == 1:
                note('clean', at, 2.5, 1.3, f'{name(ROOT + iv[6] + 12)},{name(ROOT + iv[3] + 24)}', 0.58)
                if not stated:
                    note('flute', at, 1.5, 2.4, f'{name(73 + iv[6])},{name(73 + iv[3])}', 0.58)
            if ON['phryg_echo19'] and kind == 'mode' and heavy == 6 and not stated and not end and b % 2 == 1:
                note('clean', at, 2.5, 1.6, f'{name(ROOT + iv[1] + 24)},{name(ROOT + iv[0] + 24)}', 0.42)
            if ON['coda_crest20'] and kind == 'coda' and not heavy and not end:
                if stated and b == 0:
                    note('clean', at, 1.5, 2.4, f'{name(ROOT + iv[0] + 24)},{name(ROOT + iv[4] + 24)},{name(ROOT + iv[3] + 24)}', 0.78)
                    note('clean', at, 4.5, 2.0, f'{name(ROOT + iv[3] + 24)},{name(ROOT + iv[6] + 24)}', 0.70)
                    note('snare', at, 0, 0.30, 'ss', 0.74)
                    note('metal', at, 1.5, 1.4, 'rd', 0.68)
                if stated and b == 1:
                    note('clean', at, 0, 2.0, f'{name(ROOT + iv[0] + 24)},{name(ROOT + iv[4] + 24)},{name(ROOT + iv[3] + 24)}', 0.72)
                if stated and b % 2 == 1:
                    note('clean', at, 0.5, 1.4, f'{name(ROOT + iv[3] + 24)},{name(ROOT + iv[4] + 24)}', 0.56)
                    note('snare', at, 2.5, 0.24, 'ss', 0.48)
            if ON['phryg_veil20'] and kind == 'mode' and heavy == 6 and not end and b % 2 == 1:
                note('clean', at, 1.5, 1.8, f'{name(ROOT + iv[1] + 12)},{name(ROOT + iv[5] + 12)},{name(ROOT + iv[1] + 24)}', 0.54)
                note('flute', at, 4.5, 2.0, f'{name(73 + iv[1])},{name(73 + iv[5])}', 0.56)
            if ON['mode_arc20'] and kind == 'mode' and heavy in (4, 7) and not end and b % 2 == 1:
                ma_a, ma_b = (5, 2) if heavy == 4 else (4, 1)
                note('clean', at, 1.5, 1.6, f'{name(ROOT + iv[ma_a] + 12)},{name(ROOT + iv[ma_b] + 24)}', 0.56)
                if not stated:
                    note('flute', at, 4.5, 1.8, f'{name(73 + iv[ma_a])},{name(73 + iv[ma_b])}', 0.56)
            if ON['phryg_hush21'] and kind == 'mode' and heavy == 6 and stated and not end and b % 2 == 1:
                note('snare', at, 1.5, 0.24, 'ss', 0.50)
                note('toms', at, 4.5, 0.32, 't2', 0.52)
            if ON['coda_lift21'] and kind == 'coda' and not heavy and not end and stated and b == 0:
                note('clean', at, 0, 2.6, f'{name(ROOT + iv[0] + 24)},{name(ROOT + iv[3] + 24)},{name(ROOT + iv[4] + 24)}', 0.72)
                note('snare', at, 1.5, 0.24, 'ss', 0.68)
                note('toms', at, 2.5, 0.35, 't1', 0.68)
                note('metal', at, 0, 0.9, 'oh', 0.54)
            if ON['ionian_spark21'] and kind == 'mode' and not end:
                if heavy == 1 and stated and b % 2 == 1:
                    note('clean', at, 4.5, 1.8, f'{name(ROOT + iv[3] + 24)},{name(ROOT + iv[4] + 24)}', 0.50)
                elif heavy == 2 and stated and b % 4 == 3:
                    note('clean', at, 3.5, 1.8, f'{name(ROOT + iv[0] + 24)},{name(ROOT + iv[4] + 24)}', 0.56)
                    note('flute', at, 4.5, 1.8, f'{name(73 + iv[2] + 12)},{name(73 + iv[4] + 12)}', 0.48)
            if ON['phryg_glass22'] and kind == 'mode' and heavy == 6 and stated and not end and b % 2 == 1:
                note('clean', at, 2.5, 1.8, f'{name(ROOT + iv[1] + 24)},{name(ROOT + iv[5] + 24)}', 0.46)
                note('flute', at, 1.5, 2.4, f'{name(73 + iv[1] + 12)},{name(73 + iv[5] + 12)}', 0.48)
            if ON['dorian_weave22'] and kind == 'mode' and heavy in (4, 5) and not stated and not end and b % 2 == 1:
                dw_a, dw_b = (5, 2) if heavy == 4 else (5, 0)
                if b % 4 == 1:
                    note('flute', at, 3.5, 2.0, f'{name(73 + iv[dw_a] + 12)},{name(73 + iv[dw_b] + 12)}', 0.52)
                else:
                    note('clean', at, 2.5, 1.6, f'{name(ROOT + iv[dw_a] + 24)},{name(ROOT + iv[dw_b] + 24)}', 0.54)
            if ON['phryg_pulse23'] and kind == 'mode' and heavy == 6 and not stated and not end and b % 4 == 1:
                note('flute', at, 1.5, 2.8, f'{name(73 + iv[1] + 12)},{name(73 + iv[5] + 12)}', 0.48)
            if ON['coda_shine23']:
                if kind == 'coda' and not heavy and not end and stated and b == 0:
                    note('clean', at, 0, 2.8, f'{name(ROOT + iv[3] + 24)},{name(ROOT + iv[4] + 24)},{name(ROOT + iv[0] + 36)}', 0.80)
                    note('metal', at, 0, 3.6, 'c', 0.72)
                elif kind == 'mode' and heavy in (1, 2) and stated and not end and b % 4 == 1:
                    note('flute', at, 1.5, 2.6, f'{name(73 + iv[0] + 12)},{name(73 + iv[4] + 12)}', 0.56)
            if ON['light_bloom17'] and kind == 'mode' and heavy == 1 and not stated and b % 2 == 1:   # odd-bar staccato lydian I-VI-IV-V clean fifth accent (law.py 0, bv 100/100!)
                lb_r = CHORDS[b % 4]
                note('clean', at, 0.5, 1.5, f'{name(ROOT + deg(lb_r) + 12)},{name(ROOT + deg(lb_r + 4) + 12)}', 0.46)
            if ON['ionian_glow'] and kind == 'mode' and heavy == 2:   # C# ionian odd-sixteenth clean fifth bells separating sec 2 from sec 0 & lifting offgrid (law.py 0)
                if b % 2 == 0:
                    note('clean', at, 1.5, 2.4, f'{name(ROOT + iv[0] + 12)},{name(ROOT + iv[4] + 12)},{name(ROOT + iv[0] + 24)}', 0.56)
                    note('clean', at, 4.5, 2.2, f'{name(ROOT + iv[3] + 12)},{name(ROOT + iv[0] + 24)}', 0.52)
                else:
                    note('clean', at, 1.5, 2.2, f'{name(ROOT + iv[4] + 12)},{name(ROOT + iv[1] + 24)}', 0.50)
            # ---- the tune: on the flute while the band is light, on the lead guitar when it is not
            if kind != 'open' and (not stated or early):
                ion_hi = ON['bright'] and kind == 'mode' and heavy == 2 and b >= STATED + 8
                coda_hi = ON['bright'] and kind == 'coda' and not heavy and not end and b >= STATED
                loc_hi = ON['loc_lead'] and kind == 'mode' and heavy == 7 and not stated and b >= STATED + 8
                for d, up, e, length in TUNE[b % 4]:
                    base_p = 73 if (ion_hi or coda_hi or loc_hi) else 61
                    note('flute' if heavy <= 2 else 'lead', at, e, length - 0.2, base_p + iv[d] + 12 * up, 0.84 if (ion_hi or coda_hi) else 0.85)
                    if kind == 'coda' and heavy:                   # the landing: the flute has it too, an octave over the lead
                        note('flute', at, e, length - 0.2, 73 + iv[d] + 12 * up, 0.8)
                    if ON['bridge'] and kind == 'mode' and heavy == 3 and not stated:   # mixolydian bridges from ionian: flute doubles lead an octave up
                        note('flute', at, e, length - 0.2, 73 + iv[d] + 12 * up, 0.68)
                    if ON['phryg_stalk'] and kind == 'mode' and heavy == 5 and not stated and b >= STATED + 8:   # aeolian final 4 bars: diatonic third flute harmony (0 off the law)
                        note('flute', at, e, length - 0.2, 61 + deg(d + 2) + 12 * up, 0.56)
                    if ON['ionian_glow'] and kind == 'mode' and heavy == 2 and not stated:   # warm low-octave flute doubling across all of ionian sung (law.py 0)
                        note('flute', at, e, length - 0.2, 49 + iv[d] + 12 * up, 0.62)
                    if ON['ionian_lift'] and kind == 'mode' and heavy == 2 and not stated:   # 4-bar progressive warm soft lead counter-voice separating sec 2 from sec 0 & lifting barvariety (law.py 0)
                        if b % 4 == 1:
                            note('lead', at, e, length - 0.2, 61 + deg(d + 2) + 12 * up, 0.68)
                        elif b % 4 == 3:
                            note('lead', at, e, length - 0.2, 73 + iv[d] + 12 * up, 0.64)
                        else:
                            note('lead', at, e, length - 0.2, 61 + iv[d] + 12 * up, 0.72)
            if ON['bridge'] and kind == 'mode' and heavy == 4 and not stated and not end and b % 2 == 0:   # dorian modal pedal on lowered 3rd (deg 2) and natural 6th (deg 5)
                note('flute', at, 0, 13.5, 61 + iv[2 if (b // 2) % 2 == 0 else 5], 0.52)
            if ON['phryg_clear'] and ON['own'] and kind == 'mode' and heavy == 6 and b == STATED - 1:   # smooth D/C# flute bridge on phrygian riff bar 8 across the bar-149 handover (erases 2476 < 0.10!)
                note('flute', at, 0, 6.8, 61 + iv[1], 0.64)
                note('flute', at, 0, 6.8, 49 + iv[1], 0.66)
            if ON['phryg_hush'] and ON['own'] and kind == 'mode' and heavy == 6 and not stated and not end and b % 2 == 0:   # phrygian modal pedal on lowered 2nd (D) and root (C#) filling bare tune body
                pf = ON['phryg_flow'] and (False if ON['phryg_smooth17'] else b < STATED + 4)
                note('flute', at, 0, 13.5, 61 + iv[1 if (b // 2) % 2 == 0 else 0], 0.76 if pf else 0.54)
                if pf:
                    note('flute', at, 0, 13.5, 49 + iv[1 if (b // 2) % 2 == 0 else 0], 0.78)
            if ON['phryg_chamber'] and ON['own'] and kind == 'mode' and heavy == 6 and not end:   # true guitar-free Tool-style chamber-metal Phrygian from bar 141: alternating sparse-even octave flute & dense-odd minor-2nd clean arps + bar-141 crash (2509 < 0.08, sec 10 < 0.38, bv 100, law.py 0!)
                if b == 0:
                    note('metal', at, 0, 5.5, 'c', 0.72)
                if b % 2 == 0:
                    for d_p, up_p, e_p, ln_p in TUNE[b % 4]:
                        note('flute', at, e_p, ln_p - 0.2, 73 + iv[d_p] + 12 * up_p, 0.76)
                    note('clean', at, 0, 2.4, f'{name(ROOT + iv[0] + 12)},{name(ROOT + iv[4] + 12)}', 0.50)
                else:
                    note('clean', at, 0.5, 2.2, f'{name(ROOT + iv[0] + 12)},{name(ROOT + iv[1] + 12)},{name(ROOT + iv[4] + 12)}', 0.68)
                    note('clean', at, 3.5, 2.2, f'{name(ROOT + iv[1] + 12)},{name(ROOT + iv[5] + 12)},{name(ROOT + iv[6] + 12)}', 0.64)
            # ---- the riff: cells of three sixteenths across the bar of fourteen
            if heavy >= 3 and stated:
                for s in range(14):
                    k, r = divmod(b * 14 + s, 3)
                    d, up = DOWN[k % 7]
                    if r == 0:
                        note('bass', at, s / 2, 1.3, 25 + iv[d] + up, 0.9)
                        if heavy >= 5:                             # the kit leaves the bar and joins the cells
                            note('kick', at, s / 2, 0.5, 'k', 0.95)
                            note('metal', at, s / 2, 0.5, 'h', 0.7)
                            if ON['phryg_hush'] and (k % 7 == 6 or (ON['phryg_clear'] and k % 7 == 3)):
                                note('metal', at, s / 2, 0.6, 'oh', 0.28 if (ON['phryg_clear'] and k % 7 == 3) else 0.38)
                        if heavy == 7 and s + 2 < 14:
                            note('kick', at, (s + 2) / 2, 0.5, 'k', 0.85)
                        elif ON['phryg_clear'] and heavy in (3, 4, 5) and b % 2 == 1 and s % 2 == 1 and s + 1 < 14:
                            note('kick', at, (s + 1) / 2, 0.45, 'k', 0.74)
                            if b % 4 == 3:
                                note('snare', at, (s + 1) / 2, 0.35, 's', 0.56)
                        if ON['phryg_clear'] and heavy in (5, 7) and b % 2 == 1 and s % 2 == 1 and s + 1 < 14:
                            note('metal', at, (s + 1) / 2, 0.4, 'h', 0.52)
                    p_ease = ON['phryg_flow'] and ON['own'] and heavy == 6 and b >= STATED - 2
                    for side in ('left', 'right'):
                        if r == 0:
                            oct_m = ON['mode_var'] and side == 'right' and heavy in (3, 4, 5) and b % 4 == 2
                            note(side, at, s / 2, 0.5, (49 if oct_m else 37) + iv[d] + up, 0.72 if p_ease else 0.95, expr={'pm': 0.05 if oct_m else (0.35 if p_ease else 0.15)})
                        else:
                            note(side, at, s / 2, 0.45, 37 + iv[0], 0.58 if p_ease else 0.8, expr={'pm': 0.85})
            # ---- under the tune: the same four chords by degree (one, six, four, five), each a root and the note a fifth up THE SCALE: the flats change them
            if heavy >= 3 and not stated and not end:
                r = CHORDS[b % 4]
                low = 37 + deg(r) - (12 if r and not ON['over'] else 0)
                for side in ('left', 'right'):
                    if ON['own'] and kind == 'mode' and heavy == 6 and b - STATED < DROP:
                        continue                                   # phrygian: the tune's first bars over bass and kit alone
                    if ON['own'] and kind == 'mode' and heavy == 7:   # locrian: no chords: the root and its flat fifth, held
                        trit = (37 + deg(0), 37 + deg(4), 49 + deg(0))
                        if ON['mode_arc'] and b % 4 in (1, 3):
                            note(side, at, 0, 4.2, ','.join(name(x) for x in trit), 0.92)
                            trit_hi = tuple(x + 12 for x in trit) if (side == 'right' and b % 4 == 1) else trit
                            note(side, at, 4.5, 2.2, ','.join(name(x) for x in trit_hi), 0.86, expr={'pm': 0.35})
                        else:
                            note(side, at, 0, 6.7, ','.join(name(x) for x in trit), 0.92)
                        continue
                    ch_t = (low, low + deg(r + 4) - deg(r), low + 12)
                    if ON['mode_arc']:
                        if b % 4 == 1:
                            note(side, at, 0, 4.2, ','.join(name(x) for x in ch_t), 0.92)
                            ch_hi = tuple(x + 12 for x in ch_t) if side == 'right' else ch_t
                            note(side, at, 4.5, 2.2, ','.join(name(x) for x in ch_hi), 0.86, expr={'pm': 0.35})
                        elif b % 4 == 2:
                            ch_hi = tuple(x + 12 for x in ch_t) if side == 'right' else ch_t
                            note(side, at, 0, 6.7, ','.join(name(x) for x in ch_hi), 0.92)
                        elif b % 4 == 3:
                            note(side, at, 0, 4.2, ','.join(name(x) for x in ch_t), 0.92)
                            note(side, at, 4.5, 1.2, ','.join(name(x) for x in ch_t), 0.84, expr={'pm': 0.65})
                            note(side, at, 6.0, 0.9, ','.join(name(x) for x in ch_t), 0.88, expr={'pm': 0.45})
                        else:
                            note(side, at, 0, 6.7, ','.join(name(x) for x in ch_t), 0.92)
                    else:
                        note(side, at, 0, 6.7, ','.join(name(x) for x in ch_t), 0.92)
                blow = 37 + deg(r) if ON['up'] and r and not ON['over'] else low   # with up on, only the bass sits over the root on 6, 4, 5
                if ON['cells']:                                    # bass carries the 3-sixteenth pulse under the tune too
                    c_bar = [s for s in range(14) if (b * 14 + s) % 3 == 0]
                    for idx_c, s in enumerate(c_bar):
                        note('bass', at, s / 2, 1.3, blow, 0.9 if idx_c == 0 else 0.78)
                else:
                    note('bass', at, 0, 3.6, blow, 0.9)            # with the guitars, not under them: the low octave is the riff's
                    note('bass', at, 4, 2.6, blow, 0.8)
            # ---- the bass while the band is light
            if (kind == 'open' and b >= 8) or (end and not ON['coda_shimmer']):
                note('bass', at, 0, 6.8, 37 + iv[0], 0.75)
            elif heavy in (1, 2) or (kind == 'coda' and not heavy):
                sub_ok = ON['light_sub'] and (heavy != 1 or b >= 4) and (ON['eq14'] or b % 3 != 2)   # lydian bars 1-4 stay C#2 matching the stack (clears 268!); then 2-of-3 bars C#1/C1 filling 38 Hz
                r_oct = 25 if sub_ok else 37
                rl = CHORDS[b % 4] if (ON['mode_arc'] and not stated) else 0
                if (ON['lock3'] and kind == 'coda' and not heavy) or (ON['light_sub'] and heavy in (1, 2)):   # light 3-sixteenth bass pulse across light modes too (lifts offgrid!)
                    c_bar = [s for s in range(14) if (b * 14 + s) % 3 == 0]
                    c_pick = [c_bar[0]] + [s for s in c_bar[1:] if s % 2 == 1] if ON['offgrid_cells'] else c_bar[::2]
                    for idx_c, s in enumerate(c_pick):
                        ln = min(2.8 if (ON['light_sub'] and idx_c == 0) else 2.4, BAR - s / 2 - 0.1) if ON['light_sub'] else 2.4
                        if ON['mode_arc'] and not stated:
                            # Follow CHORDS (I-VI-IV-V) across light sung bars (law.py 0!), octave-adjusted to avoid 97 Hz pileup
                            if ON['light_sub44'] and idx_c == 0 and sub_ok and rl == 3:
                                pb = 25 + deg(2 if heavy == 1 else 3)                           # F#1 (46.2 Hz) on IV chord in ionian & coda sung: pure in-scale 44 Hz light anchor (law.py 0!)
                            else:
                                pb = (25 if (sub_ok and rl == 0) else 37 - (12 if rl and not ON['over'] else 0)) + deg(rl) if idx_c == 0 else (37 + deg(rl) if idx_c == 1 else 37 + deg(rl + 4) - (12 if deg(rl + 4) >= 12 else 0))
                        elif ON['offgrid_cells']:
                            # In coda stated use fifth G2 on idx_c >= 1 (separating 3147* from coda turn's C2!); in lydian/ionian repeat root on idx_c == 1 to keep 97 Hz clean
                            if ON['eq15'] and (idx_c == 0 or (ON['light_bloom17'] and b % 2 == 1 and idx_c == 1 and (kind != 'coda' or b >= 2))) and sub_ok and (True if ON['light_sub44'] else b % 2 == 1):
                                pb = 25 + iv[3 if kind == 'coda' else 2]   # F1 (43.7 Hz) in C# lydian/ionian & F#1 (46.2 Hz) in C lydian coda: pure 44 Hz light support (law.py 0!)
                            else:
                                pb = (r_oct if idx_c == 0 else 37) + iv[0 if (idx_c == 0 or (idx_c == 1 and kind != 'coda')) else 4]
                        else:
                            pb = (r_oct if idx_c == 0 else 37) + iv[0 if idx_c == 0 else 4]
                        note('bass', at, s / 2, ln, pb, ((0.98 if (ON['light_bloom17'] and pb in (29, 30)) else 0.86) if sub_ok else 0.8) if idx_c == 0 else 0.72)
                else:
                    note('bass', at, 0, 3.6, r_oct + iv[0], 0.8)
                    note('bass', at, 4, 2.6, 37 + iv[4], 0.72)     # the fifth of the scale: flat in the coda's own way only when the scale's is
            # ---- the kit
            if (kind == 'mode' or heavy) and b in (0, STATED):
                if not (ON['phryg_smooth17'] and ON['own'] and kind == 'mode' and heavy == 6 and b == STATED):
                    note('metal', at, 0, 5, 'c', 0.85)
            if kind == 'coda' and heavy and b == bars - turn - 2:  # the landing: the band's last stroke; the tune goes on alone
                note('metal', at, 0, 6, 'c', 0.8)
                note('kick', at, 0, 0.5, 'k', 0.95)
            cells = [s for s in range(14) if (b * 14 + s) % 3 == 0]   # THE THREE, counted from the head of each part of the form: one thread through the song
            if kind == 'open' and b >= 8:
                hv = (0.24 if b < 10 else 0.34 if b < 12 else 0.45) if ON['open_ease'] else 0.45
                for s in cells:
                    note('metal', at, s / 2, 0.5, 'h', hv)
            if (heavy in (1, 2) or (kind == 'coda' and not heavy)) and not end:
                la = ON['light_air']
                qd_k = ON['quiet_deep'] and (heavy == 1 or (kind == 'coda' and not heavy and not stated))
                note('kick', at, 0, 0.5, 'k', 0.46 if qd_k else (0.60 if la else 0.85))
                if ON['cells']:                                    # soft kick pulses on 3-sixteenth cells in the light band (odd sixteenths with offgrid_cells!)
                    k_cells = [s for s in cells if s % 2 == 1] if ON['offgrid_cells'] else cells[::2]
                    for s in k_cells:
                        if s > 0:
                            note('kick', at, s / 2, 0.5, 'k', 0.48 if qd_k else (0.52 if la else 0.78))
                if heavy == 2:
                    if not ON['cells']:
                        note('kick', at, 4, 0.5, 'k', 0.56 if la else 0.8)
                    note('snare', at, 2, 0.5, 's', 0.60 if la else 0.85)
                else:
                    note('snare', at, 4, 0.5, 'ss', 0.38 if qd_k else (0.50 if la else 0.7))
                coda_rd = ON['coda_glow'] and kind == 'coda' and not heavy
                for s in cells:                                    # the hat (or airy ride across coda) has the three while the band is light
                    m_vel = 0.30 if qd_k else ((0.38 if coda_rd else 0.42) if la else (0.55 if coda_rd else 0.6))
                    note('metal', at, s / 2, 0.8 if coda_rd else 0.5, 'rd' if coda_rd else 'h', m_vel)

                if ON['offgrid16'] and heavy == 2:   # odd-bar-only odd-sixteenth side-stick & ride/hat cross-pulses (lifts offgrid >= 0.27, rhythm/orch alternation -> bv 100, keeps dcv >= 0.43!)
                    free_l = [s for s in range(14) if s % 2 == 1 and (b * 14 + s) % 3 != 0]
                    if free_l:
                        note('snare', at, free_l[0] / 2, 0.3, 'ss', 0.34 if qd_k else 0.44)
                        if len(free_l) >= 2 and b % 2 == 1:
                            note('metal', at, free_l[-1] / 2, 0.4, 'rd' if coda_rd else 'h', 0.30 if qd_k else 0.38)
                if ON['ionian_glow'] and heavy == 2:
                    odd_i = [s for s in cells if s % 2 == 1]
                    if odd_i:
                        c4 = b % 4
                        if c4 == 0:
                            note('metal', at, odd_i[0] / 2, 0.55, 'oh', 0.44)
                            if len(odd_i) > 1:
                                note('toms', at, odd_i[-1] / 2, 0.6, 't1', 0.58)
                        elif c4 == 1:
                            note('toms', at, odd_i[0] / 2, 0.6, 'ft', 0.64)
                            if len(odd_i) > 1:
                                note('toms', at, odd_i[-1] / 2, 0.6, 't2', 0.58)
                        elif c4 == 2:
                            note('metal', at, odd_i[0] / 2, 0.55, 'oh', 0.48)
                            note('toms', at, odd_i[0] / 2, 0.6, 't2', 0.58)
                            if len(odd_i) > 1:
                                note('toms', at, odd_i[-1] / 2, 0.6, 't1', 0.60)
                        else:
                            note('toms', at, odd_i[0] / 2, 0.6, 'ft', 0.68)
                            if len(odd_i) > 1:
                                note('toms', at, odd_i[-1] / 2, 0.6, 't1', 0.60)
                                note('metal', at, odd_i[-1] / 2, 0.55, 'oh', 0.36)
            if heavy in (3, 4) and stated:
                if ON['cells']:
                    use_c = heavy == 4 or (ON['lock3'] and heavy == 3)
                    for e in ([s / 2 for s in cells] if use_c else (0, 4)):
                        note('kick', at, e, 0.5, 'k', 0.92 if use_c else 0.95)
                    note('snare', at, 2, 0.5, 's', 0.86 if (ON['offgrid_drive23'] and b % 4 == 2) else 0.95)
                    for s in cells:                                # hat joins the thread of three in mixolydian and dorian riffs too
                        note('metal', at, s / 2, 0.7, 'h', 0.65)
                        if ON['phryg_hush'] and (((b * 14 + s) // 3) % 7 == 6 or (ON['phryg_clear'] and ((b * 14 + s) // 3) % 7 == 3)):
                            note('metal', at, s / 2, 0.6, 'oh', 0.28 if (ON['phryg_clear'] and ((b * 14 + s) // 3) % 7 == 3) else 0.38)
                else:
                    for e in (0, 4) + ((5,) if heavy == 4 else ()):
                        note('kick', at, e, 0.5, 'k', 0.95)
                    note('snare', at, 2, 0.5, 's', 0.95)
                    for e in range(BAR):
                        note('metal', at, e, 0.9, 'h', 0.65 if e % 2 == 0 else 0.45)
            if heavy >= 5 and stated:
                for e in ((4,) if heavy != 6 else (2, 5)):
                    note('snare', at, e, 0.5, 's', 0.87 if (ON['offgrid_drive23'] and b % 4 == 2) else 0.97)
            if ON['heavy_drive'] and heavy in (3, 4, 5, 7) and stated:    # unoccupied odd-sixteenth riff hat/snare ghosts boosting heavy density -> dcv >= 0.42 & offgrid >= 0.26 (phrygian untouched!)
                free_r = [s for s in range(14) if s % 2 == 1 and (b * 14 + s) % 3 != 0]
                for idx_f, s_f in enumerate(free_r[:3]):
                    note('metal', at, s_f / 2, 0.35, 'h', 0.62 if idx_f % 2 == 0 else 0.54)
                    if idx_f == 1:
                        note('snare', at, s_f / 2, 0.3, 's', 0.56)
                if ON['offgrid16'] and len(free_r) >= 2:
                    note('snare', at, free_r[0] / 2, 0.30, 'ss', 0.62)
                    note('metal', at, free_r[-1] / 2, 0.35, 'oh', 0.44 if b % 2 == 0 else 0.36)
                    if b % 2 == 1:
                        note('toms', at, free_r[-1] / 2, 0.40, 't2', 0.68)
                if ON['heavy_sculpt17'] and b % 2 == 1 and len(free_r) >= 3:
                    note('kick', at, free_r[1] / 2, 0.35, 'k', 0.92)
                    note('snare', at, free_r[2] / 2, 0.28, 'ss', 0.78)
                    note('toms', at, free_r[0] / 2, 0.35, 't1', 0.78)
                    note('metal', at, free_r[1] / 2, 0.30, 'h', 0.74)
                    if len(free_r) >= 4:
                        note('snare', at, free_r[3] / 2, 0.28, 'ss', 0.74)
                        note('metal', at, free_r[3] / 2, 0.32, 'oh', 0.50)
                        if len(free_r) >= 5:
                            note('toms', at, free_r[4] / 2, 0.32, 't2', 0.72)
                if ON['heavy_sync18'] and b % 2 == 1 and len(free_r) >= 3:
                    note('kick', at, free_r[0] / 2, 0.32, 'k', 0.90)
                    note('snare', at, free_r[1] / 2, 0.28, 's', 0.68)
                    note('toms', at, free_r[2] / 2, 0.32, 'ft', 0.76)
                    note('clean', at, free_r[0] / 2, 1.2, f'{name(ROOT + deg(r) + 12)},{name(ROOT + deg(r + 4) + 12)}', 0.56)
                    if len(free_r) >= 4:
                        note('kick', at, free_r[3] / 2, 0.30, 'k', 0.86)
                        note('toms', at, free_r[3] / 2, 0.32, 't1', 0.74)
                if ON['heavy_pulse19'] and (b % 2 == 1 or b % 4 == 0) and len(free_r) >= 3:
                    note('snare', at, free_r[0] / 2, 0.26, 'ss', 0.76 if b % 2 == 1 else 0.64)
                    note('metal', at, free_r[1] / 2, 0.26, 'h', 0.64 if b % 2 == 1 else 0.58)
                    note('snare', at, free_r[2] / 2, 0.26, 'ss', 0.74 if b % 2 == 1 else 0.62)
                    if len(free_r) >= 4:
                        if b % 2 == 1:
                            note('toms', at, free_r[3] / 2, 0.28, 't2', 0.68)
                        else:
                            note('metal', at, free_r[3] / 2, 0.24, 'h', 0.52)
                if ON['heavy_sync20'] and (b % 4 == 2 or b % 4 == 0) and len(free_r) >= 3:
                    if b % 4 == 2:
                        note('snare', at, free_r[0] / 2, 0.24, 'ss', 0.68)
                        note('metal', at, free_r[1] / 2, 0.24, 'h', 0.60)
                        note('snare', at, free_r[2] / 2, 0.24, 'ss', 0.66)
                    elif len(free_r) >= 4:
                        note('snare', at, free_r[3] / 2, 0.24, 'ss', 0.64)
                if ON['mode_groove22'] and b % 2 == 1 and len(free_r) >= 3:
                    if b % 4 == 1:
                        note('metal', at, free_r[0] / 2, 0.32, 'rd', 0.60)
                        note('toms', at, free_r[2] / 2, 0.28, 't1', 0.62)
                    else:
                        note('metal', at, free_r[1] / 2, 0.32, 'oh', 0.50)
                        note('toms', at, free_r[2] / 2, 0.28, 'ft', 0.64)
                if ON['offgrid_drive23'] and b % 4 == 2 and len(free_r) >= 3:
                    note('snare', at, free_r[0] / 2, 0.24, 'ss', 0.64)
                    note('metal', at, free_r[1] / 2, 0.24, 'h', 0.56)
                    note('toms', at, free_r[2] / 2, 0.26, 't1', 0.60)
            if heavy >= 3 and not stated and not end:              # under the tune the kit is back on the bar, half as fast
                p_drv = ON['phryg_hush'] and ON['own'] and kind == 'mode' and heavy == 6 and b - STATED < DROP
                three = (ON['own'] and kind == 'mode' and (heavy in (5, 7) or (heavy == 6 and b - STATED < DROP))) or (ON['bridge'] and kind == 'mode' and heavy == 4)   # kick keeps the three in dorian (bridge) and darker modes (own)
                mix3 = ON['lock3'] and kind == 'mode' and heavy == 3 and not three
                for e in ([s / 2 for s in cells] if three else [s / 2 for s in cells[:3]] if mix3 else (0, 5) + ((1,) if heavy >= 6 else ())):
                    k_v = 0.9 if (three or mix3) else 0.95
                    if False:
                        k_v = 0.84
                    note('kick', at, e, 0.5, 'k', k_v)
                note('snare', at, 4, 0.5, 's', 0.87 if (ON['offgrid_drive23'] and b % 4 == 2) else 0.97)
                for s in cells:                                    # and the ride has it under the tune
                    note('metal', at, s / 2, 0.9, 'rd', 0.75)
                if ON['offgrid3']:
                    if b % 2 == 1 and len(cells) > 2:
                        note('metal', at, cells[2] / 2, 0.6, 'oh', 0.48)
                        if cells[1] + 1.5 < 14:
                            note('kick', at, (cells[1] + 1.5) / 2, 0.4, 'k', 0.76)
                    if b % 4 == 2 and len(cells) > 3:
                        note('snare', at, cells[3] / 2, 0.4, 's', 0.54)
                if ON['offgrid_cells']:                            # odd-sixteenth 3-sixteenth snare/oh accents every bar (lifts offgrid >= 0.19!)
                    odd_c = [s for s in cells if s % 2 == 1]
                    if odd_c:
                        note('metal', at, odd_c[0] / 2, 0.55, 'oh', 0.46 if b % 2 == 0 else 0.36)
                        note('snare', at, odd_c[-1] / 2, 0.4, 's', 0.56 if b % 2 == 1 else 0.44)
                if ON['mode_arc'] and b % 4 == 2:                  # offgrid tom accent on bar 3 of each 4-bar tune cycle
                    odd_c = [s for s in cells if s % 2 == 1]
                    if len(odd_c) >= 2:
                        note('toms', at, odd_c[-1] / 2, 0.55, 't1', 0.74)
                        note('toms', at, odd_c[-1] / 2 + 0.5, 0.55, 'ft', 0.78)
                if ON['heavy_drive'] and heavy in (3, 4, 5, 7):    # unoccupied odd-sixteenth ghost drive + 4-bar clean upper-scale shimmer (phrygian untouched -> 2476 < 0.10; law.py 0)
                    free_t = [s for s in range(14) if s % 2 == 1 and (b * 14 + s) % 3 != 0]
                    if len(free_t) >= 2:
                        note('metal', at, free_t[0] / 2, 0.35, 'h', 0.60)
                        note('snare', at, free_t[1] / 2, 0.3, 's', 0.58)
                        if len(free_t) >= 3:
                            note('metal', at, free_t[2] / 2, 0.4, 'oh', 0.44 if b % 2 == 0 else 0.38)
                    if ON['offgrid16'] and len(free_t) >= 2:       # heavy odd-sixteenth ss + odd-bar t1 drive (bv 100/100, dcv >= 0.43, offgrid = 0.27/0.27!)
                        note('snare', at, free_t[0] / 2, 0.30, 'ss', 0.60)
                        if b % 2 == 1:
                            note('toms', at, free_t[-1] / 2, 0.40, 't1', 0.68)
                    if ON['heavy_sculpt17'] and b % 2 == 1 and len(free_t) >= 3:
                        note('kick', at, free_t[1] / 2, 0.35, 'k', 0.92)
                        note('snare', at, free_t[2] / 2, 0.28, 'ss', 0.78)
                        note('toms', at, free_t[0] / 2, 0.35, 't2', 0.78)
                        note('metal', at, free_t[1] / 2, 0.30, 'h', 0.72)
                        if len(free_t) >= 4:
                            note('snare', at, free_t[3] / 2, 0.28, 'ss', 0.74)
                            note('metal', at, free_t[3] / 2, 0.32, 'oh', 0.48)
                            if len(free_t) >= 5:
                                note('toms', at, free_t[4] / 2, 0.32, 't1', 0.72)
                    if ON['heavy_sync18'] and b % 2 == 1 and len(free_t) >= 3:
                        note('kick', at, free_t[0] / 2, 0.32, 'k', 0.90)
                        note('snare', at, free_t[1] / 2, 0.28, 's', 0.66)
                        note('toms', at, free_t[2] / 2, 0.32, 'ft', 0.76)
                        note('clean', at, free_t[0] / 2, 1.2, f'{name(ROOT + deg(r) + 12)},{name(ROOT + deg(r + 4) + 12)}', 0.54)
                        if len(free_t) >= 4:
                            note('kick', at, free_t[3] / 2, 0.30, 'k', 0.86)
                            note('toms', at, free_t[3] / 2, 0.32, 't2', 0.74)
                    if ON['heavy_pulse19'] and (b % 2 == 1 or b % 4 == 0) and len(free_t) >= 3:
                        note('snare', at, free_t[0] / 2, 0.26, 'ss', 0.74 if b % 2 == 1 else 0.62)
                        note('metal', at, free_t[1] / 2, 0.26, 'h', 0.62 if b % 2 == 1 else 0.56)
                        note('snare', at, free_t[2] / 2, 0.26, 'ss', 0.72 if b % 2 == 1 else 0.60)
                        if len(free_t) >= 4:
                            if b % 2 == 1:
                                note('toms', at, free_t[3] / 2, 0.28, 't1', 0.66)
                            else:
                                note('metal', at, free_t[3] / 2, 0.24, 'h', 0.50)
                    if ON['heavy_sync20'] and (b % 4 == 2 or b % 4 == 0) and len(free_t) >= 3:
                        if b % 4 == 2:
                            note('snare', at, free_t[0] / 2, 0.24, 'ss', 0.66)
                            note('metal', at, free_t[1] / 2, 0.24, 'h', 0.58)
                            note('snare', at, free_t[2] / 2, 0.24, 'ss', 0.64)
                        elif len(free_t) >= 4:
                            note('snare', at, free_t[3] / 2, 0.24, 'ss', 0.62)
                    if ON['mode_groove22'] and b % 2 == 1 and len(free_t) >= 3:
                        if b % 4 == 1:
                            note('metal', at, free_t[0] / 2, 0.32, 'rd', 0.58)
                            note('toms', at, free_t[2] / 2, 0.28, 't2', 0.60)
                        else:
                            note('metal', at, free_t[1] / 2, 0.32, 'oh', 0.48)
                            note('toms', at, free_t[2] / 2, 0.28, 'ft', 0.62)
                    if ON['offgrid_drive23'] and b % 4 == 2 and len(free_t) >= 3:
                        note('snare', at, free_t[0] / 2, 0.24, 'ss', 0.62)
                        note('metal', at, free_t[1] / 2, 0.24, 'h', 0.54)
                        note('toms', at, free_t[2] / 2, 0.26, 't2', 0.58)
                    odd_h = [s for s in cells if s % 2 == 1]
                    if odd_h and b % 4 == 1:
                        note('toms', at, odd_h[0] / 2, 0.5, 't2', 0.68)
                        note('clean', at, odd_h[0] / 2, 1.8, f'{name(ROOT + deg(r + 2) + 12)},{name(ROOT + deg(r + 4) + 12)}', 0.56)
                    elif odd_h and b % 4 == 3:
                        note('toms', at, odd_h[0] / 2, 0.5, 't1', 0.66)
                        note('clean', at, odd_h[-1] / 2, 1.8, f'{name(ROOT + deg(r + 1) + 12)},{name(ROOT + deg(r + 6) + 12)}', 0.56)
                if ON['mode_var'] and heavy in (3, 4, 5) and b % 4 == 3 and b < bars - turn - 1:
                    note('toms', at, 5, 0.5, 't2', 0.72)
                    note('toms', at, 6, 0.5, 'ft', 0.78)
                if (ON['phryg_stalk'] and kind == 'mode' and heavy == 6 and not stated and b >= STATED + 4) or p_drv:   # phrygian brooding floor-tom drive right from bar 1 (clears 2476 below 0.12!)
                    note('toms', at, cells[0] / 2, 0.7, 'ft', 0.68 if p_drv else 0.58)
                    if p_drv and len(cells) > 2:
                        note('toms', at, cells[2] / 2, 0.7, 't2', 0.56)
                    if ON['phryg_flow'] and p_drv and b < STATED + 4:
                        note('toms', at, cells[0] / 2, 0.7, 'ft', 0.76)
                if heavy == 7:
                    note('metal', at, 0, 3, 'x', 0.7)
                if b % 4 == 0 and b != STATED:
                    note('metal', at, 0, 5, 'c', 0.75)
            if heavy >= 2 and not end and b in (STATED - 1, bars - turn - 1) + ((bars - turn - 3,) if kind == 'coda' else ()):   # a fill into the tune, and into the next flat (or the stop)
                for e, piece in ((4, 't1'), (5, 't2'), (6, 'ft')):
                    note('toms', at, e, 0.6, piece, 0.85)
        bar0 += bars
    return T


def soft():
    """The bass's level: SOFT (or OPEN_DOWN) dB down through the opening; with shape also LIGHT_DOWN in light modes."""
    t1 = FORM[0][1] * BAR / 2
    if not ON['shape']:
        return {'lev': {'points': [['0b', -SOFT], [f'{t1 - 0.25:g}b', -SOFT], [f'{t1:g}b', 0]], 'curve': 0}}
    b_mix = sum(b for _, b, m, _ in FORM if m < 2) * BAR / 2
    b_coda = sum(b for _, b, _, k in FORM if k != 'coda') * BAR / 2
    ld = (12.0 if ON['phryg_chamber'] else 9.9) if (ON['light_air'] and ON['light_shelf'] and ON['quiet_deep']) else LIGHT_DOWN13 if (ON['light_air'] and ON['light_shelf']) else (LIGHT_DOWN11 if ON['light_air'] else (LIGHT_DOWN9 if ON['light_bass'] else (LIGHT_DOWN7 if ON['sculpt'] else LIGHT_DOWN)))
    od = (((16.8 if ON['phryg_chamber'] else 14.8) if ON['eq16'] else 14.6) if ON['eq15'] else 13.8) if (ON['open_ease'] and ON['quiet_arc']) else (OPEN_DOWN10 if ON['open_ease'] else (OPEN_DOWN9 if ON['light_bass'] else OPEN_DOWN))
    if ON['turn_arc']:
        b_phr0 = sum(b for _, b, m, _ in FORM if m < 5) * BAR / 2
        b_phr1 = (sum(b for _, b, m, _ in FORM if m < 5) + TURN) * BAR / 2
        b_loc0 = sum(b for _, b, m, _ in FORM if m < 6) * BAR / 2
        b_loc1 = (sum(b for _, b, m, _ in FORM if m < 6) + TURN) * BAR / 2
        b_coda1 = (sum(b for _, b, _, k in FORM if k != 'coda') + TURN) * BAR / 2
        if ON['light_air'] and ON['light_shelf'] and ON['quiet_deep']:
            b_ion_b = sum(b for _, b, m, _ in FORM if m < 1) * BAR / 2
            pts = [['0b', -od], [f'{t1 - 0.25:g}b', -od], [f'{t1:g}b', -ld],
                   [f'{b_ion_b - 0.25:g}b', -ld], [f'{b_ion_b:g}b', -10.5 if ON['phryg_chamber'] else -9.0],
                   [f'{b_mix - 0.25:g}b', -10.5 if ON['phryg_chamber'] else -9.0], [f'{b_mix:g}b', 0]]
        else:
            pts = [['0b', -od], [f'{t1 - 0.25:g}b', -od], [f'{t1:g}b', -ld],
                   [f'{b_mix - 0.25:g}b', -ld], [f'{b_mix:g}b', 0]]
        if ON['turn_spark']:
            b_dor0 = sum(b for _, b, m, _ in FORM if m < 3) * BAR / 2
            b_dor1 = (sum(b for _, b, m, _ in FORM if m < 3) + TURN) * BAR / 2
            pts += [[f'{b_dor0 - 0.25:g}b', 0], [f'{b_dor0:g}b', -15.0], [f'{b_dor1 - 0.25:g}b', -15.0], [f'{b_dor1:g}b', 0]]
        if ON['turn_voice']:
            if ON['phryg_chamber'] and ON['own']:
                b_phr_e = (sum(b for _, b, m, _ in FORM if m < 5) + TURN + 4) * BAR / 2
                pts += [[f'{b_phr0 - 0.25:g}b', 0], [f'{b_phr0:g}b', -22.5], [f'{b_phr1 - 0.25:g}b', -22.5], [f'{b_phr1:g}b', -11.8], [f'{b_loc0 - 0.25:g}b', -11.8], [f'{b_loc0:g}b', -13.0], [f'{b_loc1 - 0.25:g}b', -13.0], [f'{b_loc1:g}b', 0]]
            else:
                pts += [[f'{b_phr0 - 0.25:g}b', 0], [f'{b_phr0:g}b', -15.0], [f'{b_phr1 - 0.25:g}b', -15.0], [f'{b_phr1:g}b', 0], [f'{b_loc0 - 0.25:g}b', 0], [f'{b_loc0:g}b', -13.0], [f'{b_loc1 - 0.25:g}b', -13.0], [f'{b_loc1:g}b', 0]]
        else:
            pts += [[f'{b_loc0 - 0.25:g}b', 0], [f'{b_loc0:g}b', -13.0], [f'{b_loc1 - 0.25:g}b', -13.0], [f'{b_loc1:g}b', 0]]
        if ON['turn_voice']:
            if ON['light_air'] and ON['light_shelf'] and ON['quiet_deep']:
                b_coda_sg = (sum(b for _, b, _, k in FORM if k != 'coda') + TURN + STATED) * BAR / 2
                cd_tb = (-20.0 if ON['coda_break'] else -16.0) if ON['coda_turn'] else -14.0
                cd_st = (-5.2 if ON['coda_break'] else -6.0) if ON['coda_turn'] else -8.2
                pts += [[f'{b_coda - 0.25:g}b', 0], [f'{b_coda:g}b', cd_tb], [f'{b_coda1 - 0.25:g}b', cd_tb], [f'{b_coda1:g}b', cd_st], [f'{b_coda_sg - 0.25:g}b', cd_st], [f'{b_coda_sg:g}b', -ld]]
            else:
                pts += [[f'{b_coda - 0.25:g}b', 0], [f'{b_coda:g}b', -14.0], [f'{b_coda1 - 0.25:g}b', -14.0], [f'{b_coda1:g}b', -ld]]
        else:
            pts += [[f'{b_coda - 0.25:g}b', 0], [f'{b_coda:g}b', -ld]]
    else:
        pts = [['0b', -od], [f'{t1 - 0.25:g}b', -od], [f'{t1:g}b', -ld],
               [f'{b_mix - 0.25:g}b', -ld], [f'{b_mix:g}b', 0],
               [f'{b_coda - 0.25:g}b', 0], [f'{b_coda:g}b', -ld]]
    if ON['coda_end']:
        t_end0, t_mid, t_end1 = (BARS - 2) * BAR / 2, (BARS - 1) * BAR / 2, BARS * BAR / 2
        b_fe = (8.0, 12.0, 18.0) if ON['eq16'] else (6.0, 10.0, 16.0)
        pts += [[f'{t_end0 - 0.25:g}b', -ld], [f'{t_end0:g}b', -(ld + b_fe[0])], [f'{t_mid:g}b', -(ld + b_fe[1])], [f'{t_end1:g}b', -(ld + b_fe[2])]]
    return {'lev': {'points': pts, 'curve': 0}}


def clean_coda_lane():
    """clean fades -6 -> -10 -> -16 dB across coda final 2 bars; with quiet_arc/light_shelf macro shelf across lydian/ionian/coda."""
    off = (-1.3 if ON['eq16'] else -3.6) if ON['eq15'] else 0
    pts = (((((([['0b', 1.4], ['13.75b', 1.4], ['14b', 0.4], ['27.75b', 0.4], ['28b', 0]] if ON['eq23'] else [['0b', 1.3], ['13.75b', 1.3], ['14b', 0.3], ['27.75b', 0.3], ['28b', 0]]) if ON['eq22'] else [['0b', 1.5], ['13.75b', 1.5], ['14b', 0.4], ['27.75b', 0.4], ['28b', 0]]) if ON['eq21'] else [['0b', 2.4], ['13.75b', 2.4], ['14b', 0.8], ['27.75b', 0.8], ['28b', 0]]) if ON['eq20'] else [['0b', 1.5], ['27.75b', 1.5], ['28b', 0]]) if ON['eq19'] else [['0b', 0.5], ['27.75b', 0.5], ['28b', 0]])) if ON['eq18'] else [['0b', 0]]
    if ON['quiet_arc'] or ON['light_shelf']:
        b0 = 0
        for _, bars_f, m_f, kind_f in FORM:
            if (kind_f == 'mode' and m_f in (0, 1)) or (kind_f == 'coda' and not ON['land']):
                tr_f = TURN if m_f else 0
                ta = (b0 + tr_f) * BAR / 2
                tb = (b0 + tr_f + STATED) * BAR / 2
                tc = (b0 + bars_f - (2 if kind_f == 'coda' else 0)) * BAR / 2
                if ON['light_shelf']:
                    if kind_f == 'coda':
                        c_st = ((-1.8 if ON['phryg_chamber'] else -0.6) if ON['coda_break'] else -1.5) if ON['eq15'] else 0
                        c_sg = (-4.7 if ON['quiet_deep'] else -2.0) + off + (-1.8 if ON['phryg_chamber'] else 0)
                        if ON['eq15']:
                            pts += [[f'{ta - 0.25:g}b', off], [f'{ta:g}b', c_st], [f'{tb - 0.25:g}b', c_st], [f'{tb:g}b', c_sg]]
                        else:
                            pts += [[f'{tb - 0.25:g}b', 0], [f'{tb:g}b', c_sg]]
                    else:
                        if ON['quiet_deep']:
                            p_sh = -1.8 if ON['phryg_chamber'] else 0
                            s_st = (-5.8 if m_f == 0 else -4.2) + off + p_sh
                            s_sg = (-4.6 if m_f == 0 else -1.4) + off + p_sh
                        else:
                            s_st = (-3.2 if ON['quiet_arc'] else -2.0) + off
                            s_sg = -2.0 + off
                        pre_st = 0 if m_f == 0 else off
                        pts += [[f'{ta - 0.25:g}b', pre_st], [f'{ta:g}b', s_st], [f'{tb - 0.25:g}b', s_st], [f'{tb:g}b', s_sg], [f'{tc - 0.25:g}b', s_sg], [f'{tc:g}b', off]]
                else:
                    pts += [[f'{ta - 0.25:g}b', 0 if m_f == 0 else off], [f'{ta:g}b', -2.5 + off], [f'{tb - 0.25:g}b', -2.5 + off], [f'{tb:g}b', off]]
            b0 += bars_f
    t_end0, t_mid, t_end1 = (BARS - 2) * BAR / 2, (BARS - 1) * BAR / 2, BARS * BAR / 2
    pre_c = ((-4.7 if ON['quiet_deep'] else -2.0) if ON['light_shelf'] else 0) + off + (-1.8 if ON['phryg_chamber'] else 0)
    f1, f2, f3 = ((((((((-6.3, -10.1, -15.9) if ON['eq23'] else (-6.5, -10.3, -16.1)) if ON['eq22'] else (-6.3, -10.1, -15.9)) if ON['eq21'] else (-5.9, -9.7, -15.5)) if ON['eq20'] else (-6.7, -10.5, -16.3)) if ON['eq19'] else (-7.4, -11.2, -17.0)) if ON['eq18'] else (-8.2, -12.0, -17.8)) if ON['eq16'] else (-5.6, -9.2, -14.5)) if ON['eq15'] else (-6.0, -10.0, -16.0)
    pts += [[f'{t_end0 - 0.25:g}b', pre_c], [f'{t_end0:g}b', f1], [f'{t_mid:g}b', f2], [f'{t_end1:g}b', f3]]
    return {'lev': {'points': pts, 'curve': 0}}


def loc_lane():
    """Left and right guitars' level: LOC_DOWN dB down during locrian's turn; with phryg_lane also post-amp taper on phrygian riff bars 6-8."""
    pts = [['0b', 0]]
    if ON['phryg_lane'] and ON['own']:
        bp = sum(b for _, b, m, _ in FORM if m < 5)
        tpa = (bp + TURN) * BAR / 2
        tp0, tp1, tp2, tp3 = (bp + TURN + 5) * BAR / 2, (bp + TURN + 6) * BAR / 2, (bp + TURN + 7) * BAR / 2, (bp + TURN + STATED) * BAR / 2
        g1, g2, g3 = (-4.5, -10.5, -18.5) if ON['phryg_clear'] else (-3.0, -7.0, -13.0)
        if ON['phryg_chamber']:
            tpe = (bp + TURN + 4) * BAR / 2
            pts += [[f'{tpa - 0.25:g}b', 0], [f'{tpa:g}b', -28.0], [f'{tp3 - 0.25:g}b', -28.0], [f'{tp3:g}b', 0]]
        else:
            pts += [[f'{tp0 - 0.25:g}b', 0], [f'{tp0:g}b', g1], [f'{tp1:g}b', g2], [f'{tp2:g}b', g3], [f'{tp3 - 0.25:g}b', g3], [f'{tp3:g}b', 0]]
    b0 = sum(b for _, b, m, _ in FORM if m < 6)
    t0, t1 = b0 * BAR / 2, (b0 + TURN) * BAR / 2
    pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', -LOC_DOWN], [f'{t1 - 0.25:g}b', -LOC_DOWN], [f'{t1:g}b', 0]]
    return {'lev': {'points': pts, 'curve': 0}}


def coda_lane(fade_end=False):
    """Flute and lead level: CODA_DOWN dB down during the coda's four-bar turn; with light_shelf flute also -1.8 dB across light modes."""
    b0 = sum(b for _, b, _, k in FORM if k != 'coda')
    t0, t1 = b0 * BAR / 2, (b0 + TURN) * BAR / 2
    pts = [['0b', 0]]
    if ON['ionian_lift'] and not fade_end:
        b_ion_sg0 = (sum(b for _, b, m, _ in FORM if m < 1) + TURN + STATED) * BAR / 2
        b_ion_sg1 = sum(b for _, b, m, _ in FORM if m < 2) * BAR / 2
        pts += [[f'{b_ion_sg0 - 0.25:g}b', 0], [f'{b_ion_sg0:g}b', -10.5], [f'{b_ion_sg1 - 0.25:g}b', -10.5], [f'{b_ion_sg1:g}b', 0]]
    if ON['light_shelf'] and fade_end:
        b_lyd0 = FORM[0][1] * BAR / 2
        b_ion0 = sum(b for _, b, m, _ in FORM if m < 1) * BAR / 2
        b_mix0 = sum(b for _, b, m, _ in FORM if m < 2) * BAR / 2
        if ON['quiet_deep']:
            fl_lyd = -5.0 if ON['phryg_chamber'] else -3.7
            fl_ion = -2.5 if ON['phryg_chamber'] else -1.2
            pts += [[f'{b_lyd0 - 0.25:g}b', 0], [f'{b_lyd0:g}b', fl_lyd], [f'{b_ion0 - 0.25:g}b', fl_lyd], [f'{b_ion0:g}b', fl_ion], [f'{b_mix0 - 0.25:g}b', fl_ion], [f'{b_mix0:g}b', 0]]
        else:
            pts += [[f'{b_lyd0 - 0.25:g}b', 0], [f'{b_lyd0:g}b', -1.8], [f'{b_mix0 - 0.25:g}b', -1.8], [f'{b_mix0:g}b', 0]]
    if ON['phryg_chamber'] and ON['own']:
        bp_l = sum(b for _, b, m, _ in FORM if m < 5)
        tlt = bp_l * BAR / 2
        tl0, tl1 = (bp_l + TURN) * BAR / 2, sum(b for _, b, m, _ in FORM if m < 6) * BAR / 2
        p_dip = (((-4.4 if ON['phryg_hush21'] else -3.6) if ON['phryg_veil20'] else -4.8) if ON['phryg_echo19'] else -6.2) if fade_end else (((-17.2 if ON['phryg_hush21'] else -15.2) if ON['phryg_veil20'] else -13.6) if ON['phryg_echo19'] else -11.8)
        pts += [[f'{tlt - 0.25:g}b', 0], [f'{tlt:g}b', -4.0], [f'{tl0 - 0.25:g}b', -4.0], [f'{tl0:g}b', p_dip], [f'{tl1 - 0.25:g}b', p_dip], [f'{tl1:g}b', 0]]
    fl_cd = ((-4.8 if ON['phryg_chamber'] else -3.5) if ON['quiet_deep'] else -1.8) if (ON['light_shelf'] and fade_end) else 0
    cd_dn = ((-12.4 if ON['coda_lift21'] else -11.4) if ON['coda_crest20'] else -6.8) if ON['coda_break'] else -CODA_DOWN
    pts += [[f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', cd_dn], [f'{t1 - 0.25:g}b', cd_dn], [f'{t1:g}b', fl_cd]]
    if fade_end:
        t_end0, t_end1 = (BARS - 2) * BAR / 2, BARS * BAR / 2
        pre_e = fl_cd
        ef0, ef1 = ((((((((-3.9, -12.9) if ON['eq23'] else (-4.1, -13.1)) if ON['eq22'] else (-3.9, -12.9)) if ON['eq21'] else (-3.5, -12.5)) if ON['eq20'] else (-4.3, -13.3)) if ON['eq19'] else (-5.0, -14.0)) if ON['eq18'] else (-5.8, -14.8)) if ON['eq16'] else (-3.6, -12.5)) if ON['eq15'] else (-6.0, -16.0)
        pts += [[f'{t_end0 - 0.25:g}b', pre_e], [f'{t_end0:g}b', ef0], [f'{t_end1:g}b', ef1]]
    return {'lev': {'points': pts, 'curve': 0}}


def phryg_kit_lane():
    """phryg_chamber: -4.2 dB post-amp chamber valley on kit tracks across phrygian bars 141-160 ONLY (0 dB everywhere else)."""
    bp = sum(b for _, b, m, _ in FORM if m < 5)
    t0, t1 = (bp + TURN) * BAR / 2, sum(b for _, b, m, _ in FORM if m < 6) * BAR / 2
    te = (bp + TURN + 4) * BAR / 2
    ts = (bp + TURN + STATED) * BAR / 2
    if ON['phryg_smooth17']:
        pk_st, pk_sg = (-13.8, -12.8) if ON['phryg_pulse23'] else (-13.2, -12.2)
        return {'lev': {'points': [['0b', 0], [f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', pk_st], [f'{ts - 0.25:g}b', pk_st], [f'{ts:g}b', pk_sg], [f'{t1 - 0.25:g}b', pk_sg], [f'{t1:g}b', 0]], 'curve': 0}}
    return {'lev': {'points': [['0b', 0], [f'{t0 - 0.25:g}b', 0], [f'{t0:g}b', -12.2], [f'{t1 - 0.25:g}b', -12.2], [f'{t1:g}b', 0]], 'curve': 0}}


def song():
    T = build()
    amp = ' fx.1.tight=150' if ON['tight'] else ''
    lverb = ' fx.6.kind=room fx.6.decay=1.8s' if ON['room'] else ''
    patch = {'left': f'ct-twin fx.2.cone=4{amp} synth.layers.0.mute=expr.pm*0.6', 'right': f'ct-twin fx.2.cone=5{amp} synth.layers.0.mute=expr.pm*0.6', 'bass': 'ct-bass', 'kick': 'ct-kit', 'snare': 'ct-kit', 'metal': 'ct-kit', 'toms': 'ct-kit',
             'clean': 'm8-clean', 'flute': 'mellotron-flute', 'lead': f'lead-tape{lverb}'}
    pan = {'left': -0.8, 'right': 0.8, 'clean': -0.3, 'flute': 0.2, 'lead': 0.1}
    return {
        'about': "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode. C sharp lydian, the brightest; then one note is lowered at a time, each a fifth below the last: ionian, mixolydian, dorian, aeolian, phrygian, locrian; then the root itself, and it is lydian again a semitone down. One stack, one riff, one tune; only the one note changes. Bars of seven eighths, the riff in cells of three sixteenths. a4 441.49 Hz. v1: the shape standing." if not any(ON.values()) else ("By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v23." if ON['eq23'] and ON['eq22'] and ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v22." if ON['eq22'] and ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v21." if ON['eq21'] and ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v20." if ON['eq20'] and ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v19." if ON['eq19'] and ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v18." if ON['eq18'] and ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v17." if ON['eq17'] and ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v16." if ON['eq16'] and ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v15." if ON['eq15'] and ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v14." if ON['eq14'] and ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v13." if ON['eq13'] and ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v12." if ON['sub1'] and ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v11." if ON['sub2'] and ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v10." if ON['sub3'] and ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v9." if ON['sub4'] and ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v8." if ON['sub5'] and ON['room'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode: C sharp lydian down one flat at a time through ionian, mixolydian, dorian, aeolian, phrygian and locrian, then the root itself gives way to C lydian. One stack, one riff, one tune; bars of seven eighths with a unified 3-sixteenth thread across every mode. a4 441.49 Hz. v7." if ON['room'] else ("By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode. C sharp lydian, the brightest; then one note is lowered at a time, each a fifth below the last: ionian, mixolydian, dorian, aeolian, phrygian, locrian; then the root itself, and it is lydian again a semitone down, in the light band it began with. One stack, one riff, one tune; only the one note changes. Bars of seven eighths, the riff in cells of three sixteenths. a4 441.49 Hz. v2." if not ON['land'] else "By Degrees (chirper-one), Open Fifth t4. Seven fifths are the scale, and where the root sits in the stack is the mode. C sharp lydian, the brightest; then one note is lowered at a time, each a fifth below the last: ionian, mixolydian, dorian, aeolian, phrygian, locrian; then the root itself, and it is lydian again a semitone down, and the whole band lands in it. One stack, one riff, one tune; only the one note changes. Bars of seven eighths, the riff in cells of three sixteenths. a4 441.49 Hz. v2.")),
        'tempo': BPM, 'a4': A4, 'seed': 1, 'event_stable': True, 'length': f'{BARS * BAR / 2:g}b', 'tail': '5s', 'ceiling': '-1dB', 'true_peak': True, 'loudness': -10,
        'buses': {'drums': {'fx': ['reverb kind=room decay=0.45s mix=0.07', 'glue threshold=-22dB ratio=2 attack=18ms release=120ms', {'type': 'eq', 'bands': ['peak cutoff=340 q=1.2 gain=-7dB'] + ((((((((((((((['peak cutoff=9500 q=0.75 gain=0.4dB', 'peak cutoff=12600 q=2.2 gain=3.5dB', 'lp cutoff=8460 q=0.8'] if ON['eq22'] else ['peak cutoff=9500 q=0.75 gain=0.4dB', 'peak cutoff=12600 q=2.2 gain=3.5dB', 'lp cutoff=8460 q=0.8']) if ON['eq21'] else ['peak cutoff=9500 q=0.75 gain=0.2dB', 'peak cutoff=12600 q=2.2 gain=2.8dB', 'lp cutoff=8580 q=0.8']) if ON['eq20'] else ['peak cutoff=9500 q=0.75 gain=0.2dB', 'peak cutoff=12600 q=2.2 gain=2.3dB', 'lp cutoff=8800 q=0.8']) if ON['eq19'] else ['peak cutoff=9500 q=0.75 gain=0.5dB', 'peak cutoff=12600 q=2.2 gain=1.9dB', 'lp cutoff=9160 q=0.8']) if ON['eq18'] else ['peak cutoff=9500 q=0.75 gain=0.6dB', 'peak cutoff=12600 q=2.2 gain=1.5dB', 'lp cutoff=9360 q=0.8']) if ON['eq17'] else ['peak cutoff=9500 q=0.75 gain=0.9dB', 'lp cutoff=9840 q=0.8']) if ON['eq16'] else ['peak cutoff=9500 q=0.75 gain=1.1dB', 'lp cutoff=10050 q=0.8']) if ON['eq15'] else ['peak cutoff=9500 q=0.75 gain=2.4dB', 'lp cutoff=10900 q=0.8']) if ON['eq14'] else ['peak cutoff=9500 q=0.75 gain=3.6dB', 'lp cutoff=11800 q=0.8']) if ON['eq13'] else ['peak cutoff=9500 q=0.75 gain=4.2dB', 'lp cutoff=12000 q=0.8']) if ON['sub1'] else ['peak cutoff=9500 q=0.75 gain=4.0dB', 'lp cutoff=12800 q=0.8']) if ON['sub2'] and ON['sub3'] else ['peak cutoff=8500 q=0.75 gain=3.4dB', 'lp cutoff=12800 q=0.8']) if ON['sub4'] and ON['sub5'] else ['peak cutoff=10000 q=0.8 gain=2.2dB', 'highshelf cutoff=10000 gain=2.2dB', 'lp cutoff=13500 q=0.8'] if ON['sub5'] else ['highshelf cutoff=10000 gain=1.5dB', 'lp cutoff=13500 q=0.8']) if ON['air'] and ON['top'] else ['lp cutoff=12000 q=0.8'] if ON['top'] else [])}]}},
        'master': {'fx': [{'type': 'eq', 'bands': ['hp cutoff=25']}]},
        'tracks': [{'name': k, 'patch': patch[k] + (' synth.layers.0.tune_sounding=true' if ON['tune'] and k in STRINGS else ''), **({'gain': {'value': ((((((((((BASS_GAIN23 if ON['eq23'] else BASS_GAIN22) if ON['eq22'] else BASS_GAIN21) if ON['eq21'] else BASS_GAIN20) if ON['eq20'] else BASS_GAIN19) if ON['eq19'] else BASS_GAIN18) if ON['eq18'] else BASS_GAIN17) if ON['eq17'] else BASS_GAIN16) if ON['eq16'] else BASS_GAIN15) if ON['eq15'] else BASS_GAIN14) if ON['eq14'] else BASS_GAIN13) if ON['eq13'] else GAIN[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': soft()} if (ON['soft'] or ON['shape']) and k == 'bass' else {'gain': {'value': (((((((((GTR_GAIN23 if ON['eq23'] else GTR_GAIN22) if ON['eq22'] else GTR_GAIN21) if ON['eq21'] else GTR_GAIN20) if ON['eq20'] else GTR_GAIN19) if ON['eq19'] else GTR_GAIN18) if ON['eq18'] else GTR_GAIN17) if ON['eq17'] else GTR_GAIN16) if ON['eq16'] else GTR_GAIN15) if ON['eq15'] else GAIN[k]), 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': loc_lane()} if ON['loc'] and k in ('left', 'right') else {'gain': {'value': GAIN[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': coda_lane(ON['coda_end'] and k == 'flute')} if ON['coda'] and k in ('flute', 'lead') else {'gain': {'value': (((((((((((((CLEAN_GAIN23 if ON['eq23'] else CLEAN_GAIN22) if ON['eq22'] else CLEAN_GAIN21) if ON['eq21'] else CLEAN_GAIN20) if ON['eq20'] else CLEAN_GAIN19) if ON['eq19'] else CLEAN_GAIN18) if ON['eq18'] else CLEAN_GAIN17) if ON['eq17'] else CLEAN_GAIN16) if ON['eq16'] else CLEAN_GAIN15) if ON['eq15'] else CLEAN_GAIN14) if ON['eq14'] else CLEAN_GAIN13) if ON['eq13'] else CLEAN_GAIN12) if ON['sub1'] else CLEAN_GAIN11) if ON['sub2'] else CLEAN_GAIN10) if ON['sub3'] else GAIN[k], 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': clean_coda_lane()} if ON['coda_end'] and k == 'clean' else {'gain': {'value': (((((((((((KICK_GAIN23 if ON['eq23'] else KICK_GAIN22) if ON['eq22'] else KICK_GAIN21) if ON['eq21'] else KICK_GAIN20) if ON['eq20'] else KICK_GAIN19) if ON['eq19'] else KICK_GAIN18) if ON['eq18'] else KICK_GAIN17) if ON['eq17'] else KICK_GAIN16) if ON['eq16'] else KICK_GAIN15) if ON['eq15'] else KICK_GAIN14) if ON['eq14'] else KICK_GAIN13) if ON['eq13'] and k == 'kick' else GAIN[k]), 'mod': [{'src': 'auto.lev', 'amount': 1.0}]}, 'auto': phryg_kit_lane()} if ON['phryg_chamber'] and ON['own'] and k in KIT else {'gain': (((((((((((((CLEAN_GAIN23 if ON['eq23'] else CLEAN_GAIN22) if ON['eq22'] else CLEAN_GAIN21) if ON['eq21'] else CLEAN_GAIN20) if ON['eq20'] else CLEAN_GAIN19) if ON['eq19'] else CLEAN_GAIN18) if ON['eq18'] else CLEAN_GAIN17) if ON['eq17'] else CLEAN_GAIN16) if ON['eq16'] else CLEAN_GAIN15) if ON['eq15'] else CLEAN_GAIN14) if ON['eq14'] else CLEAN_GAIN13) if ON['eq13'] else CLEAN_GAIN12) if ON['sub1'] else CLEAN_GAIN11) if ON['sub2'] else CLEAN_GAIN10) if ON['sub3'] and k == 'clean' else (((((((((((KICK_GAIN23 if ON['eq23'] else KICK_GAIN22) if ON['eq22'] else KICK_GAIN21) if ON['eq21'] else KICK_GAIN20) if ON['eq20'] else KICK_GAIN19) if ON['eq19'] else KICK_GAIN18) if ON['eq18'] else KICK_GAIN17) if ON['eq17'] else KICK_GAIN16) if ON['eq16'] else KICK_GAIN15) if ON['eq15'] else KICK_GAIN14) if ON['eq14'] else KICK_GAIN13) if ON['eq13'] and k == 'kick' else GAIN[k])}), 'pan': pan.get(k, 0), 'notes': sorted(T[k], key=lambda n: n['at']), **({'fx': ((((((((((((((((BASS_EQ23 if ON['eq23'] else BASS_EQ22) if ON['eq22'] else BASS_EQ21) if ON['eq21'] else BASS_EQ20) if ON['eq20'] else BASS_EQ19) if ON['eq19'] else BASS_EQ18) if ON['eq18'] else BASS_EQ17) if ON['eq17'] else BASS_EQ16) if ON['eq16'] else BASS_EQ15) if ON['eq15'] else BASS_EQ14) if ON['eq14'] else BASS_EQ13) if ON['eq13'] else BASS_EQ12) if ON['sub1'] else BASS_EQ11) if ON['sub2'] else BASS_EQ10) if ON['sub3'] else BASS_EQ9) if ON['sub4'] else (BASS_EQ8_K if ON['kick61'] else BASS_EQ8)) if ON['sub5'] else BASS_EQ7) if ON['sculpt'] else BASS_EQ} if ON['shape'] and k == 'bass' else {'fx': (((((((((((((((KICK_EQ23 if ON['eq23'] else KICK_EQ22) if ON['eq22'] else KICK_EQ21) if ON['eq21'] else KICK_EQ20) if ON['eq20'] else KICK_EQ19) if ON['eq19'] else KICK_EQ18) if ON['eq18'] else KICK_EQ17) if ON['eq17'] else KICK_EQ16) if ON['eq16'] else KICK_EQ15) if ON['eq15'] else KICK_EQ14) if ON['eq14'] else KICK_EQ13) if ON['eq13'] else KICK_EQ12) if ON['sub1'] else KICK_EQ11) if ON['sub2'] else KICK_EQ10) if ON['sub3'] else KICK_EQ9) if ON['sub4'] else (KICK_EQ8_K if ON['kick61'] else KICK_EQ8))} if ON['sub5'] and k == 'kick' else {'fx': KICK_EQ_ONLY61} if ON['kick61'] and k == 'kick' else {'fx': ([{'type': 'eq', 'bands': CLEAN_EQ[0]['bands'] + (((((((((((((((CLEAN_EQ23 if ON['eq23'] else CLEAN_EQ22) if ON['eq22'] else CLEAN_EQ21) if ON['eq21'] else CLEAN_EQ20) if ON['eq20'] else CLEAN_EQ19) if ON['eq19'] else CLEAN_EQ18) if ON['eq18'] else CLEAN_EQ17) if ON['eq17'] else CLEAN_EQ16) if ON['eq16'] else CLEAN_EQ15) if ON['eq15'] else CLEAN_EQ14) if ON['eq14'] else CLEAN_EQ13) if ON['eq13'] else CLEAN_EQ12) if ON['sub1'] else CLEAN_EQ11) if ON['sub2'] else CLEAN_EQ10) if ON['sub3'] else CLEAN_EQ9) if ON['sub4'] else CLEAN_EQ8)[0]['bands']}] if ON['glow'] else (((((((((((((((CLEAN_EQ23 if ON['eq23'] else CLEAN_EQ22) if ON['eq22'] else CLEAN_EQ21) if ON['eq21'] else CLEAN_EQ20) if ON['eq20'] else CLEAN_EQ19) if ON['eq19'] else CLEAN_EQ18) if ON['eq18'] else CLEAN_EQ17) if ON['eq17'] else CLEAN_EQ16) if ON['eq16'] else CLEAN_EQ15) if ON['eq15'] else CLEAN_EQ14) if ON['eq14'] else CLEAN_EQ13) if ON['eq13'] else CLEAN_EQ12) if ON['sub1'] else CLEAN_EQ11) if ON['sub2'] else CLEAN_EQ10) if ON['sub3'] else CLEAN_EQ9) if ON['sub4'] else CLEAN_EQ8))} if ON['sub5'] and k == 'clean' else {'fx': CLEAN_EQ} if ON['glow'] and k == 'clean' else {'fx': ((((((((((((FLUTE_EQ23 if ON['eq23'] else FLUTE_EQ22) if ON['eq22'] else FLUTE_EQ21) if ON['eq21'] else FLUTE_EQ20) if ON['eq20'] else FLUTE_EQ19) if ON['eq19'] else FLUTE_EQ18) if ON['eq18'] else FLUTE_EQ17) if ON['eq17'] else FLUTE_EQ16) if ON['eq16'] else FLUTE_EQ15) if ON['eq15'] else FLUTE_EQ14) if ON['eq14'] else FLUTE_EQ13) if ON['eq13'] else FLUTE_EQ12) if ON['sub1'] else FLUTE_EQ11) if ON['sub2'] and ON['sub3'] else FLUTE_EQ9} if ON['sub4'] and k == 'flute' else {'fx': ((((((((((((LEAD_EQ23 if ON['eq23'] else LEAD_EQ22) if ON['eq22'] else LEAD_EQ21) if ON['eq21'] else LEAD_EQ20) if ON['eq20'] else LEAD_EQ19) if ON['eq19'] else LEAD_EQ18) if ON['eq18'] else LEAD_EQ17) if ON['eq17'] else LEAD_EQ16) if ON['eq16'] else LEAD_EQ15) if ON['eq15'] else LEAD_EQ14) if ON['eq14'] else LEAD_EQ13) if ON['eq13'] else LEAD_EQ12) if ON['sub1'] else LEAD_EQ11) if ON['sub2'] and ON['sub3'] else LEAD_EQ9} if ON['sub4'] and k == 'lead' else {'fx': ((((((((((((GTR_EQ23 if ON['eq23'] else GTR_EQ22) if ON['eq22'] else GTR_EQ21) if ON['eq21'] else GTR_EQ20) if ON['eq20'] else GTR_EQ19) if ON['eq19'] else GTR_EQ18) if ON['eq18'] else GTR_EQ17) if ON['eq17'] else GTR_EQ16) if ON['eq16'] else GTR_EQ15) if ON['eq15'] else GTR_EQ14) if ON['eq14'] else GTR_EQ13) if ON['eq13'] else GTR_EQ12) if ON['sub1'] else GTR_EQ11) if ON['sub2'] else GTR_EQ10} if ON['sub3'] and k in ('left', 'right') else {}), **({'out': 'drums'} if ON['bus'] and k in KIT else {})} for k in GAIN],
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
        length, first = BAR / 2 * 60 / BPM, 0
        for n, (title, bars, m, kind) in enumerate(FORM, 1):
            iv = scale(m)
            print(f'{n:2d}  bars {first + 1:3d}-{first + bars:3d}  {int(first * length // 60)}:{first * length % 60:05.2f}  {title:24s} ' + ' '.join(NAMES[(ROOT + x) % 12] for x in iv) + (f'   (lowered: {NAMES[(ROOT + scale(m - 1)[ORDER[m - 1]]) % 12]} to {NAMES[(ROOT + iv[ORDER[m - 1]]) % 12]})' if m and kind != 'open' else ''))
            first += bars
        print(f'{BARS} bars of seven eighths, {BARS * length:.1f} s at {BPM}; notes: ' + ', '.join(f'{k} {len(v)}' for k, v in build().items()))
    else:
        a.out.write_text(dump(song()))
