# chirpers17 — sound bank

Record each original rig or sound here with its track, source, performance controls, routing, and any later reuse. Reusable patches also appear in bank.md after the library check.

## 01 · Kill the Flywheel · v1

**Jaw and pawl.** Two eight-strings in F. In src/chirpers17-t1.py, axle()
sets the pick and pickup points. On the left, 0.091 and 0.074 into a 5150;
on the right, 0.144 and 0.119 into a Nolly. Vary the palm pressure per pick,
reverse the stroke with expr.up and leave the right hand a little late.
At the lifts, play a fifth on the left and an octave on the right. Both
pedals feed sagging triodes with blocking and feedback. Blend two cabinet
impulses, centre each mic, shape the low mids, then gate and pan.

**Two motors.** Inverter: pressure moves the pulse width and the resonant
low-pass against a detuned saw. Through a Lockhart folder into the same
compressor as both guitars. Rotor: sweep a saw inside the period of a sine
and narrow a second pulse while the note bends. Use expr.load for tooth
speed and expr.pull for semitones. Follow with a Serge folder and a plate
that ducks under its own dry input. Close the plate with the band.

**Bearing.** Read the left pick back six times during the siren. Reverse
two of the six, then invert that pattern. When the drive cuts out, read
the open F eleven times, one semitone slower on each pass. Widen the gaps,
swing it across the room and lower the ring modulator's carrier as it stops.

## 02 · Dead Man's Switch · v1

**Two hands.** In src/chirpers17-t2.py, left is ct-bite-stop-l, a downpick
into a Nolly and 2×12, pick point 0.127, tight 115. Right is ct-chug-stop-r
into a 5150 and the darth-genocider impulse, pick point 0.154, tight 119.
Separate seeds, plates off. Right drops the top octave on open chords.
Set expr.pm to 0.95 for the short punches, 0.58 for the teeth, 0 for open.
The two track gains differ by 4.3 dB to centre the pair.

**Motor.** Double selected picks an octave up with a sine and a detuned saw.
Drop 4½ semitones in 78 ms. Drive a Lockhart folder with 10 dB of gain;
the load lane opens the pre-filter and pushes the fold count together.
Roll off below 105 Hz and above 3.9 kHz. Leave it running under the two
exposed GR-300 bars. The high answer uses three saws, a lower octave and
a narrow pulse through a metal Z-plane filter. No samples of the references.

## 03 · The Hounds Are In · v1

**Across the fence.** In src/chirpers17-t3.py, play the two m8 bridges
at 0.16 and 0.086 of the string. The left hand goes through a screamer
and Gojira, the right through a parallel Rat and Mark. Both hit a pair
of cabinet impulses with cone breakup and a short room. High shelf after
the mic. Close the gates before the two small picks, then compress together.
Drive the pick bass down from the kick. Put the snare and hats through
a parallel crushed return, leave the kick out of that room.

**The mouth.** A sine at 1.997 times the fundamental bends the phase
of a second sine. Open the low-pass with the same pressure that raises
the modulation index. Put three saws and pink air into the horn with it.
In say(), move the vowel from the back of the mouth to the front while
the separate jaw lane opens and closes the Banshee driver. The pitch dips
at the end of the E. No words. In gang(), use three glottal sources, two
slightly apart and a third down an octave. Push them into tape.

**The chain.** Strike a modelled rail with the loose links damped. Let
them fly on the rebound. Send that and both mouths to a dotted sixteenth
echo into a small room. Ride the return down as the pack gets closer.

## 04 · The Bell Foundry · v1

**Hand and machine.** In src/chirpers17-t4.py, ct-wall-stop-l-2 and
ct-wall-stop-r-2 drive Recto stacks at tight 96. Pick points 0.114 and
0.165, mics at 0.32 and 0.49 on modern 4×12s, plates off. Shorten the
right hand by a tick and add the octave there on long open fifths.
Double only the strong blows with a sine and its octave, ducked on kick.
The kick leaves the first three guitar strokes alone.

**Bellows.** Pulse width rocks at 2.6 Hz against a saw just above the
octave. Let the reed scoop up 2.6 semitones as its low-pass closes.
Use the pressure lane to trade odd and even bands in a Moog 914 model.
In the gap, hold this sound under a short church bell. The bell has a
heavy clapper, little swing and a hand-damped 285 ms release; the hall
stays out of the rhythm guitars. The mill swaps the clapper for a
Tempest drum. A tapped Chapman string runs off the back of those hits.

## 05 · Gravity Knife · v1

**Edge and tang.** In src/chirpers17-t5.py the two m8 players pick at 8.4
and 19.4 percent of string length. Raise pick hardness to 0.84, shorten
the right stroke and let the two wrists mute by different amounts. Put
a screamer against a parallel Rat, Nolly against 5150. Both take the
Darth Genocider impulse with a little room, mixed with Cookie Monster
on the left and Kitten Slayer on the right. Take a scoop at 415 Hz before
closing the gate. Compress together. Key the bass pump from the kick.

**Knife.** Apply pressure to a nail violin. The bow catches and slips as
the block bends into pitch. Track the pressure with a detuned pair of
saws an octave up. A triangle below keeps a pitch under the scrape.
Move the symmetry and depth of the Buchla folder on a separate stroke
curve. In bow(), fall tips the whole instrument an octave down as the
bow leaves the string. Send this and the snare through a high-passed
dotted eighth echo and plate. In wire, take the whole scene back 5.2 dB
after the limiter. Bring it closer as the roll builds.

**Gleam and halo.** Two m8 lead guitars, offset attacks, each with a
singing Mark amp, vibrato and its own tail. Give them the same string
at the end of the answer, then move the upper voice again on the return.

## 06 · Minefield Disco · v1

**The spring.** In src/chirpers17-t6.py combine the acid diode ladder and
a sine. Each pluck moves the low-pass with expr.bite. Let expr.pull fall
five semitones on the upper B; in the runs drop twelve on the last beat.
The charge lane opens the ladder and adds more Shredmaster pedal. Duck
the bass 4.8 dB on the kick, with 78 ms release. The kick drops through
25 semitones in 24 ms onto F#2 with a quieter sine an octave down. Put
a high-passed metal beater over selected blows and clap just behind
the snare.

**The scratch.** Two m8-emg rigs: 5150 on the left, Mark on the right,
pick points 0.104 and 0.153. Vary upstroke and palm with the wrist.
Disable sympathetic ringing and plates. The saturated amps can make a
dead pick as loud as a chord. Shorten the scratch and follow the palm
with a post-cabinet gain dip on the hush lane. Open it again on D.
For the lead, add an expr.curl path to ct-lead-wah and lean into a
whole-tone bend as the pedal moves forward.

## 07 · Black Mass Transit · v1

**Two cabs.** In src/chirpers17-t7.py take two m8 pickups. Screamer to
5150 on the left, Rat into Modern on the right. Run the Cookie Monster
and Kitten Slayer responses into different blends with Darth Genocider.
Give the left hand the fifth, the right the octave. Drag the right pick
by a few milliseconds. Choke the high gain before the snare with a 12 ms
gate hold and 24 ms release. The kick ducks the bass for 74 ms.

**The boiler.** Give a steam calliope a saw just below the octave and
a high sine near unison. Pressure changes its pitch and tone. Open the
shutters twice in one breath and couple the tremulant to the shutters.
Bend the last D down a semitone across the picks. Spin the horn up through
the gap at 2:05. The pressure and shutters follow each note; the rotor
follows the section. High-pass the station echo at 480 Hz.

**The engine.** Put Bourdon an octave under Bombarde, opening both the
mixture and shutters on the upper pipes. The piston has its own pitch:
a short phase-modulated sine with the cam turning 3.41 times as fast.
At each strike drop pitch, modulation and filter together. Add a breath
of pink noise and crush a parallel copy.

## 08 · Nothing Turns · v1

**Jaw and intake.** In src/chirpers17-t8.py the left is m8-bkp-l into
a Gojira at tight 125, the right m8-mark-2 into a Mark at 99. Pick at
0.101 and 0.146, pick up at 0.079 and 0.102. Keep the two cabinet blends
dry. On the long blows voice a fifth on the left, an octave on the right.
The intake is a ten-partial Chebyshev reed with a half-speed saw and air
noise. Increase its index and level, open the filter and pull the pitch
up into the next pick. Follow with a Small Stone phase bank and move the
return gain with pressure. Give it the gap, not the entire stroke.

**Clutch and arc.** Short Easel plucks with a crushed parallel component
take the missing guitar attacks. The high line alternates a bridge pickup
and an electronic arc: Neuron resynthesis, a lower saw and a slightly
sharp sine. Use expr.bloom to move the spectrum, expr.bend for pitch.
The arc also runs down the closing siren. Leave only the dry low strings,
bass and physical kick at the stop.

## 01 · Kill the Flywheel · v2

**Bent steel.** In src/chirpers17-t1.py steal() gives the lead a late
pick and a pitch path in semitones. Keep the pitch level at first, haul
it past a fret, push to the top, relax four cents and settle. Let the
delayed vibrato in m8-lead-guitar move around the landing. The turn
back to B is one fret. The jump from F takes six.

**Make room.** Take the call away from the synth before giving it to
the guitar. Thin the guitar below 232 Hz and take a notch at 423 Hz.
Move a cut at 356 Hz across the band, deepest on the wide chords. Open
the low mids back up for the final descent. Ride the roll back after
the limiter and restore full level before the low F.

## 02 · Dead Man's Switch · v2

**Hookline.** In src/chirpers17-t2.py let a third player answer in the
gaps. Start from m8-tight. Pick at 0.174, pickup at 0.157. Ease the Gojira
back to 0.55 gain and 0.37 on the overdrive. Keep the two cabinet mics
but turn off sympathetic strings, room and plate. Start the long F#5 and
A5 notes two frets low, then bring expr.pull to zero by the final third.
Release in 19 ms and mix just 4.6% of a dotted eighth back in so the G#
doesn't sit over the E. The GR takes the line on the second refrain.

**Clock.** In the seven, save the china for the downbeat and alternating
third beats. Use a longer hat on two and four, then the ride bell on the
second circuit. Drop the clock by 1.7 dB just for the pit.

## 03 · The Hounds Are In · v2

**Teeth on the link.** In src/chirpers17-t3.py tug() makes one score
gesture do two jobs. Let the pitch of the picked string hold for the
attack and catch on a link as the rail hits. Pull the right string a
little less than the left. Slip below pitch on release. The first pull
takes the fifth up 1.4 semitones. Keep the change local to the pick:
the bass underneath stays on its fret.

**Leave a breath.** Cut the string off before the snare rather than
putting a gain dip across the band. Back the talkbox and pack down
around 4 and 12 of the wide bars. Restore both voices before the answer.
On the way out of the first chase, push 192 Hz and ease 413 Hz. The move
follows the form and falls away before the stop for The Bell Foundry.

## 04 · The Bell Foundry · v2

**Bow the clapper.** Track 5's nail violin suggested the upper voice in
src/chirpers17-t4.py. Drive a nail violin and a bowed cymbal rim with
one pressure curve. As the pressure rises, move the formants and widen
a pulse oscillator. The rim can go inharmonic without losing the note.
Pull the long strokes up from a semitone and a half below. On short
ones start just sharp and lean down. Leave only 25 ms of release.

**Make room for the answer.** Take a moving notch at 351 Hz out of the
bellows, then damp the body of the church bell around 393 Hz in the
furnace and the ring changes. Restore it for the exit. On the last
refrain let the pipe organ start only in bars without a clapper strike.

## 05 · Gravity Knife · v2

**The catch.** In src/chirpers17-t5.py duel() gives the second hand
a late pick, about six milliseconds behind its subdivision. Both leads
keep their vibrato. Take the lower player up an octave halfway through
the chase. Move the last fifth in the rhythm parts across the snare:
a muted pick on 10, then both strings on 13. Keep the hole for the
two leads when they come back high.

**The strand.** In blade() pull the triangle and saw pair down 120 dB
with bare. Keep the nail violin, pressure, falling bend and moving
folder. Omit the ride bell on the long Bb. Let the 395 Hz cut reach
full depth in the break. Release it before the last three bars. The
room still goes through the 5.2 dB ride after the limiter.

## 06 · Minefield Disco · v2

**Fret and key.** In src/chirpers17-t6.py, put a muted clavinet an
octave above a fretted bass and let them share a short envelope.
On the pops raise the key level, throw the low-pass open and start
the note sharp. Delay the pop by one tick, just under ten milliseconds.
Leave the low B on the grid. Feed a little of the combination through
a Mu-Tron octave divider and keep the compressor slow enough to let
the front of the note through. In the lights-out section take a
separate 355 Hz dip on the acid bass, off again before the kick returns.

## 07 · Black Mass Transit · v2

**The guard.** In src/chirpers17-t7.py take m8-lead-guitar and pull
into each held note from just under a tone below. Go slightly sharp
then level out as the vibrato comes in. On a short pick move just
eleven cents up to the note. Keep the wrist about 5.6 ms late and
place the lead just left of centre. Cut below 260 Hz and make room
at 470 and 2230 Hz for the steam whistle.

**The valve.** Snap the D bend shut in 1.41 sixteenths instead of
3.59. The direct whistle clears the Db by about 61 ms on the grid.
Let the station echo keep moving across it. Keep the rhythm gates,
especially on the paired sleepers and the middle of the three chords.
Bring in a moving cut at 391 Hz on the climb, release it for the
tunnel and let the bottom of the whistle through on the way home.

## 08 · Nothing Turns · v2

**Pawl.** In src/chirpers17-t8.py, give a phase-distortion ring synth
a pulse just under an octave below and a triangle on the
note itself. On long notes wind it up from an octave down. Move phase
distortion, pulse width and low-pass cutoff together. On short notes
let all three snap shut. Use the intake's pressure to move the bias of
a gated fuzz. Leave the guitar's delay audible during synth answers
but make the synth stop dead when the guitar takes over.

**Make the high line lighter.** Drop the long octave doubles from the
second refrain. Leave one short reply from the sustaining string and
take a moving dip at 354 Hz on the arc. As the guitar slows, trim
the cabinet body at 373 Hz. Restore both before the brake.

## 01 · Kill the Flywheel · v3

**Use the pick twice.** In src/chirpers17-t1.py rake() moves both
hands on a dead upstroke. Send the left to the bearing bus and take
six short cuts out of the attack. Read them alternately forwards and
backwards. Start seven semitones up and drop two on each pass. Let
the cuts get longer as the gaps widen and move them across the kit.
Reverse the pan and the first cut on the second pair of scrapes.
At 0:50.10 take a different route: put the dead pick into the sixth
cut of the rising alarm, without adding a seventh.

**Bass hand.** Use less palm on the octave than on the way up.
Play the top note with pop. In the drive patch it takes the string
buzz from 0.18 to 0.75. Keep the kick duck on that hand even when it
walks away from the guitar. Leave the octave inverter on the guitar
accents rather than making it follow the bass player.

**The wide chords.** Cut around 377 Hz as the two hands open out.
Keep the old 356 Hz curve underneath. Take the edge off the roll and
the answering hits with a shelf at 6.5 kHz. Lift the first wide refrain
0.83 dB after the limiter. Leave the final wide return unridden.

## 02 · Dead Man's Switch · v3

**Bypass.** In src/chirpers17-t2.py, take bass-pick-di out of the rig.
Pick at 0.215, reverse the stroke on odd sixteenths and mute by
hand. Choke the string in 24 ms. A clean bass carries the low note,
with 46% Guv'nor for the upper harmonics. Give the attack 13 ms
before the compressor catches it. Let the last F# fall in stages:
0 0 -3 -9 -12. Pull this bass back as the band drops out, then raise
it and the answer from the oscillator on separate gain curves.

## 03 · The Hounds Are In · v3

**Loose string.** In src/chirpers17-t3.py loose() puts a short
upstroke on one pickup. Slide from 1.16 semitones below on the
left and 1.89 on the right. The left hand lets go a little flat.
Leave the pull on the pinches: opposite directions, different
attacks, one chain. For the comparison, set the amount on expr.loose
to zero without changing the pitch response to expr.tug.

**Two feet.** In pursuit and sprint, accent 0 and 10 and feather
the extra kicks. Add a little at 91 Hz on the foot and 201 on the
snare. Stop the pick early when the five puts it just before the
snare. Let the level drop with the hats in pack. Make the gain ride
after the limiter so it leaves the peaks of the fast sections intact.

## 04 · The Bell Foundry · v3

**Swarf.** In src/chirpers17-t4.py put a narrow pulse at 4.003 times
the pitch of the picked Rick, with a sine under the string. Drive both
the pulse width and the low-pass cutoff with an 89 ms envelope. Release
in 21 ms. Mix 54% Guv'nor back in, cut at 358 Hz and lift at 1260 Hz.
Pull the bass back when the full guitar chords return. The two clipped
guitar answers on 2 and 5 have neither bass nor kick beneath them.

## 05 · Gravity Knife · v3

**Draw the blade.** In src/chirpers17-t5.py release() bows a B
starting a semitone flat. Bring it up over the snare. Keep the nail
moving under the note with a second, smaller bend and two changes
of pressure. Use the same bare control as the exposed Bb at 2:13.85,
but as a path. The saw pair and triangle start 120 dB down. Open them
as the two guitars catch the note. Compare with the oscillators on
from the first instant, keeping the same bow and folder.

**Take off the burr.** Ease the shelf above 7.2 kHz down through
the ratchet and take it down further for the high duel. Leave the
opening guitar attack, exposed bow and last handoff alone.

## 06 · Minefield Disco · v3

**Three ways down.** In src/chirpers17-t6.py play the same four
attacks as a thumb pop, a guitar fifth and a saw. On the low strings
open both outer notes, palm both inner notes. On the saw keep the
middle notes short and pull the last note up a semitone. On bass
the pop arrives one tick behind the guitar grid. Put the four kicks
back exactly on the quarters while these parts change hands.
In the sprint double the snare with the 909 clap for one sixteenth.
Start the clap two ticks after the snare, not right on top.

## 07 · Black Mass Transit · v3

**Between the wheels.** In src/chirpers17-t7.py steal() puts the
first stroke of each pair on the way up. Mute it for a short pick
and open out on the way down. Let the bass follow both. Strike the
organ on 0 5 10 in the first trade and hold a fifth in the second.
On the fourth bar swap the dead pick on 10 for the crushed piston.

**Steam.** Over the fast ride ease down a shelf above 6 kHz. Give
it a second, deeper turn as the pedals walk down from D. Take it
off as the whistle and organ take over at 2:05. Keep the station
echo on when the whistle stops.

## 08 · Nothing Turns · v3

**Glass.** Take m8-clean-2 twice. Keep the player's 3/8 ping-pong
on the left. On the right remove the delay, leave a trace of chorus
and room, pick at 0.192 and move the pickup to 0.228. Keep the
attack ahead of the compressor. Dip the body at 356 Hz and lift
the edge at 2170 Hz. The high line is down 4.2 dB in the first four
bars, down 0.63 dB when it answers the jaw an octave up, and at
full level when the arc comes back.

## 01 · Kill the Flywheel · v4

**A pick in each cabinet.** In src/chirpers17-t1.py sparks() pinches
the first note on a downstroke, the second on an upstroke. Leave
the hand open. Ride the two cabinets separately for the duration
of the pinch. Pull back before the next stroke. Keep the little lag
on the right.

**Catch one.** The bearing gets the left pick, whether it comes
first or second. Run it backwards a fourth down, starting 1.52
sixteenths after the pair begins. Keep that cut close to centre,
inside the two guitars. To compare, leave the six-cut scrapes live
and mute the 21 reverse cuts.

**Back off the hats.** Bring a high shelf down around 5.8 kHz as
the fast riff falls apart. Open it up as the machine coasts. Turn
it down once more on the roll, then release before the last scrape.

**Measured, not heard.** In mono at 235–4400 Hz, compare 45 ms
either side of the pick. The first mix got 16 and 19 rises out of
42. With shorter mutes and separate rides, 42 on each seed. On the
last wide return the 4–8 kHz band is 1.1 dB above five reference
mixes, but check the individual pick edges before adding more top.

## 02 · Dead Man's Switch · v4

**Split the chord.** In src/chirpers17-t2.py keep the two different
high-gain rigs. Take the bottom of the falling line to the left
cabinet and the top to the right. Pick the first interval for 15 ticks,
the second for 9, open the hand for the third. Cut the second
player a tick early. Leave the folded motor out of those notes.
The bass takes E E B A F# instead of chasing the left hand down.

## 03 · The Hounds Are In · v4

**One chain, two ends.** Keep the heavy end on the strings. In
src/chirpers17-t3.py drag() plays a lighter piece of rail with two
pitched layers. The rattle drives the depth of a sine modulator
at 3.07 times the note frequency. Add a triangle just above twice
the frequency. Each hit chokes quickly except for the bounce: let
the metal open as the note slides down a fourth. Compare with the
pitch path disconnected, then mute the whole part in the mix.

**Room for the shell.** At the sprint, make a narrow dip around
195 Hz just before beats two and four. Release it by the time the
snare lands. On seeds 11 and 0 the 140–255 Hz rise over the previous
45 ms goes from 27 and 28 of 32 hits to 32 on both. The median
attack level moves by less than 0.1 dB. Measured, not heard.

## 04 · The Bell Foundry · v4

**Two faces.** In src/chirpers17-t4.py give a bianzhong the attack
of an anvil and the pitch of a sine. Set the hall almost dry. A
36 ms envelope opens the low-pass for the leading edge, then the
body falls back in 78 ms. Turn the hammer on the longer A: move
expr.face from 0.93 to 0.2 to drop the steel by nearly 9 dB. Leave
the mallet where it is. Release in 16 ms before the next triplet.

## 05 · Gravity Knife · v4

**Short bow.** In src/chirpers17-t5.py catch() uses a second nail
violin with less rosin, a smaller body and a shorter release. Put
the triangle at the written pitch. The bow starts a fret high and
settles against the string. Reverse that motion on the last note of
the folded phrase: start near pitch and end five semitones down.

**Snare, B, low B.** After the limiter, pull back the tail of the
snare by 4.3 dB and the tail of the unison by about 3 dB. Let each
attack come through at full level. In mono at 100–9000 Hz compare
20 ms either side of the unison. First duel +4.22/+3.81 dB, second
+4.03/+3.45. The low fifth and the snare rise too. Seeds 11/0.
Measured, not heard.

## 06 · Minefield Disco · v4

**Lean on the wah.** In src/chirpers17-t6.py bring the wah up
4.7 dB after the delay for the first three bends and the answers
to the next two. Ride it back to 3.9 dB as the phrases get shorter.
Release the ride on the toms. The double stop is a three-voice saw
with a square an octave down, high-passed at 320 Hz. Keep both
notes on the same pitch curve. Give the snare a short 909 clap
two ticks behind it under all ten bars, even in the gaps.

## 07 · Black Mass Transit · v4

**Bend after the snare.** In src/chirpers17-t7.py whistle_stop()
picks the second note up and cuts it before the first low pair.
The third attack starts a semitone low, overshoots by eight cents
and sags. On the fourth turn take it straight down to D instead.

**Leave the chord ringing.** In the last four bars of summit keep
the fifth on the pipes, the whistle, both low guitars and all five
kicks. Pull the tails down 3.8 dB before each of the paired picks,
after the limiter. In mono at 235–4400 Hz, 45 ms attack rises on
16 of 16 picks on both seeds, up from 12 and 13. At 70 ms, 15 of
16 on both. Measured, not heard.

## 08 · Nothing Turns · v4

**Pass the pick.** In src/chirpers17-t8.py use the existing two
cabinets as separate voices. Keep the left hand on its usual grid.
Give the right two upstrokes one tick late and stop them on the
grid. Keep the middle empty except for the snare and the previous
bar's plate and delay tails. No pan sweep and no new reverb. Leave
the Eb a single note, not a fifth, to expose the snare.

## 01 · Kill the Flywheel · v5

**Return spring.** In src/chirpers17-t1.py take the rotor's hard
sync and shorten the attack and release. Put the pulse just above
the third harmonic at 3.013 times the shaft speed. Sweep its width
and the filter together as the tension lets go. Keep the pitch of
the high B steady. On the answer start 1.7 semitones above the stop,
dip below it, rebound and settle a little flat.

**Throw.** Use auto.throw after the filters. Hold each note to its
side through the attack and pull it back to centre before the next
one. In the first four pairs the side changes by note and the starting
side changes by pair. No folder on this wheel: in a seven-second
solo it made a pulse before the first note. Measured, not heard.

## 02 · Dead Man's Switch · v5

**Hand the pick to the oscillator.** In src/chirpers17-t2.py use
the same register on both rigs, with a short scoop on the first
high guitar answer and a straight attack on the saw. Cut the
second of the three notes short to leave beat four clear. Put
the anvil with the snare on two instead of a low mute before it.
On the last low descent, release the MS-20 early on A and leave
the final F# a sixteenth longer.

## 03 · The Hounds Are In · v5

**Tag.** In src/chirpers17-t3.py swap the collar bass for a string
pulled away from the board. Let it hit the frets, then die in the
hand. Use expr.snap for the first layer's buzz, from 0.98 to 0.07
on the control. Keep the pitch still. Let 820 Hz through the middle.
No kick pump here. The pick follows the heel by about 3 ms.

**One player at a time.** On the other half of the pair, play both
guitars down low with the palms on. Take out the bass. The two hits
still have a kick each in fang, but the sound goes wide then narrow
or narrow then wide. Check the exchange on small mono speakers too.
The tag, flat-buzz and muted controls are separate. Measured, not heard.

## 04 · The Bell Foundry · v5

**Two lengths of tooth.** In src/chirpers17-t4.py choke the first
two chugs of each straight bar after eight ticks on the left and
seven on the right. Give the low answers two sixteenths on the grid
instead of one. Give the SynthAxe 5.1 dB more on the first four bars and
back off as it joins the bellows. Borrow the opener's gain ride
after the limiter, up 1.55 dB just for the mill. Ramp out again
before the first ring change.

## 05 · Gravity Knife · v5

**Handle.** A sine at B1 resets a saw. As the grip tightens, run
more teeth of the saw past the pin, narrow a pulse an octave up,
and open the filter. Keep the low end in tune until the last slip.
Ease out 245 Hz and duck with the kick. No send to the chute. The
amp takes 13 ms to let go.

**Catch.** Write one note across three bars. Put the teeth on a
gain lane, not the note grid. Use eight unequal pressures twice
and bring each back to zero between teeth. Move the first pulse
from 1.06 sixteenths behind the first pick to 0.21 on the repeat.
The pressure path keeps moving while that lane is down.

## 06 · Minefield Disco · v5

**Separate the attacks.** In src/chirpers17-t6.py use the short
key on the beat and let the snapped bass arrive one tick behind
the open hat. On the return, play the saw fifth B F# and the acid
B up from a semitone below on the same curve. Cut the acid at one
sixteenth and move the vinyl stop and the clipped chord onto four.
Bring the jump up 1.42 dB after limiting and ease back before G.

## 07 · Black Mass Transit · v5

**Guard.** Give the piston a second job. Take its phase modulator
down from 3.41 to 2.013 times the note. Instead of losing the pitch
as the valve opens, dip in from just below the note. Link the hiss,
filter opening and depth of modulation to one burst of air. Close
the amp in 14 ms so the two cuts stay separate.

**Two pressures.** Alternate a hard puff with a gentler one and
flip the order every bar. The falling D gets another push in both
octaves. Save a bigger push for the G above the end of the slide.
Leave the two high Gs dry at the regular pressure.

## 08 · Nothing Turns · v5

**Bite off the air.** In src/chirpers17-t8.py put the Chebyshev
reed on a second track with a different envelope. Start wide open
and a little sharp. Close down before the next sixteenth. No phase
sweep on this one. Cut 3 dB at 354 Hz and set it slightly right of
centre, opposite the metal drum. Bring the drum up 3.6 dB just
for the three exchanges. Choke the gallop picks on 3 and 11 after
half a sixteenth. Ease the master up to +1.42 dB after limiting,
then drop the ride before the high line starts.

## 01 · Kill the Flywheel · v6

**Finger.** Take a dry feed from the left guitar pickup. Cut below
355 Hz and lift the scrape around 1.93 kHz. Sit just left of centre.
Close the hand harder on the way up. A short upstroke leaves the
end of each slowing turn clear.

**Grip.** Push the taps 9.2 dB against the coasting motor. Let go
for the pair in the clear. Take back a little under half that push
when the floor toms start. Keep this hand out of the replay bus so
the wheel keeps playing the same captured F.

## 02 · Dead Man's Switch · v6

**Hold back the motor.** In src/chirpers17-t2.py catch C and G
with the low wavefolder on 9 and 12. Leave B and F# alone. Keep
the kick out of all four notes. Raise the GR by 4.2 dB after
its delay while it trades with the saw. Ride the returning hook
up 1.18 dB after the limiter and take it back down over two bars
before the final stop section.

## 03 · The Hounds Are In · v6

**Snare skin.** Put a pitched head below the break kit. Three
sines, ratios 1, 1.587 and 2.14. Keep the first 11.6 ms of the
stick to itself, then bring the skin up over 6 ms. Let it slip
down from above pitch and relax a little flat. On the rimshot
start higher and bring out the second mode.

The skin stays in the middle and out of the crush bus. Roll it
off at 735 Hz so the wires still come from the kit. Open the
gate a little each time the four-bar figure repeats.

## 04 · The Bell Foundry · v6

**Clip the second chord.** In src/chirpers17-t4.py leave the fifth
on one and three and play a single low note on two and four.
Stop it after seven ticks on the left and six on the right.
On the falling line hold D and B for twelve ticks each, four more
than E and C. Keep the taps on the right at +1.2 dB over their
usual level and bring the SynthAxe up 5.1 dB after its delay.
Release both rides before the next bell.

## 05 · Gravity Knife · v6

**Tip and heel.** The two upper players take a dry pickup feed.
Put the bridge pick on the left, the rounder pick on the right.
Cut below 508 Hz and lift the edge at 1.84 kHz. Spread them a
little further than the long notes under the open chords.

**Brake.** Ease off when the answer drops an octave. Hit the last
high E with less palm and more gain. Close each pick fast after
the attack so the next bow stroke still has a gap in front of it.

## 06 · Minefield Disco · v6

**Bring the heel down.** In src/chirpers17-t6.py keep a fifth on
one and three and a clipped single string with the keys on two
and four. In the second four bars halve the length of the fifths.
Catch the offbeat open hat before the clap. Put 2.2 dB on the
three-voice saw after the low pass. Give the wah 2.6 dB on top
of its throw for the answers. Ride the chorus after the limiter,
up 1.5 dB under the tune and 1.98 dB for the exchange.

## 07 · Black Mass Transit · v6

**Low reply.** Take the left guitar pickup through its screamer,
5150 and blended cabinet. Move close to centre. Lean into the first
stroke with the palm, let more string through on the way up.

**Stop.** Pull the feed down 33 dB after the cabinet. Start closing
the first four upstrokes about 30 ms after the pick. Give the next
three another 15 ms as the foot moves further away.

## 08 · Nothing Turns · v6

**Fold the line.** In src/chirpers17-t8.py keep the clipped fifths
on one, two and three. Put a low C on four except in the last bar.
The reply comes from a separate clean amp to the left. Run its
three effect mixes at 6%, zero and 5%. High-pass at 170 Hz and
low-pass at 6100 Hz. Ride the exchange up 1.48 dB after the
limiter and drop back before the octave stabs. Pull the two high
voices, clean answer and gong down 11 dB before beats two and
four. Open the pedal on the beat. Ride the snare up 3.4 dB in
that passage, back down before the last pair of Gs.

## 01 · Kill the Flywheel · v7

**Catch.** A smaller version of the rotary alarm. Reset a saw
against a sine, with a pulse turning just over twice as fast.
Sweep the saw from an octave above the shaft towards the next
octave and back. Narrow the pulse as the filter opens.

**Let go.** Cut below 265 Hz. Push the edge at 1.27 kHz and put
0.8 dB more behind the B. Let the note die in 3 ms so the next
chord gets its own attack.

## 02 · Dead Man's Switch · v7

**Cut the return with the note.** In src/chirpers17-t2.py shorten
the wide downstroke to two sixteenths on the answering bars.
Use a second GR just right of centre. Filter at 190 and 5800 Hz
and give it a short eighth-note repeat at 7%. Close the return
after the held C. In the last sixteenth before each of the seven
backbeats pull the whole band down 3.8 dB after the limiter.
Release on three. Leave the snare level alone.

## 03 · The Hounds Are In · v7

Hold a low plate under two guitars. Let the foot clear it for 84 ms.
Run a synced saw and a phase-modulated octave off one sine, narrow the
pulse as the load rises and turn the filter with it. Those teeth follow
the six strokes of the pack. A second motor turns in sixteenths but
loses power before the last slide. Leave the snare some empty teeth.

Choke each cabinet on its own clock. A short pitched scrape lands on
the left player's attack. Two detuned, noisy fifths sag in opposite
directions behind it. A falling kick, buckling shell and delayed wires
put a floor under the old kit. Feed the shell and the sides into the
same compressed room. Let its tail through the stop.

## 04 · The Bell Foundry · v7

**Clear the beat for the next player.** In src/chirpers17-t4.py
give the clean chord twelve ticks out of sixteen, just left of
the bell. Close the reed a triplet before three. Put the SynthAxe
to the right through an 8% short plate. It's the same line as
the fast handoff but without the long delay. Leave the distorted
pair out until the triplets start to build again.

## 05 · Gravity Knife · v7

**Slide.** Drive a moving octave and a hard-synced saw from one sine.
On the long low B start an octave up and let it fall onto the stop.
The two side rails pull apart: one bends up, one bends down. Cut their
tails at a different point on each turn.

**Spring.** The extra low voice bends under the pick, then springs
back into the gap. Change the pulse width with the bite of the note.
Keep the piston on the kick. Let the spring duck under it.

**Shell.** Throw a bent triangle, a sine and filtered noise against
a short room. Leave the room ringing when the pick shuts. Back off
the tom in front of the last high bow at 0:45 and 0:55.

## 06 · Minefield Disco · v7

**Pick and let go.** In src/chirpers17-t6.py put the new saw
slightly right and the wah just left. Let the saw carry a square
an octave down. Keep the wah dry this time. Each gets five ticks
out of twelve. Stop the low guitars and synth bass before the
answer. When the high B comes just before the snare, cut it
short too. Keep the big bends and their delay for the solo.

## 07 · Black Mass Transit · v7

**Two wheels and a steel drum.** A short sine drops onto the kick,
with a triangle just above the octave. Give the backbeat a skin and
a pitched ring. Close the noise filter as it loses pressure. Send
that drum down a short concrete passage, away from the organ hall.

**Rolling fifth.** A low string of phase modulation doubles the foot.
Let two detuned fifths skid over it, one down from the fifth and
one up from below. Cut them off just ahead of the second impact.
Pull the top off the cabinets, then let the picks come forward as
the organ holds on. Close the room with the hand on the last pairs.

## 08 · Nothing Turns · v7

**Trade the extra kick.** In src/chirpers17-t8.py play the first
and third guitar notes low, jump two octaves for the others.
The Easel answers in that high octave. When it plays on one
or three, put a low F underneath. Let the fifth on one ring for
three sixteenths without the extra sub. Trim the tail of the
last G by 6 dB. Ride the master up 1.44 dB for the four bars.
When the Easel takes the Gb or the last F, leave the kick out
of that sixteenth. Let the snare and kick mark beats two and
four without a guitar.

## 01 · Kill the Flywheel · v8

**Ram and clutch.** Drop a sine into low F with the beater. Bring
in a second tone behind the bass pick. Its triangle bends under the
pressure of the lower sine. Let the kick through before the low note
opens up. Delay the first returning cone by 3.65 ms from the grid.
Vary the length with the space until the next pick.

**Belt and plate.** Reset a saw from a narrow pulse. Pull it up on
the late accent and let it sag on the downbeat. Give the snare a falling
metal note with two uneven partials and a short spray of noise. Cut
the wash under the rimshot at 2:41.76. At 2:57.77 pull the ram back
so the foot and the bass can land on Db under the high catch.

## 02 · Dead Man's Switch · v8

**Two dry leads.** In src/chirpers17-t2.py put the bridge pickup
on the left and the GR an octave down on the right. No delay.
Move the fifth from four to the offbeat after three. Palm B on
four with the kick, leave G free of the low strings and let go
before the foot comes down on one.

## 03 · The Hounds Are In · v8

The door has two sounds. Knuckle is a pitched knock with two
inharmonic rings and a little pink noise. It falls thirteen
semitones into the note. Padlock is the rattle underneath: a sine
drives a slightly sharp octave triangle, a saw pulls against the
fifth and the whole thing slides down. Both feed the old passage
delay. Take the direct sound back under the roll.

Darken the hands as they go round the corner. Bring the scrape and
cymbal forward on the way into and out of the heavy answer. In the
middle, let the low vowel and the upper turn hold the chord together
while the sides close down. Leave the slide over the low chord at
2:35 and the exposed vowel at the end.

## 04 · The Bell Foundry · v8

**Shorten the low C.** In src/chirpers17-t4.py mute the fifth
after one triplet. Put the clean pair on 5, dry and to the left.
Let the SynthAxe pull the top string to the right on 7. Lose the
extra low A on 8 to give the snare room on beat four. Shorten
the horn and the three high notes that close the answer to track
two. Ride the master up 1.15 dB over the four bars, back to flat
by the first straight hat.

## 05 · Gravity Knife · v8

The two bows move differently. On the third answer the main bow
lifts off. The smaller one keeps striking the same frets. Change
the time it spends falling off the E: a late snap on the first
two, a slip on the third, a fall that settles onto B on the fourth.

Let the spring take the last fall an octave lower. Keep its FM
sine and pulse together but close the filter as they land. Stop
the next low pickups short of the downbeat. The palms on the two
guitars catch up to the spring in twos, then in threes. Put the
high strings just after the snare and low B, not on top of them.

## 06 · Minefield Disco · v8

**One bass, two players.** In src/chirpers17-t6.py keep the
picked bass on all eight offbeats. Put low guitars on the first
three. Give the second three to a square with a saw up an octave
and a sine down one. On E play both. Let the spring snap shut
before the new notes instead of laying a palm mute over it.
Play the keys just above B and A, D/F# and C#/E. Follow the
bass when it swaps them. Ride up 0.52 dB through the two bars.

## 07 · Black Mass Transit · v8

Two pipes. The distant one keeps turning through the old line. The driver
answers close up with extra breath at the front, a short release and a little
of the station return. Bring the second high bark back behind the first.
Dip the strings under the brass, then send the two cabinets forward as the
fast beat starts. Put the last two piston taps on the grid before the roll.

The rotor and the three-sample crusher can lose their place when a strip
goes quiet. Compare the descent and the air break from the top, not from
a short lead-in. The low reply should feel separate even in mono.

## 08 · Nothing Turns · v8

**One pick before the pick.** In src/chirpers17-t8.py take the
delay off the solo guitar and put it a little left. On the right
give the square a saw below and a sine above it. Cut the low C
on 4 short. Give the high notes five ticks out of twelve.
When the snare rings over the second high G from the synth,
double it down the octave and give the pair eight ticks.

## 01 · Kill the Flywheel · v9

**Catch the winding.** Take three bites out of the left pickup,
then one, two and three. Spin them down at the other side of the
open string. Shorten the pressed stroke to 0.46 of a sixteenth,
let the open side last 1.64 and catch the cabinet tail before the
third pick. The kick and bass keep their old lengths.

**Slow the plate.** Leave the high metal out for four bars.
The plate follows the snare to beat three. Two toms come up under
the close pair and the high bend hangs over the low B chord.

## 02 · Dead Man's Switch · v9

**Leave the amp out.** In src/chirpers17-t2.py expose the
picked DI with the parallel dirt. Leave six ticks of space
after each note of C B G. On the MS-20 use ten ticks for C,
sixteen for B, thirteen for G. Shut the filter before the next
bass stroke. Save the anvil for the fourth bar.

## 03 · The Hounds Are In · v9

**Pull on the lead.** Pick a single open string through the other
cabinet between the two short answers and the next long chord.
Slide into the fret from below. Hold the pick almost still while
the pitch falls, then shut the cabinet. Underneath, play the short
stroke of each five with one hand dead and the other half open.

**Back the snare out.** Let the kick keep its low boost through
both chases. Leave the first chase snare flat at 201 Hz, then dip
that band in the sprint. Pull the open hats and the snare noise
away together before the last slide. Keep the shell and the clicks.

## 04 · The Bell Foundry · v9

**Clear the fourth beat.** In src/chirpers17-t4.py choke the
guitars and bass on 9 after seven or eight ticks. Bend a single
string on 11 for six ticks. Keep it right of the SynthAxe and
out of its delay. Leave half a sixteenth for the pick to die
before the snare and SynthAxe.

## 05 · Gravity Knife · v9

Keep the pick close to the bridge on the upstroke. Let the string
opposite it ring nearly to the next tooth. When the first hand goes
back to B the other hand hits a dead string. The synth rails keep
moving under the space between picks.

On the synthetic shell, alternate the long low stroke with a tight
higher rim. Pitch the sine and triangle down together. Close the
noise filter as the wires fall away. Shorten the low B before the
tom. Keep the first crash in Sky, then pull the bell back and play
three short knocks on C. Leave a bright backbeat between the second
knock and the third.

## 06 · Minefield Disco · v9

**One high square.** In src/chirpers17-t6.py give spark the
same square, saw and sub as counter. Move it up an octave and
left of the bass. Clip the spring on 5 and the guitar pair on
13 so the notes on 6 and 14 can come through. Leave the clap
on the far side of the snare.

## 07 · Black Mass Transit · v9

Cut the first guitar off before the second speaks. Push the second
amp up for the answer, not both. The last open G gets nearly four
sixteenths. Keep the bass with it but let the rails fall away sooner.

Tune the shell down to B and C. Press a thumb into the short C, let
the B ring. On the last change before the tunnel, the head drops to
G under the two strings. Close the wires and pull the rim back 60 dB.
In the tunnel the scraper lets go after the low pair. Dip both sides
of the carriage when the first two whistle bends come through. Leave
the last three strokes of each roll to the kit.

## 08 · Nothing Turns · v9

**Just before four.** In src/chirpers17-t8.py use the chain's
guitar and square with separate seeds. Pan the string left and
the square right. Double the first G5 with G4, and leave the
last one single and 2.3 dB down before the snare. On 9 choke
the metal after five ticks. Let the reed have all ten.

## 01 · Kill the Flywheel · v10

The big return loses the steady china. Move the metal between china,
hat and crash. Catch the tails by hand on the iron strip after the
filter. Leave the backbeat to the snare and the pitched plate. Pull
the wires back under the wheel without losing the low knock.

Two short grabs at the rotor replace a long bend. The first slips a
fraction of a tone. The second winds up or down into the next pitch,
and the high upstroke takes it back. Ease the rhythm pair out of the
way for those three notes. Keep both cabinets working through the two
long Fs. Leave the motor out of the first long one.

## 02 · Dead Man's Switch · v10

**Cut the middle note first.** In src/chirpers17-t2.py keep
tripwire off the GR delay. Give it five ticks, four, five.
Pull the return down 20 dB between strokes. Keep the low G
full length but back off the band 5.4 dB. Leave the middle GR
attack at full gain, then get out before the snare. Use the
dry bridge patch on the left to answer it.

## 03 · The Hounds Are In · v10

At 2:24 the long high howl drops an octave and barks three times.
Close the vowel on the way down. The m8 string catches E twice;
damp the second pick, then slip from B through the fret below it.
The next low B runs down nearly ten semitones, further than the
pack voice that starts the slide.

Through the next five bars let the bass outlast the guitar pair.
Give the left amp a loose string and the right a stopped fifth.
The rasp tracks the low left pick and skips the two high C sharps.
Keep the heel on its old marks. Let the last two snare clicks out
before the long chord comes back.

## 04 · The Bell Foundry · v10

**Short valve, long pipe.** In src/chirpers17-t4.py split off
the bellows pulse, saw and sub before the filter bank. Give
the pickup a 3 ms attack, seven ticks to bend and a 15 ms
release. Stop the guitars and bass on 9 early enough to
leave the horn alone on 11.

## 05 · Gravity Knife · v10

In the return the high backbeat comes round once in four bars.
For the answering blows pull the kit wires down and bring up the
pitched shell. The first knock is shallow. The lower one follows
the chord. On each fourth bar the rim opens twice as the B drops
and the closed hat gives way to one loose stroke.

Under the last high pair, stop the low chord with both hands.
Let the first kick die with it. The right amp bites a little harder
on the way back and the bass stays down until the second pick.
The spring keeps its old stride against the new kick doubles.

## 06 · Minefield Disco · v10

**Lift the toe.** In src/chirpers17-t6.py give the short
answer the same wah as the heel. Choke it 24–26 dB after
the pick. Halve the first key's slot count and the long
low B underneath. Lift the last two landings on A and B.

## 07 · Black Mass Transit · v10

The left amp holds a fifth, the right an octave. While one rings,
the other catches the second pick upward. The bass cuts its first
stroke short and backs off the palm on the second. In the gaps
the kit trades bright wires for a low G or D with a second little
rattle in the metal.

The long fall comes from the two ranks of the organ together.
Open the pipes, drop the pressure and swell once more as the pitch
falls three semitones. Let the piston keep turning behind a shut
grille, then reopen it just ahead of the next low chord.

## 08 · Nothing Turns · v10

**Climb out of the snare.** In src/chirpers17-t8.py release
the Easel G on 9 after four ticks. Accent the short G and
let the square grow from A flat to G. Keep a high octave on
the first guitar note. On 12 put both amps and the kick
under the Easel F. Cut the band 5 dB between 8, 9, 10
and 11, then leave the last G open.

## 01 · Kill the Flywheel · v11

A string and a motor keep the wide chord turning. Let one amp
ring for nearly seven sixteenths and open the inverter up again
as the picking hand digs in. On the short chords, stop both amps
and the motor together. Give the low string to the bass player
for the gallop, with the sprung beater following the kick.

Keep the first crash and pull the ride out of the second half
of the beat. A dry hat marks the backbeat under the bright taps.
Listen for two short picks through the tail, not a louder snare.

## 02 · Dead Man's Switch · v11

**Leave the top to the GR.** In src/chirpers17-t2.py the
answer works better down at the nut than up on the bridge
pickup. Palm mute both sides. Give the left hand seven ticks
on C and B but only four on G. Drop the band 14 dB behind
that G, then come back on the long C. Hold the kit to the
kick until the two snare taps.

## 03 · The Hounds Are In · v11

Catch the wires after the stick hits. On four backbeats near
2:30, leave the drum alone and close a hand on the noise and
open hat just behind it. Start 39 ms after the grid and take
18 ms to close. Ride the noise after its plate. Let both back
up before the next quarter.

The answering guitar starts with a short two-fret dip, then
five, then an octave. The other hand keeps picking low. On
the last B let the right string ring across that second pick.

## 04 · The Bell Foundry · v11

Open the second pair of cabs after the dry intro. The pitch of the locked
saw moves against two close saws; a separate sine under it lets the kick
through. Carry that rig through the march and mill, then start it under
the last two bells before the ram. Physical shells behind the kit, with
the snare room cut at 630 Hz. Duck the extra amps, not the whole mix,
just before beat three. The two hard-panned picks release differently.
Leave a gap before the whole riff comes back at 2:48.

## 05 · Gravity Knife · v11

Move the rasp behind the knock. The spring, cymbal and high strings
ease off for a right-hand downstroke. Give the left pick 84 ms to
catch up and let the steel slider follow it up a fifth. Trade hands
on the chord. Put weight into the hand that holds its fret and open
the other amp as the string slides.

## 06 · Minefield Disco · v11

The rail behind the low picks is a short chain rattle with filtered hiss
through a dirt pedal. Don’t put it on the high replies. Vary both palms
on the extra cabs; drop them on three of the four high Bs in the bounce.
A detuned saw pair and hard-synced pulse go through a flanger, but the
sub dodges the kick on its own fader. Pull the band back just ahead of
each bass pop, not on the answering low note. Leave the bass-and-hats
break and the blackout free of the new layers.

## 07 · Black Mass Transit · v11

Take the palm off the second G. Let the centre motor catch the
first kick and delay both side voices until the next. Start them
just above and below G, squeeze them together and let the two
saws beat as they open. The last kick sets the central motor
climbing with them. Push the sync and the low pass open twice
as the pitch climbs three semitones. Stop the rasp short of the
high pipe. Keep the two guitars out of its way.

## 08 · Nothing Turns · v11

One pair of low guitars (tow, tug) plays the pick pattern, the other
(rust, oxide) rings out behind it. Leave about a sixteenth for the bright
chain replies: dip the held pair, vent, wash and steam by 7.5 dB, not
the picks. The saw motor lifts and drops against a second voice with
the kick ducked out of it. The F warning uses just that second voice,
no doubled drums. Use a quick band dip before the opening snare on
three and a shallower one before each of the twelve slow blows on three.

## 01 · Kill the Flywheel · v12

The motor follows the bass player's hand. On the two short Fs,
take the folded saw and pulse up from F2 to F3 for the upstroke.
On the long one, let the bass buzz as the palm opens. Keep the
motor on F2 and open the filter twice. Close it a little before
the bass stops. The third pick and the kick arrive together.

The gap at 2:39 comes from the players. Cut the right octave,
clip the horn to a short stab and leave the snare wire in place.
No change at the master or to the kit.

## 02 · Dead Man's Switch · v12

Give the two wide cabinets different picks and let them arrive a tick
or two apart. Two short rail and noise sounds put friction at the start
and the release. The sync motor opens its filter while the pitch falls.
Answer the sharp cymbal with a snare shell in the pit instead of hitting
both on every backbeat. On the exposed GR follow the bends with the
lower guitar. Clip its second F# and the B on the descent.

## 03 · The Hounds Are In · v12

Let the scrape come from the pick. Bend a triangle with a saw
above it and open the filter on the pink noise as the low A
pulls up. Let it slip down through the snare. Where the string
catches, pass the bend to the second vowel.

Bring the scrape up behind the attack, not on it. Give the first
bark a short push. Make the second swell into the high guitar.
Dip the closed and open hats around the two barks. Bring them
back for the stick. Leave the snare and its wire choke alone.

## 04 · The Bell Foundry · v12

Open the side cabs for the first A and C. Drag a short rail scrape
across the front and catch the string at the end. Shorten the second
A. In the mill the sync sweep and the baritone share the same bend.
Over the turn let the floor play A C A E in quarters; take the pressure
off briefly before each snare and the two half-step scoops.

## 05 · Gravity Knife · v12

Give the second kick of each double two edges. Thump the low
string under a half-closed palm. On the other side, let a loose
fifth snap down into tune. Shorten both answers on the way to
the next pick.

Stop the synth spring before the hands open out. Pull the two
high voices and cymbals back together just before the second
kick and let them up as the fifth rings. Keep the bend going
through the dip. Leave the right-hand knock before the slide.

## 06 · Minefield Disco · v12

Let the sync oscillator flex with the string. Give its noise and
filter the same pressure curve and leave the next beat clear. Pull
the long cabs down behind the answer instead of stacking the scrape
on every upstroke. Keep the second half of the solo phrase free for
the pitched taps and keys.

## 07 · Black Mass Transit · v12

Let the centre rasp start before the side saws on the first G.
Squeeze the three together on the short G. Keep the last pitch
bend running under the change of guitar chord. Dip the guitars
and saws twice, once for the little tick after the crash and once
for the snare under the bend. Then get them right out of the way.
On the second knock, take the palm off the bass, go up an octave
and let that one note ring out of the kick pump.

## 08 · Nothing Turns · v12

For a long scrape that covers the answer, take the hanging pair
and the wash out altogether. Let two cabs catch only the low grip
and its release. Shorten the round pluck before the high note.
Spread the two octaves to opposite sides and keep the snare in
the middle. Bring the suspended pair back for the second eleven.

## 01 · Kill the Flywheel · v13

Hold the left fifth open. Lift the palm on the right and turn the
last low stroke up through the strings. Bring that amp forward for
the attack and let it fall back before the hands swap. Leave the
first snare plate long. Stop the next two early, under the falling
high bend and the stutter. Move the spring's pan with its pickup
so B and C still hit opposite sides.

## 02 · Dead Man's Switch · v13

Give the high string and the octave below slightly different
starting times and let the sync oscillator open halfway through
a bend. Let the short cabs retreat just as the high pick lands.
On the second note of the pair stop the low downstroke early,
before the upper C. Keep the low pulses moving underneath.

## 03 · The Hounds Are In · v13

One dry synth plays both ends of the reel. For the blows, drop the
pitch fast and let a nearly doubled sine grind against the hub.
For the loose teeth, keep the pitch steadier, let the two sines rub
longer and cut each tap to 30 ms. A faint triangle above them gives
the ticks an edge. Run through tape, with no send to the passage.

## 04 · The Bell Foundry · v13

Open the sync saw halfway up each low bend. One cab takes the
single string, the other the fifth. A picked note inside the bell
makes the interruption sharp. Pull the crash wash out of the
reply. Delay the low pulse two ticks to meet the snare under
the whistle, then cut the motor before the little high turn.

## 05 · Gravity Knife · v13

Catch the crash just after it opens. Bring up the fifth against
the low string on the second stroke, switching sides with the hands.
Close both guitars, the runner, ballast and spring together after
the second E pair. Let the high E dip behind the last low upstroke
and rise again without another pick. No change to the kick pattern.

## 06 · Minefield Disco · v13

Leave the first bark alone. Bring two pairs of cabs in late:
sag and a low sync sweep for the long note; hard pickup and a
high pulse for the snapped one. Ease back on the rotor below
the octave so you can hear which of the two strings is sliding.

## 07 · Black Mass Transit · v13

Split the low FM voice from the two wide saws. The saws keep
rising across the second snare. Duck them just before the low
B flat lands, then bring them back around its tail. Pull the hat
and piston down behind the dry pair so the high ring has room.

## 08 · Nothing Turns · v13

Take the long scrape and crash away together. Keep the synth
and the low fifths out of each other's way: stagger the two cabs and clear room for the
ringing snare. Bring back only the edge of the roar on one
and three, then the full tail for the turn into the bends.

## 01 · Kill the Flywheel · v14

Rasp plays eight fifths, six in Sky and two in Burn. Take the
m8 through the left 5150 and blended cab but put this player just
right of centre. Pick at .18, pickup .11, coil .47, stiffness .24.
Cut 4.8 dB around 2.4 kHz after the cab. The louder take with the
top left in turned the held C into a buzzer on small speakers.

Let the shaft of the low saw make the first climb. Sweep the Db
an octave higher on the next bar. Pull the filter open twice,
catching the foot on the second turn. Notch the long answers
briefly before the kick. Lean on the pedal as the palms close.

## 02 · Dead Man's Switch · v14

Open the two low cabs from fifths to fifth against octave.
The low sync saw moves with the pick. Bring a second saw
two octaves above, then pull it down to hear the whistle.
Choke the quarter pulse under the short calls; no toms on the exit.

## 03 · The Hounds Are In · v14

Cut the two guitar strokes to different lengths. Let the bass
sit out the extra kick, pull the two saws back and hang a low G
just behind the foot. A bent pick and a short chain strike answer
the second bark together. Leave 83 ms clear before the snare.
Keep the snare and its shell on the same beat. Shorten the reel’s
last F sharp enough to put the C sharp tap 30 ms earlier.

## 04 · The Bell Foundry · v14

The right hand slides between three palm positions. Its
rattle runs into a broad fifth in one cab and an octave in
the other. Drop the long hiss underneath the bright replies.
Bring the cabs back together for the last E, not the whole march.

## 05 · Gravity Knife · v14

Trade a ringing fifth and a short palm between the two guitars.
The dead upstrokes leave room for the kick and its low G piston.
The brassy pickup is the lead guitar doubled by a bowed F above it.
Give the other guitar the E. No new patch or sample. Keep the
falling nail and its chute return, but cut the second fall short
and move the fourth behind the metal crack.

## 05 · Gravity Knife · v15

The break at 1:46.7 trades two bright jabs for a short bowed B flat
and a brass E flat against the first of two kicks. Catch the piston
with the kick tail. Both guitarists wait for the second kick, then
strike B and F sharp together, left a hair ahead. The sliding weight
hits both rails. Damp the strings and rails before the rim, then let
the high answer ring. The two hats stay out of the exchange.

## 06 · Minefield Disco · v14

Two close picks start on a low fifth and octave. A short
band of noise marks the first stroke. Sweep a synced saw up
with the next bend. Thin the old wah only when the low hand
answers. Cut the fourth kick short for the thumb.

## 07 · Black Mass Transit · v14

Pass the long fifth from iron to rust. Let the palm lift just after
the pick and bring the held side up as the other hand stops. The
answer is the bent lead from the tunnel, two short strokes with the
second up, then a longer bend from below. Give the high D less gain
than the pairs. Keep the little dip in the motor at 1:35. The extra
weight of a longer pull there took space from the crack.

## 08 · Nothing Turns · v14

The short low slide pulls a synced tooth with it. Its last
octave comes in a sixteenth and a tick behind the pick.
Let the high guitar out above the brass for one call. Keep the
shell underneath instead of sending the scratch through it.

## 01 · Kill the Flywheel · v15

Catch the cymbal by hand. The short scrape that takes its place is
six cuts of the dead guitar stroke, alternating direction and
slowing down as they cross the room. Shorten that sweep before the
low F comes back. A floor tom and a short D give the rim some
weight. Pull the left guitar and alarm down just before the rim
and each kick. The right hand answers the kick a few ms late.

## 02 · Dead Man's Switch · v15

Keep the first F# fifth ringing under the whistle. A double
in separate cabs opens from a clipped low string to an octave
against a fifth. The brass comes up through the lower octave.
Cut the wash to let the bend hang out before the drum fill.

## 03 · The Hounds Are In · v15

Take the open hats and the snare wires out from behind the rim.
Damp the two guitars after the cabinets. The low drum hits A,
then its rebound drops to F sharp as the hinges open. Let the
crash follow the left pick. Close the strings briefly before the
two barks so the foot can carry the rhythm between them.

## 04 · The Bell Foundry · v15

One string at a time in each of two cabs. Push a sync saw
up as both picks lean down. Stop the rasp behind the horn.
The snare arrives two ticks behind the foot, not on top of it.
Keep its ring and the broad chord at the turn into the wire.

## 06 · Minefield Disco · v15

Two low picks with the saw caught between them. Pull the top
string back when the beater hits, lay the spare snare shell
under the late clap. Open the low octave into the growl and
shut the room off before the exposed pluck.

## 07 · Black Mass Transit · v15

Bend a G and D together on the right. The synth enters about
50 ms later and carries the tune. The guitar scratches between
sweeps and puts an edge on the last high note. Dip both before
the paired kicks. Put the first short pick on the left
against the low axle. Choke the shell and the bright metal before
the next pair. The last roll plays behind a closed gain stage;
the kit keeps its place when the room opens again.

## 08 · Nothing Turns · v15

Round low sine with a hollow knock two ticks late. Pull it off
the glass plucks. Wide low fifth and octave into the shell with
a rising sync saw inside, then thin out the metal scratch to
leave the high guitar a gap. Leave the mirror and dry F alone.

## 01 · Kill the Flywheel · v16

Pull back the bass, folded octave and top metal as the beater
lands. Bring the bass back with the short pick. Let the octave
take longer to open. The long synth bend rides over the dry F
and the guitar fifth. Leave its two clipped answers alone.
At 2:39 the high guitar catches the fifth instead of doubling
the first kick. On small the kick is a click before the answer.

## 02 · Dead Man's Switch · v16

Dry shell between two chokes. The tooth inside the guitar
opens on the second pick of each pair, a short high bend
coming up behind. Bring the original low cab back over the
sub on C#. Pull the fader after the jet, not before it.

## 03 · The Hounds Are In · v16

Four short FM vowels through the talkbox. Add the difference from the
moving jaw and vowel paths on two short curves, then let them go.
The old lines still shape the opening. Delay the open string about
32 ms from the first kick it answers. Drag its pitch five semitones
down as the palm closes. The muted kick control still pumps the bass
and steel. Removing those ducks too leaves a low attack on every heel.

## 04 · The Bell Foundry · v16

One closed vowel beside the guitar. Open the throat of the
filter with the pitch, spread the fifth and octave to opposite
walls and let the high saw lean into tune. Give the old cabs
and chord back on the fourth toll. Keep the two sticks clear.

## 05 · Gravity Knife · v16

At 1:47.56 the piston springs up to B1. The coil follows about
25 ms later, bending F sharp down to B. On the next stroke
reverse the order. The coil flicks B flat up to F just ahead
of the low piston. Its 56 ms note gives the high pick room.
A gain ride after the filters damps both tails by 33 dB before
the next pick. No new foot or doubled guitar. The price is a
shorter upward curl than in the ringing trial.

## 06 · Minefield Disco · v16

Saw against a winding pulse. Widen the opening of the bow
in the second half of the stroke and let the pressure break
into a nail violin and cymbal on the repeat. One note in
each cab. Back the rim down and leave the high pair ringing.

## 07 · Black Mass Transit · v16

Double four stopped bass notes two octaves up. Leave them
about 89 ms each. Take the low synth and the left pick off
those four kicks. Dip the right guitar and its synth just
long enough to let the bass through. The low knock stays
with the foot. Let the left chord hit a shade late and choke
it before the next pluck. The scrape gives up a little of
its continuous rasp in exchange for the pitched bounce.

## 08 · Nothing Turns · v16

Put the bell between the low string and the foot. Two
inharmonic rings, one an octave under the other, the lower
one a tick late. Pull the cabs off the first answer so the
low sync saw and the knock underneath take the whole line.

## 01 · Kill the Flywheel · v17

Give the octave a thumb pop. Stay low through the next pair
of picks. Let the folded synth open twice within one long F
instead of plucking along. On the next bar make it spit two
short notes just behind the foot. Trim the guitar and bass
tails before the stamp. Pull the kick and its falling sine
back together on the pickup, then bring the bass in late.
The low note fills the gaps at the cost of less contrast
on the way into the kick.

## 02 · Dead Man's Switch · v17

Two low cabs and a sync saw catch the back of the pick.
Open the fifth on the repeat. Pull the old band down after
the amps, not by moving the attacks. A winding sound one tick
behind the bass gives the turn a little wood. Let it ring alone.

## 03 · The Hounds Are In · v17

Close the hands over the E pickup. Let the kick through, then
reopen the chord as the low skin comes down. F♯ lands 33 ms
behind the kick, B 27 ms. The low layer falls an octave instead
of nearly two. Let the first F♯ swell under the long rip.
Hold the F♯ longer than the B. Pull the scratch and cymbals back
under the beater; let them through again over the low note.
On small, the first 23 ms now gains level with the kick in on
both seeds. The first step has less low contrast. Measured.

## 04 · The Bell Foundry · v17

Open the sync saw over the low sine in stages, then let
the cabs take the front. E rings in one cab with an
inharmonic octave below it across the room. Shut the
returns before the bell, leave the long gap alone.

## 05 · Gravity Knife · v17

On the return, hook F1 under the second pick. Let the upper
partials close down as the note hangs over the backbeat.
Duck the coil by 8 dB just before the stick, then open it
again on the tail. The two short low answers run B to B flat,
G to B, then A to B flat after the gap. Each time the low
synth follows the foot by about 12 ms. Leave the right hand
out of the fast strokes on the first and fourth passes, and
the left hand out on the second.

## 06 · Minefield Disco · v17

Choke the scratch after the cab. The saw leans into the low
strings two ticks late; pull it back on the one long slide.
Double the move an octave up, then let a treble string bend
three frets and give the note back before the next pick.

## 07 · Black Mass Transit · v17

An octave catch and a two-speed bend. At 2:28.33, dip the whistle
before both hands hit G. Bring it up with the strings, not after.
Under the three later bends, track the right guitar with the sine
motor a little late. Open the pulse as the guitar leaves the fret,
close it around the backbeat, then brake both voices before the low
pick. The second bend turns up as the whistle comes through. Keep
the whole rise on the master for comparison: a solo misses the duck
from the kick and the short gap before the next downstroke.

## 08 · Nothing Turns · v17

Hard pick and a sync pulse from opposite walls. Answer
with an inharmonic key over a shorter string. Leave a
hollow knock underneath. Bring up the foot on two and four,
with a rim a tick late to mark the other side of the beat.

## 01 · Kill the Flywheel · v18

Chop the folded F before the backbeat. Open the folder on C4
just behind the snare, then close it down an octave and a fifth
on F2. Two longer bass Cs keep the bottom turning between hits.
Clear the alarm for the low B chord, not the whole measure.
Make the last two low Fs bookend the high C. Give the left
pick its own space before the snare and again with the kick.
Check the hand as well as the beat: they are not simultaneous.

## 02 · Dead Man's Switch · v18

The low steps are octave on the left and fifth on the right,
with a short sync buzz and a round sine underneath.
Bend two detuned saws down through a low brass filter.
Mute the very end of the tail before C. Leave the pitch fall.

## 03 · The Hounds Are In · v18

**One boot, two arrivals.** Cut the pick scrape and low saw
for the beater, then lean on the pitched skin as the cut opens.
The fourth skin comes 30 ms behind the heel, not 26⅔. Leave
the little rasp under the high fifth but lose the scrape under
the last B. Let the two FM replies fall at different speeds.

Measured, not heard. Against the heel mute on small, the third
and fourth hits add 7.12 and 7.90 dB over 23 ms on seed 11,
8.19 and 7.73 on 0. The low band gives up level in those first
23 ms but gains across 82, 125 and 166 ms on both hits.

## 04 · The Bell Foundry · v18

Choke the splash over the low doubles. Pick the first
note close to the bridge, open the octave on the second.
Give the top string a short metal echo on the opposite side.
Put the kick on the shell, two ticks behind the grid.

## 05 · Gravity Knife · v18

**A dry tooth on the coil.** Bring back the two thin picks
from the ratchet. Pull the string down a fret and clamp it
before the low hands agree on B. Take the air out of the two
sustained high voices just ahead of the pick, then let them
ring across it. The coil keeps its low pitch. In the second
bar the right palm pushes the short upstroke forward and
chokes it before the next downstroke.

## 06 · Minefield Disco · v18

Close the cabs after the pedals for the dry bass pickup.
Double the bright guitar with a pulse and a chipped sine.
Leave the crash wide on the return. Dip the two low amps
and the bass just over the foot, not the whole chord.

## 07 · Black Mass Transit · v18

A dry skin over a wet kit. Take the pitched drum out of the room
for three notes on a separate strip. Start just behind the first
tom, cross to just ahead of the second and put the floor head
in front of the wires. Pitch each one down hard at the start.
Pull the first tail down before striking A. Give the choked low
guitar a little more body after its pick, then get out of the way
of the low G. Leave the room mics and the original roll alone.

## 08 · Nothing Turns · v18

Bring the amps down low in short bites, not a wall of scrape.
Let the original cabs growl over the first hit. Ease the first
two clean octaves in with the volume pedal. Ring a detuned
sine across the room and open the metal edge on the reply.

## 01 · Kill the Flywheel · v19

Let the high guitar keep playing behind a fast cut in level.
Give its reply to a dry copy of the folded motor. The three
short notes open the filter just ahead of the pick; on the
long C sharp, turn it up halfway through the downward bend.
Close the new strip twice at rest. One cut left two samples
of the power-up tick on the right. No send to the snare room.
Shorten the right chord and use the space for three low singles.
Keep the kick under F clear of the end of C, then let go of F
early enough to leave the low bend a clean start. Dip the mix
just before the two left picks. Lift the left amp through them.
Cut the motor back for the snare. Let the high C pickups speak,
then shut the second down hard before both wrists hit G sharp.

## 02 · Dead Man's Switch · v19

Tune a short sine drop under the drum heads and put the
two on opposite sides. Choke the room along with the bass.
Keep the bright saw on the high picks, punch the floor
back in with a round bass and leave the dry stop alone.

## 03 · The Hounds Are In · v19

**Give the answer its own mouth.** Take the throat’s FM patch
through a separate dry talkbox. Run its jaw ahead of the fall
and cut through the held vowel for the kick. Cut the two amps
the same way on the answer. The skins land on low F♯, 30 and
47½ ms behind the beaters. The second gets the harder stroke.

Measured, not heard. On small speakers the first 23 ms gain
4.09 and 3.73 dB against the kick mute on seed 11, 4.93 and
2.61 on seed 0. Against v18 the low band loses the front of
both kicks but gains across 82, 125 and 166 ms on both seeds.

## 04 · The Bell Foundry · v19

Double the picked bass with a bent sine and a short
scratch from the bridge. On the rim let the cymbal rasp
above the nail and take out the pulse. End the swell
early enough for the old wash to come through.

## 05 · Gravity Knife · v19

**Three fingers on the skin.** Keep the kit in the room.
Double the two rack toms and the floor tom with close dry
hits about four milliseconds late. Let the first head bite
hardest, then catch the decay of each with a finger. Lift
both high parts off the strings before the fill. The coil
keeps moving under the toms while the bow drops an octave.

## 06 · Minefield Disco · v19

Scratch a synced pulse along the C and delay the sub
two ticks. Punch a hole in both sides of the riff under
the high G. Put the metal snare on the clap, not on
the front of the beat.

## 07 · Black Mass Transit · v19

Keep the slow whistle in the room. Give its short brass cousin
a close mic of its own: high-pass at 155, push 870, roll off at
4960 Hz, pan a little left and leave the station send out. Four
notes. The same reed talks over the change of gear and answers
the bass at the end of the break.

Pull the dry train noise, kick and hats down for the fourth bar
of the tunnel. Keep the wet snare and the three heads coming off
it. Short gain cuts shape the two amps and bass round the exposed
plucks. The held fifth or octave against a moving wrist is part
of the sound: cutting both wrists short took the rasp out from
under the whistle.

## 08 · Nothing Turns · v19

Cut the scrape behind a short sub and its octave.
Put the first pick out wide, open the fifth on the next.
Let the metal shiver come back under the snare.
Shorten the last bass pulse before the three taps,
then open the low amps just before the growl returns.

## 01 · Kill the Flywheel · v20

Take the shaft from the alarm, bring the synced saw closer
to it and run a second saw a little fast. Back the resonance
off. Fold the pair, shave the bottom at 125 Hz and the top
at 4250. Give this motor ten short pulls on its own dry strip,
a little left of centre. The F on the right answers each C.

Close the gate on the short end of the stutter, not on the
held bass. Cut the motor, right wrist, inverter and clutch
together. The fold leaves a tiny start transient even with
the gate closed. A second mute opens a tick early and shuts
after the last cut. Check the first samples on both seeds.

## 02 · Dead Man's Switch · v20

Set a short pulse against the octave. Cut the old amps
behind it but leave a thin rising strand of feedback
across the first three picks. Open the saw on the bright
stab, then take it down for the brassy dip.

## 03 · The Hounds Are In · v20

**Make the wheel bark.** Drive the synced saw from the winch
and push the sine up to a sharp third harmonic. Open the filter
twice in each short stroke. The pitches climb but the last note
bends down nine semitones. Keep that voice dry. On the second
and fourth turns, lift the right amp 7 dB for the pinch. Cut
the chord and the wheel together ahead of the ghost snare.

Measured in the mix on seed 0: the earlier cutoff brings back
the rise into the ghost at 1:11.51. At 65 ms the mid goes from
−0.13 dB on the longer take to +2.12. The hat just ahead of
it goes from −0.71 to +1.44 in the high band. Both are still
a little lower in level after the hit than on v19.

## 04 · The Bell Foundry · v20

Double a muted guitar with a narrow sync pulse
for the climb. Ease the horn onto E from just
below it. Cut the cabs and let the high pluck
answer as the horn dies away.

## 05 · Gravity Knife · v20

**Ratchet.** Start with the spring patch but move the modulated
sine up to 4.009 times the root. Drive the phase harder as the
filter opens. Leave a pulse just above the octave. A 2 ms attack
and 9 ms release let the coil speak twice before the snare.

The F drops fourteen semitones and a little farther. The short E
drops an octave. Cut below 62 Hz before tape and push 1140 Hz.
Keep this return dry. On the guitars, pull the cabinets down
between the bend and the snap. Step out of the low part too:
the kick has to keep the count through the holes.

## 06 · Minefield Disco · v20

Take the amp out after the first two picks.
Repeat the pattern low on the sub with the
filter barely open and let the glass catch
only the higher note. Keep the rim ticking.

## 07 · Black Mass Transit · v20

One dry bellows under the room mics. A sine gives the note
its weight and pushes a high partial in and out of tune. Two
saws a fifth and an octave plus a fifth above the root give
the short strokes some teeth. Open the pulse and the low-pass
together under the first G. Hit the last valve wide open.

Cut below 48 Hz before tape, mix in a third of the crushed
signal, push 816 Hz and close the top at 3830. Keep it out
of the station send. The long growl filled the whistle rests.
The short version leaves the return of the amps to the amps.

## 08 · Nothing Turns · v20

Open a hole after the cabs. Give the first
pair a low fifth. Let a clean pick and a
synced ramp lead together, then bring the
low end back before the scrape.

## 01 · Kill the Flywheel · v21

Two dry eight-strings with different pick and pickup positions.
Keyway plays a fifth and an octave on the right. Spanner bends a
single high F sharp down a semitone on the left. Close both cabs
between replies, but let the left note come back through the
middle of the second one. For the gap before each stroke take
21 dB off the right rhythm guitar, inverter, drive, ram and
clutch. Keep the left pick feeding the bearing. Leave the
original alarm, cabinet returns and master rides alone.

Measured, seeds 11 / 0: all four replies rise in mono at
35, 55 and 85 ms (minimum +1.67 / +1.76 dB). The filtered
small-speaker check still loses some bar starts, as in v20.
The snare still rises, but with less room: its minimum filtered
rise across the nine backbeats falls to +1.66 / +1.70 dB.
At ignition the guitar group moves from −11.4 to −10.7 dB
against the whole mix on 11. No new song material in 02 or 08.

## 01 · Kill the Flywheel · v22

Drift and punch use the two axle pickups and cabinets, out at
80% left and right. Shut each cabinet after the pick. For the
low downstroke, close it while the note is still fretted.

At piston bar five, pull steel down 96 dB after the glue. Drop
hook, spring and clutch with it. Leave the bearing send alone.
Ratchet takes the alarm oscillator down into the space between
the bass and the snare. Open the sync sweep on each stroke,
double three of them in octaves and cut the tails after tape.
Push 1.48 kHz by 4 dB and roll off above 4.85 kHz. Back the
low parts away from three upbeats, not the whole bar.

Measured on seeds 11 and 0: the bar drops 1.54 and 1.60 dB RMS.
Around 0:20.17 the low hold drops nearly 9 dB for 51 ms. The
new picks and synth give 72/72 positive rises on the small
speaker model, 64/72 in mono. Check the quieter second pair
against the kick. Over the full piston section, seed 11 synth
moves from −11.1 to −9.7 dB relative to the mix, guitars from
−10.3 to −10.4 dB. Putting clutch back restores the low hold
to within 1 dB but takes away the dip into the bar. Median
mono rise at the sync notes falls from 7.60 to 4.34 dB with
clutch back in. No listening verdict.

## 01 · Kill the Flywheel · v23

Chuck is a single low string through the right axle rig,
just left of centre. Clamp it after the cabinet. Hold the
bend for just under three sixteenths. The short B on the
hat stops before the C on the foot.

Whistle is a narrow pulse against a sine a shade above
the octave. Open the width and filter together. Run it
through tape and stop it before the downstroke. The last
B starts about 163 ms after the kick.

Take the high lead out of the answer. Twice, close the
guitar bus and lift bass, ram and kick out for a beat.
Leave the snare, iron, plate and room returns in place.
The last time, keep the bus shut until sky.

## 01 · Kill the Flywheel · v24

Anvil is a low string through the left cab with the top rolled off at
640 Hz. It dips twice inside the beat so the pick can get through.
The early full-band take turned four strokes into one long buzz.

Shuttle on the right has the tighter mute. The left answer, Counter,
drops an octave and eases the palm off. Both turn down between notes
after the cab. Pawl, Drive, Ram and Inverter duck in two short windows
per bar. Sparkplug is one pulse with moving width. It takes the last
two strokes from the scrape and falls across the last tom.

## 01 · Kill the Flywheel · v25

**Reed** is a single pulse through tape, left of the strings. Let finger pressure
add up to 12 points to a 5½ percent width. Pull the attack sharp, release into pitch
and cut the first note short enough to make the second sound like an answer.

**Lug** takes the right cabinet up from the low F. The first high B is almost two
sixteenths long. When it comes back an octave down before the snare, cut it to
less than one. That leaves the snare alone without turning it up. For the last
C B, switch to the upper register and ease off the palm on B. No send on either.

## 01 · Kill the Flywheel · v26

Brush uses the left cabinet with the top of the chord stripped away.
Cut the first B short. Ease off the next C after the cabinet rather
than pulling the whole figure down. On the other side Tow bends across
a fixed B, overshoots it a little and sags back. Keep the cut after
the amp so the low F can stop before the toms.

Beacon is the stationary pitch between them. Change the pulse width
under the pick, with a quieter sine just under four times the frequency.
Let the pulse lead the bend by 200 ms. Hold it for half a second,
then cut both off together before the short high picks.

## 01 · Kill the Flywheel · v27

Yoke and Fork use the two rhythm cabinets. Pick a little sharp on
the left and scoop up to the note on the right. Ease back on the
first two F strikes after the cabinets. Open up for the clash, then
cut both channels after the gates. Keep the last low F straight on
the left while the right snaps up a major seventh.

Solenoid drives a sine with a triangle just above twice its frequency.
Let the pulse near the fourth harmonic narrow as the metal lets go.
Start the first F3 a fifth high and drop onto it. On G♭3 pull up to B
and spring back before the fourth stamp. No delay return to fill it in.

## 01 · Kill the Flywheel · v28

Relief. A pressure whistle, not a loop. Bend a sine by a fret as
a second sine just under its third harmonic roughens the attack.
A triangle just above twice the pitch and a narrowing pulse give it
an edge. Ease off the phase modulation before closing the valve.
Cut after the tape so the next hat can strike on its own.

Swage and Mandrel. Two different pick points, pickups and cabinets.
Hold the first G♭2 on the left. Catch it with a muted upstroke on
the right. Switch hands when the note falls. Pull some 396 Hz out
after the cabinets. Clamp the tails independently so the scrape
and the final short B1 have separate attacks.

## 02 · Dead Man's Switch · v21

Let the grinding chord ring behind the first
double, then close both cabs. Keep the clock
ticking through the gaps. On the lower reply
let a clean pick catch every step of the saw.

## 03 · The Hounds Are In · v21

**From breath to pick.** Set a three-voice saw just above the
written note. Run a sine an octave below it, phase-modulated
at 5.051 times the written frequency. Push pink noise into the moving low-pass
and let the filter open twice inside each note. Take 31 ms to
speak. Keep that voice out of the room returns.

When the guitars answer, choke the old chord three times.
Duck both rhythm guitars, collar, plate and winch by 17 dB
just before each stroke. Bring them back with the pick, not
after it. Low-pass the two new cabs at 2.78 kHz and give some
body back around 480 Hz. Close both before the open hat.

Measured on seeds 11 / 0: the first 170 ms of the return are
unchanged, but its first second loses 0.67 / 0.46 dB RMS.
The four hand onsets across three strokes rise on both seeds
at 35, 55 and 85 ms in stereo, mono, small and 35–155 Hz views.

## 03 · The Hounds Are In · v22

Keep the original mouth and all the room sends. Scruff
and leash use the two pickups and their own cabinets at
82% left and right. On the second slide back the right
cabinet off 5.88 dB, then reopen it with the hat. A deeper
cut there lost the mono rise on the low note before it.

Snarl uses the throat oscillator dry. Snap the modulation
up and back, drive tape and bring out 1.98 kHz before the
low pass. Open holes in fence, wire and rasp after processing.
Pull collar and plate back just before the short E and
the second A. Let the old howl through the last F sharp.

Measured: across both seeds, new guitar attacks rise in
96/96 checks. Snarl rises in 92/96. Its last note changes
the mono mix much less than its first E. No listening verdict.

## 03 · The Hounds Are In · v23

Hound and wolf use separate pickups and cabinets, 91% out
to either side. Mute the other picks for the exchange. Back
off the low drone before each attack. Snap the cabinet shut
after the pick, not the string before the amp.

Howl drives a sine with another at just under twice the rate.
Mix in a pulse that narrows as the modulation rises. Pull the
tape return down in the middle of the bend. Bring it back up
with the ride. Clear the old chord out of its way, then punch
the first downstroke after the fall.

## 03 · The Hounds Are In · v24

Runner and Chaser: the same two cabinets, now trading a low A across
the room. Bolt shuts after the cabinet, later on the first pick than on
the two palm strokes. Hare and Fox: a single pulse with a narrow moving
width, a small pitch scoop and a 12 ms release. Put each across from
the pick. Ground: a falling sine pair close to the octave, caught at
640 Hz. Leave its second note short enough to clear the next heel.

Seven dry rides make room in fang. Keep the wall returns and the throat.
Dip after the third heel, then open before the grace note at 58.14.
The last rim and its roll go through without that gain cut.

## 03 · The Hounds Are In · v25

Spur is the right pick, high-passed at 175 Hz. Brake is the left chug,
low-passed at 1280 Hz. Close each guitar after its cabinet in the last
9.6 ms of the cut so the ring doesn’t fill the space before the rim.
Quarry on the left is a narrow pulse through tape, not another string.
Its width closes with the grit as the pitch falls through the note.
No sends on the three new parts.

The pulse leads the guitar by 12.5 ms on E, trails by 10.6 and 24.2 ms
on the next two picks and meets the pinched G sharp on the nose. The
third bar splits the A across octaves before the two hands close up.

## 03 · The Hounds Are In · v26

Spoor picks twelve short notes on the right. Scent starts just ahead
of the last E and holds F♯3. A sine near twice the carrier frequency
modulates its phase. Move the depth and the filter together, not the pitch.
Tendon on the left is a single pick through a cabinet. Unwind it in
steps, dip past the root by thirteen cents and let it spring back.

Pull both long parts down 32 dB three times after the effects. The
second cut holds until the voice reaches G♯. The third opens for
a fraction of a beat before both parts shut off 100 ms ahead of the
rim. All three tracks are dry at the sends.

## 03 · The Hounds Are In · v27

Fence and Wire keep their amps running. Ride each down 96 dB after the
cabinet while the other hand plays. Burr is a dry synth a little right
of centre: triangle against a saw just shy of the octave, pink grit,
tape and a 1640 Hz bite. Slide the oscillators together. Start it under
the pick, open it across the hat, then cut into the release. Gates in
sixteenths: 2.42, 1.39, 2.42. The short stroke gives the stick at
10.14 its own space. No change to the kit, bass or room returns.

## 04 · The Bell Foundry · v21

Catch the wash behind the bell. Choke the
strings first and then the bass. Keep the
first high pair wired to the low double;
let the bass bend under the second pair.

## 05 · Gravity Knife · v21

**Close the cab with the hand.** Put two new eight-strings
outside the centre. Play the fifth below the pinch with a
softer opening pick. Send the high string from a little flat
to a semitone sharp. No new room sends. Close both cabs by
45 dB between strokes, after distortion, so the fret noise
does not bridge the stops. Shut them down after the high D.

Drop the runner, not the whole bottom. Pull edge, tang and
ballast down 96 dB over the kick at the bar line. Let the
old rhythm pair answer at step 26 with a little extra drive.
Measured on seeds 11 / 0: the two-step gap loses 1.99 / 1.33 dB
RMS. In the first 55 ms of that kick, 40–140 Hz mono level
goes up 0.26 / 0.36 dB. Both new hands rise at all 66 mono
checks. The bright line has less weight than the low hand.

## 05 · Gravity Knife · v22

Hilt and notch use separate pickups and cabinets, 76% left
and right. Shut each cabinet behind the note. Catch the
second bar with tang closed, then tuck both old guitars
under the start of the returning synth. Back off ballast,
runner and piston before the first F, B and synth entry.
Give the ride 3.6 dB on that F.

Tooth bends a triangle against a sine just above twice its
frequency. Feed in a saw an octave down. Roll off below
212 Hz before the tape, push 1.63 kHz and cut the top at
5.05 kHz. Chop the tone twice against each set of stabs.
All three new players are dry.

Measured: across two seeds, rises at the new synth entries
go from 8 to 47 of 48 checks. The ride after the first
answer gives up contrast in the top band. No listening verdict.

## 05 · Gravity Knife · v23

Filing: modulate a sine with another at 3.003 times the
frequency. As the modulation deepens, narrow a pulse one
octave down. Push both through tape between a 118 Hz high
pass and a 4.2 kHz low pass. Start 28% right.

Wrist: take the left pickup, palm the singles and release
the fifths. Keep it 46% left. Close the cabinet after the
note. Neither part sends to the room. Leave the bow and its
returns alone. Try the last B early if it masks the ride.

## 05 · Gravity Knife · v24

Pommel is a plucked bass through tape. Roll it off at 920 Hz and
take the second E off the string before the next kick, following
One's trick with Rotor. Skid is the far pickup sliding in on the
right. Take 5 dB out at 1320 Hz so its short bends don't honk.

Southpaw on the left plays all four answering octaves. Darken that
cabinet too and shut it after the pick, fastest on the B flat.
Keep the wall sends, the moving bow and the tom fill. Seven dry
gain rides, after the old chains, make room in the second pass.

## 05 · Gravity Knife · v25

Hook on the right is the far pickup with the palm barely touching
the string. Bend a hair past the stop and settle back. Cut below
170 Hz after the cabinet. Anvil on the left uses the other pickup,
thumb hard down, rolled off above 1640 Hz. Close each cabinet
separately so the pick can stop dead without cutting the kit.

Needle is a thin pulse on the left. Bring the pitch down just under
half a semitone as the pulse narrows. Put tape between the filters
at 410 and 4790 Hz. Keep the three new parts out of the wall sends.

## 05 · Gravity Knife · v26

Plummet gives Wire’s pulse a second job. Bend it down nineteen
semitones from D5 in four slides, each with a flat ledge. Gate it
after tape. Let the pitch keep moving when the level drops.

Barb takes the right cabinet and picks each ledge 95.77 ms after
the ride. Open the pulse with it. Counterweight takes the left
cabinet for one low B with F♯ and stops before the snare. Both
pick gates follow the cabinet and filter. Three new dry parts,
no changes to the sends or the master.

## 05 · Gravity Knife · v27

Detent puts the spring in the bass. Drive a triangle at twice
the speed of a low sine with that same sine. Let the saw come
up as the filter opens. Shorten the fourth stroke the first
time and let Spring ring through the ghost. On the return
make the new bass hold that stroke by itself under the bow.

Splinter takes the left cabinet. First two upstrokes bend
up, next three bend down. Cut after the filters. Both new parts
are dry. Holster pulls Edge, Tang, Ballast, Spring and Runner
back without changing their notes. Leave Ballast down 3.456 dB
when the cabinets come back on B. No changes to sends or master.

## 06 · Minefield Disco · v21

Choke the high chirps after the cabs.
Double the bent pick with a sync pulse,
but keep the low hit in the middle.
Clear both sides for the last snare.

## 07 · Black Mass Transit · v21

**Hold a chord through a closed cab.** Put two dry eight-strings
out wide. Close the cabinets by 26 dB between the short upper
picks. Keep fretting the low D and A across the bar so the chord
can come back on the downbeat without a second attack. Leave
more of the old D under the second exchange than the first.
Measured against the mix, guitars gain 4.4 dB across ignition
and 8.2 dB in the 4–8 kHz band. Mix attacks at the closed hats
gain contrast there, but the ride bell loses some at 85 ms.

Use a close bombarde over a lower bourdon for the last five.
Cut below 132 Hz and above 3820 Hz, push the tape, then open
the gain on the doubled A. Keep this pipe out of the room.
The final D has more mono weight than the two Gs in the
55 ms removal checks. Both Gs are light against the band.

## 07 · Black Mass Transit · v22

Cable is a third pick just left of centre with the bridge
pickup and cabinet of the right hand. Stop it after the
cabinet. The first note falls from 2.7 semitones sharp;
the last bends down two. Steam is a close calliope backed
by saw and sine. Take out the bottom below 240 Hz before
the tape and roll off above 5.4 kHz. Both players are dry.

Close the old hands between strokes, shorten the hat before
the two answers and tuck the bass under the first B♭. Keep
the room and the distant pipe intact. Measured, not heard:
the extra D and C♯ fill part of the run-up to the kick.
At the fourth bar that costs 6.93 dB of kick contrast in
one band-limited mono check.

## 07 · Black Mass Transit · v23

Two pickups, two cabinets, no room sends. The late fifths
start sharp and slide down into the fret. On the lock both
hands pick down. The stops come after the cabinets so the
stack cuts off with the strings. The foot and its shadow
keep the attack and give up tail to the late hand.

A low bombarde takes over with a quiet bourdon underneath.
Shorten the two Gs ahead of the piston and pull the guitars
out from under the rim. Keep the old organ and snare sends.

## 07 · Black Mass Transit · v24

Pawl plays short octaves through the left cabinet. Save the open
fifth and octave together for the late A. Ratline on the right
ducks out in the middle of the bend and climbs back in after the
foot, taking the cut from One’s Rotor. Roll the two cabinets off
at 3500 Hz and carve a little out at 1440 for the pipe.

Whistle answers on a short high organ through tape. It doubles
the low D at the return, then clears the toms. The bass stops
come after the existing chains on Traction and Flange. Leave
the room and the old pipe alone.

## 07 · Black Mass Transit · v25

Coupler hits G1 and G2 together through the right pickup and cabinet.
Leave the first stroke open and choke the next. Put a 2820 Hz low
pass and a gain shutter after the cabinet. Close it before the hand
moves. Keep the old valve and room running through the cuts.

Arc is a pair of sines. The one just sharp of the octave twists
the phase of the other. Back off the twist as the pitch scoops up.
Tape, then cut at 6120 Hz. Give the last note to Spark with a deeper
twist on the far right. No room on these three.

## 07 · Black Mass Transit · v26

**Stepper, Flyback and Relief.** Play a low string on the left and
its octave on the right, 160 samples late. Use the two cabinets from
Iron and Rust. Open the palms from .94 to .07 as the strokes close up.
Trim each cabinet after the low-pass. Give back nearly 4 dB on the
last G and D to make space for the pipe.

Relief puts the calliope close, without the station delay. Let the
wind drive the last D4 up to G4 against Flyback’s D3 down to G2.
Close the vent 114 ms before Air. No new room sends.

## 07 · Black Mass Transit · v27

**Collector.** A sine at the root drives a saw near the third harmonic.
Narrow the octave pulse as the saw bites. Let both settle on the note,
then close the gain after the tape. Make the first G short enough to
give the second kick and the hat back to Traction and Flange.

Drawbar takes the fifth on the left. Headstock takes the octave on the
right, 220 samples later. Run them through Iron and Rust’s cabinets.
Keep Dispatch dry and an octave below the opening call of Hymn. Roll
the pipe off at 1770 Hz. Close the four old parts together for the
exposed G3 and the first D, then let them take the second D.

## 08 · Nothing Turns · v21

Kick just the first of each pair. A sync
pulse dives an octave over that pick.
Leave the second to the strings and bass.
Both stop short of the snare.

## 02 · Dead Man's Switch · v22

Keep a short pick inside the open chord.
Sync a saw to a low triangle and close
the filter before the snare.
Give the falling reed a pulse an octave
under the brass. Let it drop another octave.

## 04 · The Bell Foundry · v22

Let the kick land just before the pick.
Sync a saw above the rasp of the first
chord. Put a round bend on the last stroke,
starting just behind the snare.

## 06 · Minefield Disco · v22

Get the spring under the first bend
from a low B that starts sharp. A saw
follows the pick up the neck. Take both
away when the wide guitars answer.

## 08 · Nothing Turns · v22

Set the clean pick between the wide
amps. Let the bass run under both hits.
Give the snare five more ticks. Cut the
sync sweep for two octave picks.

## 02 · Dead Man's Switch · v23

Let one guitar ring while a muted octave picks
twice inside the chord. Put the kick under both.
Leave four extra ticks before the sync horn takes
the falling line. Double it an octave below on
guitar. Punch B and F sharp with the low motor.

## 04 · The Bell Foundry · v23

The kick plays three where the strings rest.
Double the first snare with a high-passed
shell. Start the guitar bend 62 ms later.
Double the slide with a hard-sync vowel;
clip the other hand an octave up.
Let the room and the chord come back together.

## 06 · Minefield Disco · v23

Leave the flanged chord alone. Pull down
the low wall after the cabs. Let it back in
for a beat on F sharp. Open the high pick
where the low guitar would have struck.

## 08 · Nothing Turns · v23

Keep the first burst of the motor wide.
Duck the roar behind the picked octave
and open it back up on the snare.
A clean pick under the two cabs marks the turn.

## 02 · Dead Man's Switch · v24

Keep the wall for the first crash and a half bar
between the two flurries. During the dips let the
cabs ring quietly behind the low double. Yank the
synced saw up as the guitars bend down.

## 04 · The Bell Foundry · v24

Let the guitar sit out the sliding bass notes.
Give the descending fifth to the guitar and the
sync pulse together. Push the sweep up as they
bend down. Cut both before the high pluck.

## 06 · Minefield Disco · v24

Separate pick and scrape. Open a cabasa
three ticks behind the pick and rake the
sync pulse up the falling chord. Strike the
sub twice while the strings keep ringing.

## 08 · Nothing Turns · v24

The two cabs and the sync saw bend together.
A clean octave through the pedal catches the
turn. Keep the rattle on the long notes only.
Drop the saw for the last croak so the crash
gets the downbeat to itself.

## 02 · Dead Man's Switch · v25

The low slide and the saw an octave up bend
together. Lay the clean pick across the top.
Let the first wide chord through again before
the C, then clip the last two pairs for the foot.

## 04 · The Bell Foundry · v25

Drop the sweep under the snare on two.
Octave pick on the outside of the triplet,
bare bass and synced saw on the middle note.
On four duck the old chug after the cabinets.

## 06 · Minefield Disco · v25

Let the old rhythm amps grind through the first
backbeat. Pull them down after the cabinets.
Keep one bright pick between the low doubles.
The saw follows the bass, not the high bend.

## 08 · Nothing Turns · v25

Pull the siren down after the amp for one bar.
The octave pair spreads left and right. The
synced pulse follows the short bend. Stop the
clean pick before the snare so the shell rings.

## 02 · Dead Man's Switch · v26

Start the low synth seven ticks behind the iron.
One more tick for the dirty guitar, two for the
cleaner one. Pull the old saw back as they enter.
The synced pulse shuts down with the bend.

## 04 · The Bell Foundry · v26

Keep the old saw running under the break.
Pull the stack back and pass the pitch bend
from both amps to the synced pulse. Hit the
toms low under the pluck, not over its pick.

## 06 · Minefield Disco · v26

No extra double. Cut the A and its kick short
before the high pick. Choke the B and open
the C sharp to a fifth. Throw the filter down
eight semitones, then stop. Leave the last pick dry.

## 08 · Nothing Turns · v26

Close rust and oxide on the first two strokes.
Pull the wash out of both bars. Leave the piston
at the bottom of the double kick, then let the
short rotor catch the guitars on nine and thirteen.

## 02 · Dead Man's Switch · v27

Shorten the chord without moving the scrape.
Let the gated saw and both cabinets catch the
first low F sharp. Leave the next one to the
palms and the kick. Open both amps again on three.

## 04 · The Bell Foundry · v27

Let the pedal double the foot without the guitars.
The anvil takes G, the rasp takes A. Both catch
the C with the two cabs and let go before
the last call. No new ring over the gap.

## 06 · Minefield Disco · v27

The spring keeps the D and C sharp after
the guitars leave them. No extra bend. A fifth
opens over the bass on three, both hands
back to a single note just after four.

## 08 · Nothing Turns · v27

Pick the two low singles close to the bridge.
Put the right pick one tick behind the left.
Keep the synth bite but lose the long curl here.
Leave the foot on the quarter under the second pick.

## 02 · Dead Man's Switch · v28

Get the bent horn out of the way of the last low
knock. Pair the dry pick with an almost straight bass.
Shut the extra cabs together just before the fast kick.
Keep the little high chirp behind the guitar.

## 04 · The Bell Foundry · v28

Cut both heavy pairs and the running strings
for one low B. Stop the bass and saw together
before the bright pick. Let the heel and beater
carry the two strokes without adding another drum.

## 06 · Minefield Disco · v28

Keep the rotor under the jump. Take the long
fall out of the saw and push it up an octave.
Open the filter on the way up. Close it a
fraction after the spring, before the snare.

## 08 · Nothing Turns · v28

Let the reed and the pedal keep time.
The left palm takes the low F with the falling
synth, the right a tick behind it. Both hands
lift at the same point as before.

## 02 · Dead Man's Switch · v29

Keep the flanged D on beat three while the
cabinets move to the F sharp on four. Shifting
that pedal by one beat changed the sweep far
beyond the phrase, even at the same note length.

## 04 · The Bell Foundry · v29

Clear the long falling synth, low pedal and
doubled chugs on the B B E answer. Dry bass
and kick take over. Leave the high wire going
in threes against the straight cymbals.

## 06 · Minefield Disco · v29

Lock the sub to the C sharp guitar instead of letting it
spill over the B. Let the spring double the B and F sharp
one octave up. Shut both strings before the snare and
again before the low G. Leave the rotor gliding underneath.

## 08 · Nothing Turns · v29

Double the C at each end of the call in octaves. Let the
synth drop behind the twin guitars for four notes. Choke
the low F before the kick and let the G open. Keep the
held wire and all eight quarter gates on the plate.

## 02 · Dead Man's Switch · v30

Trade the bowed answer and low pedal for the pitched
fall. Close the C and B early, spread the B and G
of the siren in octaves. Keep the kick with the
bass when the two cabinets drop away.

## 04 · The Bell Foundry · v30

Scoop a hard-sync E above the tapping string.
Add the low octave on B, both amps on C. Cut
the synth short to leave the toms room. Keep the
string gates intact: changing only those three
lengths also changed the next passage on this rig.

## 06 · Minefield Disco · v30

Give the low bow a short acid attack. Let both
guitars bite just behind the foot on B, then chase
the whole phrase on the repeat. Pull the popped
bass back after G with the fader, not by cutting
notes: changing that part also changed its return.

## 08 · Nothing Turns · v30

Bring back the square wave from the first solo.
Make it answer the lead guitar two octaves down,
then trade places. Stop both amps just before the
pickups. Let only the motor follow the last three
notes under the lead.

## 02 · Dead Man's Switch · v31

Use the pair of dry amps from the climb. Double
them on a grinding octave for the first three
notes, then drop the synth to the unison on the
repeat. Leave the bent high C across the second
answer and the low cable clear for the winch.

## 04 · The Bell Foundry · v31

Take the hammer amps and the hard sync from
the last third. Give the opening answer its own
pair so the late strike stays put. Spread the
first A in an octave and a fifth. Drop the hard sync
an octave for the second B A, then let the
guitars and low synth take the slide.

## 06 · Minefield Disco · v31

Use the hard sync under the glass and cut the
third stab short so the spring can kick back.
Put the low stop on just the middle two guitar
notes over the floor toms. Let the last F sharp
bend down but get out before the clap.

## 08 · Nothing Turns · v31

Choke the wide chords ahead of each three-note
turn. Hold the motor a little longer in the
middle. Let the fuzz saw scoop in from a fourth
above, then open its filter as the pitch settles.

## 02 · Dead Man's Switch · v32

Keep the first high G just four ticks long.
Pick it dry. Pass the rising line to the sync
sweep. Give the falling chord a separate pair
of guitar channels, so the pick after the anvil
starts fresh. No new drums.

## 04 · The Bell Foundry · v32

Let the two anthem chords speak, then close the amps
and leave a little bass under the short pair. Put the
second and sixth strikes with the snare, not ahead of it.
The saw plays alone on one B in each bar. Check the
low A on the return as well as the release into C.

## 06 · Minefield Disco · v32

Choke the long low B before the next kick.
Kick the filter up two octaves on D C sharp.
Give the guitars the second pair dry. Put the
hard sync back on four between the two low Bs
and again just after the pair of picks.

## 08 · Nothing Turns · v32

Use a clipped sync pulse with a pitched motor
underneath. Give the second catch to the left
guitar, then bring both palms in together.
Shorten the bass under the two middle chords.
Leave the high line and the ending alone.

## 02 · Dead Man's Switch · v33

Start on the sync pulse with a lower growl.
Let the left pick bite through the third note.
On the repeat add the right hand an octave up.
Stop the third bar’s low F sharp short before
beat two, but let the foot land as before.

## 04 · The Bell Foundry · v33

The spring under the high C lasts seven ticks.
The left pick gets G to itself. The right picks
the upper A alone before both hands come down.
The saw follows an octave up, bending into the long B.

## 06 · Minefield Disco · v33

Shorten the last high B with the saw’s C♯ at 57:132. Four ticks
on the left, three on the right. Use the open filter on rotary for
the high D and C♯ over piston. Give crusherL the low notes next
time and put crusherR up an octave. Keep the B landing down low.

## 08 · Nothing Turns · v33

Use the edge of sprag against the held glass, not a second pad.
Cut the low A♭ before the new E♭ and choke the G before four.
Drop both new voices out on the middle four. On the last C
let the saw bite through the octave picks for four ticks.

## 02 · Dead Man's Switch · v34

Choke the two guitars, bass and motor together after thirteen ticks.
The first answer is all synth, the second gets the left pick.
On the G use both hands an octave apart. Pull the right out
of the little F sharp and bring it back with the G.

## 04 · The Bell Foundry · v34

Bass and saw pick out C, the left amp takes E, both hands meet in octaves on G.
When the mill starts, put the bass a floor below the saw.
Delay the pick by two ticks on the left and three on the right,
then cut it with the synth so the next kick has room.

## 06 · Minefield Disco · v34

The long B is quiet under two short ones. Shut piston and rotary after four
and three ticks on the first flick; leave the octave up high for the saw.
Hard left takes D C♯, hard right catches B, then the octave pair plays all three.
Keep the bass straight while the pulse tears upward against the saw.

## 08 · Nothing Turns · v34

Give the last high C to the saw one tick after the low string.
Use the same motor and cabinets for two clipped low pairs under the glass.
Left and keys hit all four; right takes only B♭ and G, one tick late
and an octave higher. The last two hits come from the kit.

## 02 · Dead Man's Switch · v35

The lead plays through both stops. Split its low answer between the two
amps and a narrow saw, with the short bass pulse playing every note.
Let both hands meet the saw on G. Right arrives a tick late and takes
the octave on the second F♯.

## 04 · The Bell Foundry · v35

Darken the two amps over the horn. Lean the left and right picks into
a low moving sync pulse instead of doubling the full chord. Pull the
top back to let the short horn bend show before the snare; on the
second pass a low B pushes into the C octave.

## 06 · Minefield Disco · v35

For the low C A B, double the fifth only on the long grips on the
right. Put a changing sync pulse and a low saw through the same
distortion, lifting just the A and C an octave. Darken the two amps,
then let the treble come back on the final four descending notes.

## 08 · Nothing Turns · v35

Put a low sine, triangle and saw under the bend. Bring the
amps in on the pickup, right hand a tick late. Put the right octave
on the first jab and let the pulse synth take the high second one.
Drop both amps again for the next clean chord.

## 02 · Dead Man's Switch · v36

Slide the low string and the fifth together on one. On three
drop the right amp and bend the low sine and triangle with the
left hand. Pick out the bottom of the slide on the keys just
before the snare.

## 04 · The Bell Foundry · v36

FlueL and flueR take the two bright hammer amps. Stagger them by
one tick. The quieter right vowel comes from canto, a hard-synced
pulse with a moving filter through the darker drive. Tundish keeps
the low centre. Duck the top line after its delay only while the
lower voice answers.

## 06 · Minefield Disco · v36

Run the wah through a dark drive mixed under the pick. When the
high replies come, cut both low amps out from underneath them.
Give A and E to the sub and sync voice together. C gets just the
sub, B the sync voice alone. Bring the right amp back on the fifth.

## 08 · Nothing Turns · v36

Hauler, the hard-synced pulse, follows the right guitar up a
short bend. Cut the strings, then kick the pulse up an octave
on the second pick. Flash the filter open and shut rather than
holding it through both notes. Keep the sub with the left hand.

## 02 · Dead Man's Switch · v37

Relay is a sine under a saw and a pulse synced to the saw. Sweep the
pulse high over the long notes while the low pitch bends the other way
on A. Turn the low stack down after the effects, so the amp clocks keep
running. Trim the high E by gain rather than moving the next pick.

## 04 · The Bell Foundry · v37

Use one nearly centred amp for the fall. On the return, put a fifth
in the left hand and an octave in the right. Two short high answers
come from the sync pulse rather than another pick. The second bell
starts on C, completing A C B E with the old bronze. Stop it early
on B so it doesn't fill the next stroke.

## 06 · Minefield Disco · v37

Pull the sync saw down through the drive. Send the filter up
as the pitch drops, then close it just before the two amps
hit. On the middle calls start the string a fret flat, pull
it into tune with the saw and ride them both down. Put the
second pick a tick behind the first. Kill the old low amps
after the cabinets for those four calls, not the whole solo.

## 08 · Nothing Turns · v37

Broach takes the saw and hard-synced pulse from Sprag. Close
the filter as the first bend rises. Overdrive it, cut 3.8 dB
at 765 Hz and leave the centre to Ratline’s sine and triangle.
On the octave fall, start the oscillator twelve semitones high
and pull it down. Cut the low chord short so the slide starts
in the gap. Bring the second guitar in on B♭ and G.

## 02 · Dead Man's Switch · v38

Bring back the two Drop cabinets with separate clocks. Put
Windlass on the left with the bending Sump bass underneath.
Freight picks a tick late on the right. Run Thresher’s hard
sync through its overdrive as Swarf. It lands just ahead of
the pick on both doubled Cs and slides down a fourth into
the final F♯. Back off the high guitar and alarm 4 dB after
the effects, then restore them for the next downbeat.

## 04 · The Bell Foundry · v38

Give the Tines the whole first anthem’s middle eight seconds.
The right pick comes a tick late with the fifth. Let it take
the short repeat alone. Cut Ballast before the backbeat and
punch G or E underneath the long guitar. Run Skimmer’s hard
sync through the Guvnor, notch 514 Hz and close at 4.93 kHz.
Duck the old stacks after the cabinets. Leave the clocks
running so the return comes back in phase.

## 06 · Minefield Disco · v38

Try a second drive after the guitar cabinet, only 36% wet.
Push 260 Hz there rather than doubling the bass. Let the
right hand carry the fifth on the long stops and play a tick
late. On the saw, open the filter as the pitch climbs. Pick
the second low F♯ again instead of gliding across the kick.
Pull down the old doubles after the effects so the earlier
and later phrases keep their timing.

## 08 · Nothing Turns · v38

For the bent fifth use a second drive after the cabinet, 41% wet.
Cut 314 Hz and push 2.36 kHz there. Pan the short replies opposite.
On the first F let the kick in alone with the left attack. Right
amp a tick later, bass and saw one more tick behind it. Keep the
old low doubles through the attack, then pull them down after
their effects. At the last backbeat put the saw and second kick
a tick late with the snare instead of on top of the bass.

## 02 · Dead Man's Switch · v39

On the long strokes, fret a fifth on the left and release the right
string five ticks before the left hand stops. Run both cabinets through
a second drive at a third wet, then lift 1.89 kHz. The sync saw shares
the low register with the picks. Let the bass synth take the F♯ under
the last alarm by itself. Close the old stack after the effects and
bring it back in the gap before the pickup.

## 09 · A Thousand Teeth · v1

**Wrench.** Drive a sine at twice the pitch from a triangle.
Tie the depth, pulse width and filter to the same stroke.
As the pick comes off, pull all three back. Run it through
tape and take the bottom out at 101 Hz. At the handoff
strip the bass and guitars away from the E.

**Pin and motor.** The bright hit has two nearly coincident
sines and a detuned triangle at the octave. Strike the top B,
let the middle B tick and stop it early. The bottom B comes
from a different machine: sine under triangle and saw, with
a short pitch dive. Leave a gap in front of each note.

**Teeth.** Two eight-string picks, different pickup positions,
two amounts of amp gain and opposite blends of the same two
cabinets. The right trails by 3.4 ms. Short palm mutes give
the kick its space. In the fast middle passage use the iron
strike on the offbeats against four straight kicks.

**Glass.** The slow bow opens the filter as the pulse widens.
Take the low note out of the chord, then the middle. Turn the
room down under the falling octaves and release the trim in
the gap before the feet come back.

## 09 · A Thousand Teeth · v2

Pack uses two more m8 necks on the same mismatched cabinets as the first pair.
Fang sits left and plays the low root with its fifth. Tusk sits right and steals
the fifth, sometimes a fret flat. Use the short strokes for the argument. The long
left F at 1:00 is the answer, not another layer under the old lead.

Cut after the speaker. A short bite of bass stays on the snare before the kick
falls out. The saw starts each of four falls. Close it early, leave space, and pull
the right string down three, three, four, then nine semitones. The fifth fall belongs
to the saw again. Keep the long gap into press and the dry E at the end.

## 09 · A Thousand Teeth · v3

Anvil is a left m8 string through the low-pass at 2.75 kHz. Hold
the pitch steady against Wrench. Shut the cabinet after the stroke
so the next kick doesn't have to fight the release. Jack is the
other neck. Pull up from two frets under the note, relax through it
and pick the answer down the neck. Trade the two across the kit.

Splinter takes Pin's patch high through the tape. Throw the second
call up an octave. Keep it short enough for the hand on the right
to get a word in. On the way out pull the first two hands, the
choir and the high line down together for the three low picks.

## 09 · A Thousand Teeth · v4

Howl uses a sine a little above the octave to bend the phase of a
triangle. Open the pulse and low pass on the climb, close both on
the fall. Cut below 186 Hz and scoop 360 before the tape so Motor
can stay under it. The first and third vowels are short; give the
middle one a longer breath.

Barb on the right and Cleaver on the left use different pick and
pickup positions through the two cabinets. Take out the bottom
below 220 Hz, dip at 412 and close the top at 5.4 kHz. Stop the
speaker after each pick. No new room sends or master moves.

## 09 · A Thousand Teeth · v5

Bow draws a sine across a second sine just sharp of the twelfth.
As the stroke digs in, open the low pass and bend the phase harder.
Keep a thin triangle near the octave. Take 27 ms to get the bow up
to pressure, then cut the level after the tape.

Grip and Slip use opposite pick and pickup positions. Keep them
out of the room, filter below 150 Hz after the cabinets and scoop
435 Hz. Open the palm a little further with each stroke. Clamp
the first low F and G♭ of the fast turn before the pins land.

## 09 · A Thousand Teeth · v6

Punch and Die. Two dry eight-strings. Pluck close to the bridge
on the left and take the right hand nearly twice as far up the
string. Back off the palms on the way to B. Cut after the cabinets
and keep both old wrists moving underneath. Let the pedal through
all the way up the fourth.

Vent takes the air pushed out by the second drop. A sine just shy
of twice the root bends the triangle’s phase. Use the same pressure
to widen a thin pulse near the twelfth and open the filter. Drive
the tape after a 222 Hz high-pass. Let the high B slip up to C on
two strokes. Close the third before it slips.

## 10 · The Last Machine · v1

Two m8-gojira rigs, different pick and microphone positions. The right
hand is a tick late and shorter, sometimes playing a fifth the left
hand leaves out. Shut the mutes in nine milliseconds. Let the octave
of the thumb strike a clavinet tine, then take the divider after both.

Hard-sync a pulse to a saw. Pull the sync interval and the filter open
as the whole note dives. Answer it with a lower pair of saws and noise
through a Lockhart folder and a Guv’nor. Put the bend in the instrument,
not the folder. On the long stops let the guitar and the folder pull
opposite ways.

Follow the actual feet and backbeat, not a regular sidechain clock.
Get the strings, bass and saw out of the first 25 ms of the drum hit,
then bring them back by 58 ms. Give the snare two low membranes a little
out of tune with each other, and let a late handclap carry the room.

## 10 · The Last Machine · v2

For the rising motor, lock a second saw to the first, sweep it up
from a fifth and let a pulse at half speed shudder underneath. Run
the noise up with the sweep. Cut the boxy note at 388 Hz after drive.

Switch the thumb after the Mutron, not before it. A different series
of notes through the divider changed the last octave pop a minute
later. Keep the first instrument running under the switch and take
the new bends on a second pickup and divider. Give the clipped upper
answer a cabinet of its own so its room dies before the handoff.

## 10 · The Last Machine · v3

For the teeth, put two nearly unison tines over the tap. Let the
others ring at 2.72, 4.235 and 7.33 times the fundamental. Catch
the far wall after 27 ms. A tick late, so the wood gets there first.

Start the motor after the first clean F♯. Sweep a pulse locked to a
saw through 28 semitones, up through a moving low pass into the
drive box. Give each guitar its own cabinet in the gap. Pull all
three back with the foot and let them close together on the A.

## 10 · The Last Machine · v4

Let one metal strip keep the octave steady under the falling
pick. Strike it two ticks late. Give it a near-unison triangle,
a thin saw an octave up and a partial at 4.18 times the pitch.
Shorten the ring from 45 ticks to 36 to 30 as the replies double
in speed. Give the lower notes more of the strike, not more
distortion. Keep the three pitches on one strip so the last
octave rings through the space between the cabinets.

## 10 · The Last Machine · v5

Pair a triangle with a sine just below it. Heat the wire by
opening the low pass and raising a narrow pulse and saw an
octave and a twelfth up. Let a quiet partial at 4.74 times
the pitch sit above them. As it cools, keep the scrape short:
two milliseconds in, 31 out, 19 to the far wall.

Close the thumb’s output instead of taking the hand off the
strings. Let its octave box keep running under the break.

## 10 · The Last Machine · v6

Use a second pick for the fifth. Set it two ticks behind the
root, a little closer to the centre than the low strings. Keep
the short B C F on its own left cabinet.

Put a narrow pulse an octave under a triangle and a slightly
sharp saw. Raise the second harmonic as the filter opens.
Take the bottom off before the distortion so the falling
octave leaves room for the foot.

## 10 · The Last Machine · v7

Tune a skin below the pulse. Give it a seven-semitone fall on
the attack and let two quieter modes ring at 1.51 and 2.143
times the pitch. Put the stick a tick behind the skin.

Set a narrow pulse against a triangle and a slightly flat sine.
Open the low pass as the pulse comes up, then starve it again.
Leave the skin a little left of centre and the pulse to the
right so the same tune can move between them.

## 10 · The Last Machine · v8

Give the clean tap a small lift at 1650 Hz, keep it a little
right and two ticks late. Let the room ring after the last note.

Answer from just left of centre. Run a saw, a slightly flat pulse
and a triangle an octave down through a low pass. Lift a sine
near the second harmonic as the filter opens. After distortion
push 613 and 1280 Hz to give the bends a vowel. Duck the motor
with the foot and snare but leave the tap alone.

## 10 · The Last Machine · v9

Build the rising pedal around a sine and a triangle tuned just
above it. Use the bend to haul them up together. Bring a narrow
pulse in at the third harmonic while opening a low pass above
the saw. Pull a little out at 327 Hz after the drive.

Let the foot keep quarters even when the guitar goes into fives.
Duck the pulse and the guitar in the first few milliseconds of
the kick, but let the wire play through.

## 10 · The Last Machine · v10

Use the trick from The Hounds Are In. Instead of pulling the
tape down for the ride, pull the pedal down 17 dB for the
thumb and the foot. Start the dip just under a sixteenth early
and open it back up before the next slot.

Take the two guitar picks out of the way of the low B. Don’t
move the thumb or change the feed into its octave pedal. On
the next answer clip the low F♯ and strike it earlier.

## 10 · The Last Machine · v11

Give the fixed fifth a wobble of its own. Tune a pulse flat
and a saw sharp over a triangle at half speed. Six times per
note bring up the pulse and a thin second harmonic and let
the filter open with them.

Keep both cabinets for the low slides. Take one out for each
short reply. Keep the tap to the right of the trembling note.
The last one hands its bend to the motor just left of centre.

## 10 · The Last Machine · v12

Keep the octave pedal running on the original thumb part. Use
a separate pedal and pickup for the missing two strokes in each
bar. Set the second hand a little to the left and let it pop
the B above the first.

Move the first closed hat a quarter of a sixteenth late with
the saw. Shorten the last D on the motor so its release clears
the kick. Keep the tap clear of the ducking envelope.

## 10 · The Last Machine · v13

Give each cabinet a whole fifth. Let the right hand trail
by one tick even when they play together. Follow the two
picks with separate kicks, then one kick as they meet.

Carry the first upward bend from the saw to the bridge
pickup an octave up. On the way down, shut the mouth of
the motor as the low E settles. Let the two parts cross
above the six blows, then cut both for the octave pedal.

## 10 · The Last Machine · v14

Shorten the first low blow. Join the closed hat with a
second B in brass before the C. On the other side of the
phrase, take the tail off the third low blow and give
the clean tap a whole tone to climb.

Start the answering slides a fifth above the fret. Pull
them down in four steps. Let the last one die with the
octave dive. Keep the space before the shear.

## 10 · The Last Machine · v15

Zero’s wrench and kick separated the scoop at the front
of the note from the weight behind it. Split the two
low picks the same way. One dives with the motor; one
stays on the fret until just short of the second B.
Strike that B with the free hand and the brass together.

Cut each answering chord before the next quick stroke,
three sixteenths in. Give the brass the higher octave
and the pick the lower. Keep the last dive into shear.

## 10 · The Last Machine · v16

Rotor runs a triangle and a slightly sharp saw against a pulse whose
width follows the turn of the shaft. Keep E1 fixed. Roll the top off
at 640 Hz and dip twice a beat like the low string on 01.

Sprag catches on the third stroke and fires a second, higher pulse.
Cut both parts just ahead of the foot and rim. Ease off for the
returning slides too. Release the low E first and let the small
teeth run on alone before the stop.

## 10 · The Last Machine · v17

Carbon is the left string, picked close to the bridge. Leave its
first B open long enough to fall an octave, then clamp down on
the short strokes. Morse on the right syncs a moving pulse to a
triangle. A sine just below the octave runs underneath.

Change sides for the reply. When the six blows close up, put
Carbon on the three calls and Morse on the seven answers. Dip
the fourth and sixth answers an octave under the higher line.

## 10 · The Last Machine · v18

Brake on the right cuts the neck E short. Scrape up towards B♭
without quite reaching it. Catch the high B from below, then pull
it down further on each pass. The last one falls to E in ten ticks.
Keep the room short so it clears the next wire tap.

Coast finishes the first E and picks the figure back up an octave
down. A pulse narrows around a sine and two upper partials while
the low-pass closes. Let the bass pick up the slack in the
guitar’s short strokes, then leave the tops of the kicks alone.

## 10 · The Last Machine · v19

Reed is a pipe just left of centre. Put a sine an octave
under the triangle and a narrow pulse above it. Two thin
partials pull slightly apart. Open the filter wider on the
first five notes and close it as the pipe goes up.

Poacher is the spare neck on the right. A sharp pick and
a short palm stop give it room to move between the pipe
notes. Cut both hands short on the final F♯.

## 10 · The Last Machine · v20

Ratchetbar plays the low pair with a triangle, a moving pulse
and a fifth partial a little sharp. Pull the filter shut before
the next stroke. Crosscut picks the other pair an octave higher
on the right. Swap jobs on the next turn.

Give the high B♭ just five ticks behind the first tap of the
wire triplet. Shorten the falling D the next time round so
the snare has room. Leave the room sends alone.

## 10 · The Last Machine · v21

Spline takes Anvil’s side of the kit. Pick a fixed pitch to
the left of the sliding guitar.
Use a short palm stroke except at the end of the answer.
Detent plays the other side an octave higher. Pass the pulse
through a quick filter sweep with three high partials just
off the fourth, seventh and tenth.

Cut into both around 500 Hz and leave the old slides out of
their way. Pass the E down to the old pick only at the turn.

## 10 · The Last Machine · v22

Broach, high left, opens the pulse and the low-pass together.
Keep the half-speed triangle under it. On the long F♯ open
the filter three times as the pitch starts to fall. Make the
last opening the smallest.

Keyway, low right, is the second cutter. Let the first pick
of the figure through almost open. Stop the others hard at
the bridge and put the upstroke in the middle. Keep a little
of the second distortion in parallel. Cut near 400 Hz here
and 540 on the pulse.

## 10 · The Last Machine · v23

Escapement replaces the left guitar for a stroke at a time.
Mute the middle picks at the bridge. Use a short release,
leave the click in and cut a wide notch at 362 Hz. Let the
octave pedal keep the bottom of each stroke.

Vernier takes the other side two octaves higher. Thin pulse
over a triangle. Open it into the fourth and seventh partials
and let the ninth through only on the attack. On the way
back from the toms, trade the high strokes for low ones.

## 10 · The Last Machine · v24

Tappet is a dry Chapman tap opposite a pulse called Spool.
Dip the tap around 458 Hz, push the fret noise near 2 kHz
and put a little drive on it. Leave the first G short when
the next note belongs to the other hand.

An octave up, Spool opens a narrow pulse and two upper
partials over a steady third harmonic. Bend the last D
down as it closes. When the string takes a note from the
pulse it drops an octave. No shared delay across the gap.

## 10 · The Last Machine · v25

Mandrel is an eight-string picked near the bridge with
a close pickup. Choke the short replies, let the long
bends run and cut the cabinet body near 426 Hz.

Recoil is the spring on the other side. Sync a narrow
pulse to a triangle. Raise the pulse pitch as the spring
opens, then let it snap back twice. A sine below it holds
the pitch still and a fifth partial follows the spring.
Leave the distortion in parallel so the sub stays round.

## 10 · The Last Machine · v26

Quench is an eight-string on the left. Close the palm on the short
cuts. Let the scrape through at 2.13 kHz and scoop 404 Hz. On the
second pass the slide has only ten ticks to get down to B.

Press is a triangle driving a sync pulse on the right, with a sine
one octave below. The same hand opens the filter, widens the pulse
and slides its pitch against the triangle. Cut 310 Hz after the
distortion. In bar 24, duck the motor 11 dB just before Pawl’s C
and open it again two ticks into the pick. The motor moves on one
stroke where the fingers have to pick twice.

## 10 · The Last Machine · v27

Tine taps the clean neck on the left. Cut the body at 402 Hz
and bring out the pick at 2320. Blend a little pedal back in,
no room. Choke the release before the second three takes off,
then close each tap of the B B♭ F answer on its own.

Corona on the right plays a triangle against a narrow pulse.
Open the pulse and bring up two iron overtones together. Leave
the half-speed winding under the low G. Scrape off some 630 Hz
after the pedal, and let the tap and the pulse both give way to
the kick and snare. Keep the long answers on the older high voice.

## 10 · The Last Machine · v28

Winch takes five attacks from Coast. Start on a sine at E1. Lock
a saw to it and pull the saw nearly two octaves up while the
pulse narrows. Bite harder on the first E against the cabinet,
then back off when the drums drop out. On the longest pull, slip
the gain down before each of the two wood taps. Keep bending
through both cuts.

Brake’s E falls towards B, B scoops up and C tips back down a
fret. Stop Winch before the three quick taps so there’s room for
the downward slide. Leave the last B to the guitar alone.

## 10 · The Last Machine · v29

Pinion takes four strokes, never an extra one. Under the pulse
put a triangle and a sine an octave up. Open the pulse and the
filter together, bringing in the third, fifth and slightly flat
tenth partials. Cut a wide notch at 483 Hz after the drive.

Give the first B six ticks and the next C just five. Keep the
space after that C for the left cabinet. On E4 hold for 25 ticks
and fall towards B3. Let the brass catch it. The last time,
reverse that fall: start level with the right cabinet on F♯2,
keep climbing when it cuts out and level off at B2.

## 10 · The Last Machine · v30

Shutter takes the first A from Sprag in bars 116, 120 and 124.
Keep a sine going at F♯3. Widen a pulse against it, raise the
fifth, tenth and fifteenth partials and open the filter. Hollow
out the middle after the drive. Do the cutting after that, not
with six separate notes.

Use the Hounds’ 32 dB cut. Narrow the openings as the pulls
shorten, but lean harder on every other one. In bar 120 get
out of the way of the low B. In 124 delay the last opening by
four ticks so it catches the next A instead of filling its gap.

## 10 · The Last Machine · v31

Striker is the loose wire inside the alarm. Widen a pulse as
the pick goes in. Pull the third, fifth and eighth partials
slightly sharp and bring them up with the filter. Run a brief
scrape through the same drive. Six milliseconds of release.

Keep the low saw under the second C. Take 6½ dB off the right
cabinet and 5½ off the left after the amps for that turn. Leave
the last B2 to Spring. In the first draft a cabinet doubled it,
the next slide lost contrast and the tail into 01 changed.

## 10 · The Last Machine · v32

Leave the cabinets alone. For one bar give Reed a harder breath
at the front of each note and ride the level after the drive.
Open the bellows against the long low E. Close them for the
C♯ pickup and let the guitar drop an octave on G.

The first pass let a long bend run into each backbeat. Move
the whole phrase, not the fifth note. Put the first guitar
stroke on the second kick, six ticks after where it was in the
second draft. That leaves the four gaps on 07 and 10 in reverse.

## 10 · The Last Machine · v33

Pick the B twice on Spline. Let the first land with the left
guitar and the second with the clap, before the right guitar.
Hand the climb to Detent and then to Halo. Keep the whistle
open over the backbeat while the right cabinet dips underneath.
Bring the cabinet back before the next stroke.

Where the high C returns on the fourth tooth, stop both picks
and the bass six ticks early. Leave them long when C is missing.
Keep Knife on the opening slide. Let Detent take the last
F♯ instead: twice up to B, then back to E under the toms.

## 10 · The Last Machine · v34

One cabinet on the left, one spring on the right. Stop
the low fifth early and put the hat on the second F to
leave room for the little synchronised pulse. Let the
pick do the solenoid’s wrench up to B. Keep the whole
tom roll underneath the six fast notes on the way out.

Leave Spring’s thumb walking in threes under the transfer.
It feeds the octave divider. Cutting those last four notes
changed the bass when it came back in Stall, all the way
out to End. Putting them back kept the divider in step.

## 10 · The Last Machine · v35

Quench is the pick on the left. Press is the pair of
pulse and saw jaws on the right. Trade notes, not lines.
Run the octave under them from one side and then the
other. Move the B on the iron half a step early to shut
the wheel with the snare.

For the answer to Burr, drag Quench uphill from F♯3,
then pick it bent and go down past the root. Let Press
finish an octave lower on F♯2, starting a semitone flat
and winding all the way up to the high string’s starting
note. Close the filter in the middle for the low F to cut
through. The snare and the pulse share the last stroke.

## 10 · The Last Machine · v36

The pitch keeps moving behind the stops. Give Mandrel
and Recoil the same fifteen bend points over fourteen
sixteenths. Cut one after the cabinet and the other
after the pedal and filter. Close a little before the
hit; leave about a sixteenth for the other player.

Ride the pick separately. Let it through on the back
of the snare, pull it away from the toms. Leave that
last turn connected even when it drops a long way back.
Give the choir the upper pair of notes and none of
the roots. Keep the old Tine part on the left. Where
the string used to hold a chord, the bass now plays
the five strokes of Flick against the two high drops.

## 10 · The Last Machine · v37

Quench takes the first slide half a sixteenth late. Keep the
pick open. On the next turn Reed holds the slide four ticks
longer than the pick did. Narrow the pulse, then push air
through it again while Quench climbs. Stop them together.

Take the gain down 13 dB after the cabinets and filters to
let Brake through. Vent moves after Stroke and before the
old Bellows gain on Reed. Leave the thumb going through
Spring’s divider even where the other hand takes over.

Pack both cabinets back round the six. Return to F under
the pipe’s high B♭. Leave the high G ringing in the cabinet
and let Filament’s triangle take the last D.

## 10 · The Last Machine · v38

Crosscut on the right, Ratchetbar a little left. Race the
pick up the fourth. Leave it high while the bar comes up
under it. On the way down let the bar go first.

Clutch closes the doubles and the motor after the cabinets
so the pick can carry the bend over the kick. Take the bar
out for the foot, then let it catch up. Keep the two thumb
notes driving Spring’s octave divider, but close the return
in time for the toms. Let the skins ring into Crush.

## 10 · The Last Machine · v39

Ballast is the skin under Shoe. Pitch it to the string, fold
the high notes down, let the first blow fall over an octave.
Keep the beater out in front by a tick or two at the sides
of the pattern. On six take out the delay. The skin stays
low while the right cabinet climbs.

Let the long bends through Vice, Axle and Wreck keep moving.
Take a breath out of them before Broach comes in, twice
on the first bar, once on the third. Keyway picks inside the
breath pattern and gets the wide fall against Ripcord.
