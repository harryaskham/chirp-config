# The Rain Index: sound bank

## 01 · A Drop Out of Place · v8

**The strip.** Make a two-second song inside the song. Leave the first
half second blank. Fire four FM attacks at beats 1, 2, 2½, 3. Leave the
last three sixteenths for marimba with progressively less tube resonance.
No room on the tape. Keep 20 ms free before the next onset for releases.

**Four tape heads.** Give all four the same strip and root C4. Keep the
gate at one. No time stretch. Play C6 for a tiny roll. Play C2 up to C6 for
the bass and its acceleration. Alternate the sides on each run. A third
head goes backwards two octaves higher in the blank leader of the first
three passes. It finishes before the first forward attack.

**The cut.** Divide the fourth head into sixteen pads. Take 4, 8, 10,
12, 13, 14 and 15 counting from zero. Use the frame's seven-sixteenth
pulse first in score order, then last pad to first. Open the stereo image
as they meet. The bass head sends to an octave-up delay and plate. Close
the send before tap five. Duck the return with the head itself.

**A piano that plays itself · v4.** In `tine_clock`, tune seven tines to
the strip. Give each a round body and a short metallic ring at 3.013 times
the frequency. The two sets of seven fit in fourteen additive layers.

To make the A sound first, give it neighbours on either side, separated
by 1/12.25 Hz at D4. Take a falling exponential minus a faster one for the
hammer. Move it to the first stroke and use its cosine coefficients as
signed weights. Put the F# seven sixteenths later by changing the weights
around F#. Continue across all seven tines. Restore each layer's level
with the square root of the sum of squared weights. The engine normalises
each band separately.

Now hold D4 for 12¼ beats. The waves add up into seven strikes. Hold the
octave above for as long. Each spacing has doubled too. Seven strikes in
half the time, then their mirror image because cosines are even. No sample
or reverse switch. Pan the bodies down the keyboard and throw the short
rings to alternate sides. To hear a chord instead, set every strike to
the first time and trim 6 dB.

**The spindle · v5.** Catch the final D5 of the fast run.
Take the middle of the stereo image and pass it twice through
a band around D5. Hold 5250 frames at 48 kHz, close to 64 cycles.
Keep one positive-going cycle in sixteen, then one in four of
those. That gives a click every 109.375 ms. Split the output.

On one side, bring up the clicks for a lap. Turn each group of
five from right to left, with accents on one, three and five.
On the other, echo each click two clicks later. Three narrow
filters in series pick out one harmonic at a time. Count from
the click rate, not from D5. Harmonic 32 gives the D below
the held note. Then 32, 24, 27, 30, 36, 40 and 48 answer the
wheel. The tuning comes from the drum interval, so the third
is a little low against the bell. Ease the kick and bass back
5 dB as each note comes up, then put them back for the tap.
Try passing twice as many clicks. The B drops out. It was
harmonic 27, the odd number in the row.

**Prism · v6.** Play a nine-beat chord. No repeat attacks.
Give each pitch fifteen strings, the middle one in tune and seven
each side spaced 8/35 Hz apart. They gain one turn on their neighbour
in 4.375 seconds. For a note due two seconds in, wind each string back
16/35 of a turn from its neighbour. They come into phase there. Weight
the strings 1 2 3 4 5 6 7 8 7 6 5 4 3 2 1 to soften the gaps.

Start seven banks in the middle. Space their swells 625 ms apart.
Add a brighter mode that peaks a little ahead. Bend its starting
phases into a parabola, changing the bend's sign on alternate notes.
A second clock runs seven times as fast: three banks around B5,
its near octave and a high glass mode. The 1.6 Hz spacing makes the
tap come back every 625 ms without hitting the key again.

For the slow line, space five swells 875 ms apart. Turn all their
strings half a turn in the right ear. Print left and right separately
and pan the readers, not the sources: the sample layer folds each
source to mono. Take a little plate and fade the return before B4.

Reverse the starting phases to play both tunes backwards. Double
the spacing of the strings to get fourteen against ten. Line up
the phases instead and the two tunes shrink to the ends of the chord.

**The orange bar · v7.** Keep a separate memory for each mallet and
each bar. Give the right one the high C-sharp. A wide leap costs
some rebound. The pressure in the grip crosses hands; the wood keeps
moving after the hand has left. Let the time since the last touch of
that bar change the gourd and how far the pitch bends on impact.

Mix the struck hardwood and gourd with a slower bar mode just below
pitch, a short inharmonic knock and a puff of dark noise. Vary the
force of the preceding blow in the model without changing that printed
note. Compare the next attack, then clear the memory to check the null.

Reflect the mallets off a rail at 9.6 ms and a blind at 19.4 ms. Duck
a separate plate under the strike. Let the long gaps open the return.
Reduce the damping as the decay grows. Take the five attacks before
the room, fold to mono and play at half speed. Take two notes from
each end, play the middle E once in the centre and cross the other
four. Stop that E 35 ms before the horn. Keep the chamber tail.

**A fifth without a strike · v8.** The first A4 makes its own answer.
Start 1.5 ms into the sounding bar on the plank send. Drop ten semitones
and set the speed to match. Read 335 ms of B3 on the left. To turn it
around, start 195 ms into the next A and walk back towards the attack.
For the skip, read three times from the same point. Step across the room
in 187.5 ms, then half that. Give the horn a turn without the return.

On the half-time pass, change sides. Hold the stick down longer and
let the tape read twice as far at the same pitch. Keep this return
out of the big plate: fold before the read, cut below 133 Hz and above
3.2 kHz, give it a short room. Let the original four knocks keep their
reflections and the plate. At 1:30 cut straight to the low 808. Pull
that entrance back 1.55 dB, then come up as the bow takes the tune.

**Paper · v8.** Split off the bass after the kick ducks it. Drive it
hard, then throw away the bottom of this copy with two high passes
at 235 and 225 Hz. Keep the rasp below 1.9 kHz in mono. Bring it
back at -14 dB for the first line. Fade under the bow, not before it.
Compare 1:30 to 1:35 through a 250 Hz to 6 kHz band in mono. The
drop from full mono goes from 14.5 to 7.2 LU on both seeds. Pushing
six dB harder costs over three dB of weight below 140 Hz in the mix.

## 02 · Up the Downpipe · v8

**A pitched clock.** Start the Shepard tone on a multiple of eight beats
because its phase follows song time. Set its cycle to eight beats, the
centre to 396 Hz and the gate to 1. The default gate loses the last 1.6
beats of a 32-beat hold. Give each semitone sixteen ticks at 24 ppq.
Strike a pluck at steps 0, 3, 5, 8 and 10, then cross the stereo field
in the other direction on the next turn.

**The other half of the instrument.** Play B3 as three taps lasting
3+2+2 sixteenths. Set `risset` to four layers, eight beats per cycle and
`pitch: true`. When a copy doubles in speed it also climbs an octave. The
attacks land on a curve, but the pitches agree with the held glide at
the instant each one starts. Disable tape pitch to separate the clocks.

**In reply.** Change to seven short B4 strikes with inharmonic partials
and white noise. Set `down: true`, duck them from the stick. Throw the
skin, stick and plucks across a stereo delay of seven 32nds, then tape
and plate. The reed clears space in the return when it comes back in.

**A bow made of skin · v3.** Send the low drum to `hair`. At each break
catch stroke five with rollscore. Start 1.2 ms into it. Play a 4.8 ms sliver
for each slip of a bow. E3 means 164.81 slips a second. Every slip reads
the source at its original speed and pitch. Start a shade flat and bring
in vibrato as the stroke opens. Move the contact point 0.64 ms across
the attack, reversing on the way back. A 7 ms sweep bent the short notes.

For the second phrase start 4 ms deeper and take 3 ms. Work the pressure
in groups of 3+2+2 sixteenths. Ease off near the end of each seven.
Take out the middle two turns of the plucks. Leave the edges to frame it.

**Rosin.** Catch the fourth hit, on the stick, 1.2 ms from the attack.
The same trick with 2.3 ms of wood gives a much shorter answer in contrary
motion. The two MIDI numbers add to 111. Throw each pair left then right
or right then left. On the return flip the pans and open the stick send
by 10 dB. To take either line apart, change its source stroke, not the
notes of the plucked tune.

**Fork · v4.** Take the last B3 stick at beat 477 and a third. Freeze
320 frames at 48 kHz just after the strike. Two overlapping heads
give a period of 160 frames. Pull the 600 Hz harmonic out of the loop
with two bandpasses. Move that one tone with a Bode shifter to halfway
between the two pitches in Hz. Shift it again in opposite directions by
half their signed difference. Both notes now come from one frozen hit.

Ride the pressure down for each change of fingering. Ease the right side
forward for the high answer. As the kit drops out, narrow the image and
move the centre to B4. Split by ±2.45 Hz. At 168 bpm the 4.9 Hz difference
gives seven swells over four beats. The rhythm lives between the notes,
so keep some of each side in both speakers.

**The snare remembers · v5.** Freeze 19 ms of the snare just
before the kit drops out. Send the stick's two beating pipes
to `pawl`. Read the empty bar back at full speed, then at
five sevenths and four sevenths. On the fourth read keep
four sevenths and stop a beat early. The tape runs quieter
than the mix by 120 dB. Both gates hear it before the fader.

One gate lets the snare wires through a moving low-pass.
The other opens on a bell made from the same snare. Pick
out 2529 Hz with three bandpasses, shift down by 1200 Hz,
then move the remaining 1329 Hz to the next note between
swells. Alternate sides. The pitch lane gives the notes
but the beating stick decides when they start and stop.

Route the dry snare, rim and stitches through `grate`.
Ease them back 7 dB and bring the wood up 3.5 dB without
changing the room sends. Release both moves under the E.

**Siphon · v6.** Take the pitched snare after its gate. Read
beats 524–527 three times from each end. Match grain pitch to
tape speed: three quarters, three fifths, one half. Run the
other head backwards at one half, three fifths, three quarters.
The gate's short first stroke gives away the direction.

Collapse each read to mono. On the backwards head, rectify the
wave to put its tune an octave up, then high-pass twice at 560 Hz.
The near unison is a trick of the ratios. Three quarters of A5
is 660 Hz. Half of E5, doubled, comes within a hertz of it.
At the far end the same notes have traded places and the ratio
is just over four to one.

Start close together. Open the pan under the second pair and
keep going until the last E. Send both heads to the same short
chamber. Ease the dry kick, pipe, glass and keys back 9 dB under
the crossing. Restore them a beat before the six slow notes.

**One wire · v7.** Give the belembao a string that keeps moving
between blows. Estimate the phase at the next contact from the
previous stopping point and time elapsed. The wand changes direction
on each stroke. Let the string meet it or fall away from it. Pull the
pitch into place as the hand changes stop. Take the gourd away from
the ribs over the length of a stroke and mute it on the way back.

Put a tuned Karplus–Strong loop under the gourd, a short skin mode
below it and pink noise at the point of contact. Compare against the
plain bow using the same 23 strokes. Keep the glass bright beside it.

Take two wall taps at 7.7 and 26.1 ms. Key the plate from the close
bow, opening the decay and easing off the damping for seven throws.
Take a mono tap of the glass before the hall. Play each of the first
seven strikes twice through a short chamber, ducked by the live glass.
Lean on the sixth return of the second group where the two collide.
Give the first three snare ghosts a 3.75 ms slap. Trim the low end
of the slap at 420 Hz. Give the last tap an extra 5 dB on that path.
Keep the slap out of the hall.

**The bellows · v8.** Take out the phase modulation reed and its insert
echo. Two free tongues, 4.6 cents apart in a bandoneon chamber. On a
push, approach the pitch from below. Let the pressure crest late. On
the pull, start just sharp and put the crest early. Let the same hand
open the shutter, sharpen the edge of the slot and then run out of air.
The valve closes before the next intake. Leave some of the click in.

Keep one mic nearly central. Take a mono reflection 16 ms later on the
left, then let a moving delay spread it out. Key this return from the
close sound. Pull the hall down. Take a separate feed from the reed
to catch the release of the third and fifth notes, before the hall.
Start reading 0.18 beat past the end of the note. Play towards the
attack at half speed an octave down. Start a quarter beat after the
finger lifts. Key this path from the wire, not the reed. Give the
backwards notes a hard wall 11 ms away instead of another chamber.
At 2:32.05 hold the last backwards F sharp for seven sixteenths.
Reach back into the steady pressure, right up to the next wire hit.

## 03 · The Tidemark · v8

**Play the empty steps.** Use a short noise attack with no oscillator:
pink with white 9 dB below it, 0.18 ms attack and 6 ms decay. Alternate
hands. On the left, run it through a wet tube resonator. On the right,
use strings. Set both to E3. The hands change sides as the bass recedes.

**Tune between taps.** Give each hand its own root lane. Start moving a
quarter beat before the strike and arrive 100 ms early. One side retunes
while the other rings. The lane offsets in semitones are −5 −3 0 2 5 3 0 −2.
Lower the second step to −4 when Coin takes C natural. Let the decay grow
from 0.68 to 0.99. To transpose Ebb, change the two resonators' tuning,
not the strikes. Try +2 against the same pitches in Coin.

**Flood the basin.** Send the thumb and both hands to an eleven-sixteenth
stereo delay, then tape and chamber. Duck the return from the flute. Give
the thumb a breath of white noise high-passed at 5.9 kHz. Start it 1¼ beats
early and let the attack take nearly the whole note. Pull it back by
6.5 dB as the bass drops out.

**A bouncing ball becomes a note · v4.** Send the right bell to `rush`
and the low sine to `ebb`. Fold each send to mono. On the first, take
13.5 ms into the B3, 8.5 ms into A4 and 25 ms into D4. On the second,
use the same point 44 ms into the G1 for all three answers. Duck the
floor by 14 dB after taking the print. Let the prints keep ringing.

On each side of the left bell leave a gap of 0.075 beats. Work out from
there. Space taps one period apart at the note you want. Stretch each to
1.17 periods, up to 12 ms. After the held note, multiply the interval by
1.115 each time. Play the bell side in towards the gap and the bass side
out. Pan each tap according to how far it is from the gap. Low-pass the
bell at 640 Hz to tuck in the third harmonic, the bass at 2950 Hz to let
the taps through. Put both in short chambers.

Test it on the first B. Take a semitone off the length of each interval
by dividing by the twelfth root of two. The C# becomes D. Transpose the
grains instead and the C# stays put.

**Print the bow twice · v5.** At unison, pull the bass back 8 dB and
the tines 14 dB. On `shell` read the A3 bow stroke backwards at six
speeds. To play the tape straight through a grain boundary, set pitch
to twelve times the base-two log of the absolute speed. For the D4,
play two cycles of the bow at a time, overlapping by one cycle.
Start each pair at the same point, beat 285.221. This keeps a steady
D even if the player bows the A a few cents sharp.

Now feed that D to a second rollscore. Each note is eleven copies
sounding together. Tune the middle one to the note; space its neighbours
by one cycle per turn of Coin, or 8.4/11 Hz. For each tuning, take
the Fourier coefficient of four peaks at the centres of slots 0, 3,
6 and 8. Its magnitude sets gain. To set phase, move the read point by
the corresponding fraction of one D cycle. The copies add up on the
four strokes and cancel between them. Move the read points, not the
trigger times, to put all four strokes a sixteenth later.

Lift the last C# and B on the celesta by 3.25 dB at the attack. To
remove the rhythm without losing the long D, zero the levels of the
second bank. To remove both, mute the whole return.

**Row together · v6.** On `shoal` pick out 369.1 Hz, the fourth partial
of the bowed F#2 at beat 73¼. Take a single long read at E4. For each
20 ms hop advance by the fractional part of E4 in Hz divided by 50,
in cycles of the source. That keeps the bow in tune while
drawing the stroke out past the first thumb attack.

Send the read to six dual frequency shifters. One stays put. The others
make five pairs, one to five cycles sharp and flat per eleven eighths.
Use the Fourier weights of the same four peaks as in the last Coin,
one per frequency. Each pair shares a gain. Before the fader opens,
bend each pair briefly so the area under the bend gives its starting
phase. Narrow the stereo pairs to a third of their width.

Over the last 0.85 beat bring each shifter to zero. Choose the rate
halfway through that slide so the accumulated phase ends on a whole
cycle. The notes agree in pitch and phase. A final shifter after the
sum slides the E up to C#. Stop that slide to stay on E. Lift the two
dry attacks after the sends so the echoes keep their old level.

**Under one bow · v7.** See `crossing` and `jetty`. On `elbow`, use one
bowed string for both notes of a reply. Move the pitch of the running
waveguide instead of firing the second note. Keep the six original pairs
in the score of `cello` but take its fader down before the sends during
those replies. The low line and the final E4 and A3 stay on that track.

Lower the speed before changing pitch. Sink just below the target,
then pull up into a late vibrato. Give the string more weight as the
bow catches, then let it travel. Bring the bow closer to the bridge
on alternate strokes. The first speed and pressure leave their mark
on the second note even if the first sound is muted after synthesis.

Send the hands across the water. On one side a hard wall at 15.4 ms;
on the other a darker reflection at 31.7 ms. Exchange them as the
fingers move. Pan a modulated plate against the early returns. Key
its compressor from the bow, open up the top and lengthen the decay
on release. Ride its return up 0.19, 0.44, 0.69, 0.69, 0.44 and
0.19 beats after the ends of the six answers.

**The question · v8.** See undertow, phrasing and front. Cut events,
not a master fader. Leave the two clocks running on paper; let the dry
attacks and sends die together. Retire the C sharp dip: those bells no
longer play against the C natural in the second Coin.

Put a close alto flute just right of centre. The high piao in the old
canon plays two octaves above the key. Let it reappear above the bells
instead of asking it to carry the new low line. Shape the alto's air
from note length, strength and the gap to the previous note. Carry the
pressure through short gaps. Let the air fall and vibrato rise on the
long C. Leave room for its tail before the answer from the tines.

Bring the tines and the two hands forward where the bells leave. The
first high bow change now stands alone. Give it another 4.75 dB before
the reflections and plate, then let go. Keep the older plate rides.
The low G still plays the last D of the turn through the tape heads.

## 04 · Coin-Op Weather · v8

**Play a tune with a clock.** In `train`, every strike is F#5 at the same
starting phase, under two milliseconds of decay. Give it two inharmonic
partials at 2.42 and 3.96. First expose four separate strikes at steps
0, 3, 6 and 8. Accelerate by solving for the time of each successive
cycle of an exponential frequency sweep. Keep fractional ticks.

**Where the note comes from.** At 164.81 hits per second the lines in the
spectrum are spaced an E3 apart. Use the time between hits to play C3, B2
and G2 as well. Narrow the pan as the rim picks up speed. Fan it out again
as it slows, sending the loose contacts to a five-sixteenth delay. To check,
mute `edge` at 1:39.52. To transpose the four pitches up a semitone, divide
the offsets within each burst by 2^(1/12). Leave the F#5 alone.

**A mouth for the machine · v4.** Send the metal contact two ways.
On `lip`, drive a moving vowel filter with the pulse train itself.
Start on O. Slide towards I, open to A on the second note and use a
short U to lead into E. Ride the pan across the dry centre.

On `teeth`, catch the strike at beat 200.75. Play 2.55 ms of it 3,208
times in six bursts. Space the grains unevenly, scatter them across
the tray and bend each one by up to three semitones. Read backwards
from the far edge of the hit for the intake. Turn round and let the
attack through for the stops. Keep the third and fourth bursts apart
so the heads have room to finish. Both returns go quiet on beat 220.

**The keys catch it · v5.** Keep a second copy of the four vowels
on the silent bus `bellows`. Read each at twice the speed without
moving its pitch. Start the third read further inside the vowel
to miss the stop. Send the four piano keys to `pallet`.

Take 1.57 ms from each key, 25 ms into the note. Repeat that slice
at twice the key's frequency. Those tiny reads make the carrier.
Stop and start it in groups of one, two, three and six. Shape it
with the 24 bands of the earlier vowel. Bypass the vocoder and
the little buzz still plays the tune. Move the read back before
the piano key and it falls away.

Pan after the vocoder. Alternate right and left within each group.
Let the dry edge fall across each clipped note on `brim`, after
the send to the tray. The old room keeps ringing under the springs.

**Six springs · v3.** Use a second contact at F#4 with a longer decay
and a quieter partial at 1.47 times the frequency. Use the same patch,
velocity and filters on all six pins. At 49 hits per second per pin the
middle of the stereo picture can sing 49, 98, 147 or 294 Hz. Change the
order of the attacks, not their number.

For m = 1, 2, 3 or 6, shift pin j by (j mod m)/m of a period. Ease into
each new pattern over a sixteenth. Sum to mono and the harmonics that
are not multiples of m cancel. Raise the level by 10 log10(m) dB as the
pins separate. Pan even and odd pins apart on the fan lane. In sixth
gear the two sides play three against three, half a cycle apart at the
lower octave. Collapse the fan to hear the upper line alone.

**Ebb.** At beat 253 divide the eight piano frequencies by six and use
those as the pin rates. Give the six attacks of a cycle the same velocity.
Decay from cycle to cycle, rise into the A and G, and clip the last D.
Lock all the teeth to the first pin to take the tune apart.

**Change in the tray · v6.** Send the piano after the vocoder
to `purse`. Pack its four answers into four adjacent beats, one
key to a beat. Copy those 3.9 beats forward seven times, ten
seconds a step. Keep the copies inside the return. Take the cuts
from the last copy, starting at the back of the last B.

For a long note from a short cut, overlap six cycles of it every
three cycles. Read each window forwards. Walk the start point
backwards in whole periods so that the waves still line up.
Filter twice at 540 Hz to bring A and G out below their octaves.

Send the tin to `till`. Leave the hit in and stretch a second
piece of the same hit to keep the gate open as the coin slows.
The gate reads the key before its fader. Bypass the gate
and the piano plays in a single breath. Miss the middle D when
packing the reel and the eighth reply loses its voice over
a minute later.

**Refund.** Keep near and far. Slide far half a period late halfway
through each note to lose the odd harmonics. Reverse that motion for the
second eleven beats. Mute either pin to keep the low octave throughout.
As the kick lands, give both pins a little more body around 106 Hz
and cut the box sound at 350 Hz. Ease out of both moves after 22 beats.

**Three folds · v7.** Play the right hand on a single free reed. Let a softer
octave speak underneath. A button taps a short bar, with the noise of leather
under the tap. Follow the distance between buttons and keep a running count
of the air used. Reverse before the folds run out. On a close pair of notes
the closing valve leaves enough pressure to start the next reed early in its
swell. Give the player a fresh grip after a long rest.

Send two short reflections across the case at 11.3 and 21.9 ms. Hold down a
third, darker return from a plate while the player is pushing. Lift the return
and open the top of the decay in the gaps.

For the chord, take three pieces of the same A, starting a little farther in
on every stroke of 3+3+2+3. Keep the tape moving at one speed. Change pitch
inside each pair of overlapping grains. Flip the pan on alternate turns.
Let the piano duck the chord but lean into the second and eighth strokes
so they still answer it.

**At the counter · v8.** Replace the pulse lead with one glottal voice.
Start the consonants ahead of the beat. Keep the fold moving through the
vowels, even as the pitch drops from E4 to G3. For each syllable, ease
from speech into a pitched centre, lean into it and let breath take over
as the pitch falls away. Start softer on the exposed lines. Let the
vibrato come in late and carry over to the next syllable.

Keep the close sound near the middle. Send it left to a wall 8.8 ms away
and right to a short plate. Both turn down while the singer is working.
A third send catches each selected vowel after its consonant. Scatter
the pieces across the beat and let the kick duck them. The pieces walk
in from the sides as they get shorter. On the last six, clear the floor
and bring the sound back towards the middle. After the kit stops, play the four syllables
with nine strikes each on the spinning contact. Leave the key fixed at
F#5. Change the space between strikes to suggest the falling notes.

## 05 · Umbrella Exchange · v8

**Teeth.** Centre two sine oscillators on G4, one 3.9 Hz sharp and one
3.9 Hz flat. Do the same at C4 with a 3 Hz offset. The difference in
each pair gives the sixteenths at 117 and 90 bpm. Double each oscillator
with a vocal pulsar at the same ratio. Leave jitter off. Open the duty
from 0.18 to 0.83 over two crossings and close it over the next two.
Hold through all four crossings with gate 1. No retriggers for the pulses.

**Spare tick.** The other clock runs at six steps per second. Set a
rollscore return on each lead, dry at zero. Recall the real attacks of
the solo crossing on a grid of 26 half-steps. Read even indices into
one sweep, then odd indices at half speed and down an octave into the
next. Join them at normal pitch in sweep three, with shorter gates.
Count each sweep from the wiper stroke. The odd group enters one step
later. Repeat the last attack at step 39 and give it one step. Send the
cuts through a short plate into the horns.

**Subtract the clocks · v4.** Put a frequency shifter on each voice.
Move both sides of a pair the same number of Hz. The tune changes but
the pulse rate stays put. Every thirteen sixteenths, pick two adjacent
harmonics of the bass note you want. Over F2 Bb2 G2 C3 twice, use ranks
4 3 4 4 5 6 6 4 on the fast voice and 5 4 3 5 6 5 7 3 on the slow.

Send both to one octave rectifier. A single voice would double in pitch.
Together they also make the difference. Keep the bass from the return.
For F2, one voice centres on 349.23 Hz, the other on 436.54 Hz. Their
difference is 87.31 Hz.

Pan the flat halves of both pairs left and the sharp halves right before
the rectifier. Fold the result to mono afterwards. The 3.9 and 3 Hz
offsets subtract too: the bass has lines 0.9 Hz either side of the root.
That makes three pulses in the time the other two take to play thirteen
and ten. Flip the fast pair and the offsets add instead.

**The awning · v5.** Just before the eighth bass note, turn the fast
pair round. Put sharp against flat and flat against sharp. The C now
has two lines 6.9 Hz either side of it. Give that C another 2 dB.

Take the mono return to a second octave rectifier. Low-pass three
times at 20 Hz. The difference between the two lines is 13.8 Hz.
Double it three times. At each step use two band-passes at Q 3,
first at 27.6 Hz, then 55.2 and finally 110.4. That gives you A2
from the rhythm itself.

Capture 2.45 beats, starting 0.45 beat into the C. Play that A at the
start of the next 5/8. Four more rollscore inserts pass it along.
Each reads the previous short bar, thirteen beats back. Leave the
dry signal in from the second insert on. Translate the A with a Bode
shifter, move the pan and dip the level between notes. Keep the head
fades short: five passes can swallow the start of the last high A.
Pull the bass, kick, roof and both leads back for each short bar.
When the fast pair stays put, the solo disappears.

**The wheel · v6.** Keep a strip of air from the trumpet's D4 and
a narrower strip of grain from the horn's G4 half a beat later.
Take the trumpet *after* rectifying, smoothing and compressing it;
take the horn *before* rectifying it. The two strips are 2.65 ms
and 1.62 ms long. Repeat once per turn of a low D (36.71 Hz).
Across 51 turns, let the left strip give way to the right.

Read this tape once with four heads a quarter-turn apart. Everything
but the multiples of four cancels on a steady pulse. Six heads a
sixth of a turn apart give the sixth harmonic instead. Use 4 6 8
over the first five eighths. Thirteen beats later read the same
tape with 6 7 8 7 6. Leave speed and pitch alone. The seventh lands
at 257 Hz instead of 262. For a broken version, spread the heads
14 percent further apart. Four then favours the seventh, and the
arch comes out a step lower in the harmonic series.

Let the floor, chords, horns, frame and paper dip 12 dB under each
pass. Keep their room sends. A separate short chamber on the wheel
lets the new notes follow the old ones back out to the street.

**A hand over the bell · v7.** Keep the mute and the valve action
separate. On a B-flat trumpet, try valves one and two for the concert
G and D, then the third valve instead. Let the number of fingers that
move set the tap on the felt. Let the lips lag behind the hand. Mix a
little open bell under the Harmon and let it out as the palm opens.

Each call takes one breath. Between notes the tongue holds some of the
pressure back. The time since the last release sets how much gets into
the next attack. Soften the preceding blow in the model and leave the
printed notes intact. Compare 12 ms slices at the next attack, not just
a phase difference. The two long notes take opposite turns on the mute.

Put the hard wall at 8.1 ms and the cloth at 22.6. Duck a separate EMT
plate from the close horn. Open its decay and lift it as the valve lets
go. Take the second call before those returns. Play the five attacks in
reverse order at normal speed, then in order at half speed. Read seven
short pieces from the held note, starting at double speed. Keep speed
and pitch together as the seven come down to meet the synth. Pick out
the first B-flat on the vakong after the swap, velocity 0.74 for 0.16 beats.

**The last key · v8.** Trade the pad for a reed electric piano.
Let the force of the strike set the bark and brightness of the attack.
Ease off both as the note settles. Give the swinging reed time to open into
a tremolo on the long notes. Keep the little B-flat on the way to C short.

Split the keys between the close pickup, an overdriven cabinet on
the right delayed by ten milliseconds and a chamber that pulls back on the attack.
A fourth path catches the end of the phrase. Take the hammer out of it.
Read the note forwards on one crossing, backwards on the next, with
the heads running at the speed of the new pitch. Start the answer wide
and step towards the middle. Let the kick take a little out of the return.

Keep the left synth playing into its tape even when the piano takes
the lead. Close the fader after the tape. When the fader opens, bring
the old echoes with it. Let the capstan keep its place for the handoff.

## 06 · Between Wipes · v8

**Rubber as a mouth.** The noise sweeps on `away` and `back` are also keys
for two twelve-band vocoders. Give each a pitched reed with a little edge:
sine FM at 2.002:1, a detuned saw or square, and a triangle an octave down.
One lane moves the FM depth, low-pass and send to a five-sixteenth throw.
Let the vibraphone duck that return.

**Take off the mask.** As the underpass approaches, lower the vocoder mix
and compensate the reed level on the same lane. Bring the pan positions
together, then fan the dry pair out. For a control, key both vocoders from
`hub` instead. The kick is absent both at the gear change and in the tunnel.
That key change takes the melody out of the first gap but leaves it in the
second. To remove the pair from both, use `--mute left --mute right`.

**One car in eight places · v4.** Take D3 at beat 170 on the Imorod
horn. Read the drone under the shell through 88 overlapping heads per
pass on `lane`. Step by a 64th of a beat and fade over the same time.
For the tune, run the tape at the target frequency divided by D3.
Approach two semitones up, brake over three sixteenths of a beat, stay
level from an eighth before the late attack to three eighths after it,
then fall two semitones. Use the area under that speed curve to set the
read position. Wrap by 48 cycles of D3 so the heads agree on phase.
Change direction in the stereo picture on each pass. Keep the tape
running forwards. Roll off the shell above 365 Hz.

Pull the right reed down 15 dB for the horn and add 15 dB to its send
on the same lane. Without that second move the right half of every
fold retreats along with the player.

**Pass the recording on · v3.** Give each reed its own send, `arch` or
`vault`. Capture after the vocoder. In the tunnel the vocoder is dry.
Collapse the capture to mono, then swap sides for Handle. For the answer
read the right hand at double speed up an octave. Place the cuts on the
half beat, taking the audio from the late attacks. No grid correction
to the player's part.

Each further insert reads the previous insert's output. Take the front
of each note, reverse the order and tighten the spacing. Do not reverse
the sound. Leave the dry path on after the first insert so each generation
gets through. Zero the gesture levels of the five-beat version and the
three, two and one vanish too.

**The held chord.** Use the same 20 ms trick as One Stair Missing on the
four strokes at beats 172, 173 plus a sixth, 174 and 181 plus a sixth.
G4 Bb3 D5 F3. Raise the second and fourth an octave. The last head enters
a beat and a half after the first. Close the four together.

**Rain from one hat.** On `mist`, steal an open hat before the gear change
and one before the tunnel. Switch between forward and reverse at different
speeds. In the tunnel leave the last drop in each group intact as the
source of the next group. Filter above 5.4 kHz and put it through a short
plate. The drummer need not play inside the tunnel.

**Four pairs of gears · v5.** Send the passing horn to
`starter`. Take the middle of the stereo image. At the level
part of the last pass, hold sixteen cycles of G2. A Bode
shifter puts that one note through the five tries of Handle.
Change pitch when the motor is between pulses.

For the first try, shift the left channel up a quarter Hz
and the right down a quarter. Add them in mono. The two
frequencies beat once in two seconds, three beats at 90 bpm.
Repeat the shift and sum four times in all. The gain follows
a cosine to the fourth power. Give the shifters a quarter
turn of lead so the first pulse starts from silence. Stop
them in the trough. Next time use half a Hz, then three
quarters, one and one and a quarter. The beating makes the
swells. Give the final D another 2.9 dB.

Send the result to `coil`. Read across the crest of each
swell at double speed and pitch, throw it to the opposite
side and bring out its octave with a little full-wave
rectification. On the fifth try the last reader is close
behind the writer. Start it 0.16 beats before the crest.

Move the fourth reader a quarter cycle into the G.
Group both returns with the two folding reeds, reset,
mist, sump, sodium and nylon on `clutch`. Ride them down
6.4 dB together as the fourth click crosses the last D.
Change the source pitch of the twelfth slice: the change
in the next four slices stays over 41 dB below it.

**The climbing motor · v6.** The two octave gears take their
sound from the first G of the fifth try, after the four pairs
of shifters. On `shaft` set aside 120 ms of the crest. Carry
it forward in seven steps of eight seconds. Feed the result
to `pinion` as it is and to `crown` at twice the speed.

On each of the two gears take four periods at a time, with a
new read every two periods. Change the speed and the interval
together. Leave a little drive between notes. Use that time
to change pitch. On the climb from G to the next G, turn up
the lower gear along a sine curve and turn the upper down
along a cosine. The lower gear ends where the upper started.
Swap back on each new bar.

On `belt` swing both gears across the windscreen. Push the
first five swells through a parallel Serge fold on `burr`.
Cut back to the smooth motor for the two bars of six.

**Two fingers · v7.** On the nine late chords before the tunnel,
close the old nylon pair. Play two Blanca strings independently.
Keep the centre of each stroke where the chord was. The wider the
interval, the longer it takes to get across. Travel from the previous
grip changes where the fingers catch the string and how far the attack
starts from pitch. Carry part of that movement into the following
stroke. The wider stretches tire the hand. Stop the note sooner.

Put the windscreen 6.7 ms away and the mirror 16.2. Feed an EMT plate
from the two fingers together. Key its compressor from the seat. Let
the high end and decay follow the stroke and lift the return as the
palm comes down.

On each stroke swap the sends to five and eight sixteenths. Give the
two returns a lift around 740 Hz. Turn the low mids outwards before
the master pulls the bass in. On the second and sixth strokes the
sub and its double meet the nail at the left edge. Let them dip there,
without moving the kick. Pass each blade to the other delay in parallel
with the wide returns. Both paths now take thirteen sixteenths. Put
that sound through a short spring and close it to the centre.

**Miss a bar · v8.** Take out the FM double. Run a fretless string down
a fingerboard with no stops. Start slightly towards the previous pitch;
a leap needs a bigger correction than a repeated note. Let the hand
press harder after the octave. Just before the long note slips, push
the string hard against the board and then take the weight off it.

Keep the low end of the pickup in the middle. Let the kick push back
on it. In parallel put a folded-horn bass cabinet on the floor of the
car. Send a little of that to the back of the boot and bring it back
17 ms later on the right.

Give the upper part of the note another path. Roll a two-formant wah
into a small valve amp. Open the vowel as the note falls. Move it across
the glass, lift that fader with the pedal, then pull it back in before
the next stroke. Keep the attack narrow enough to pick the rhythm out
even as the vowel moves.

## 07 · Pascal in the Gutters · v8

**Triangle kit.** Five new Tiv-inspired synth patches on pin 13ba4c40, not samples.
The layer names are preset labels. Extend the patches and put extra filters and
sends on the track to preserve the patch gain.

| Patch | Gain (dB) | Use in this song |
|---|---:|---|
| tiv-gbande | −4.7 | Right-hand skin; the other half of the slit-log pattern |
| tiv-indyer | −4.2 | Left-hand log; starts the triangle |
| tiv-gbenda | −8.2 | Dry scrape, one every eleven sixteenths in the pipe sections |
| tiv-korough | −0.5 | Sustained horn, the long version of the borrowed climb |
| tiv-ichegher | −4.9 | Seed rattle filling selected empty cells |

Calibrated on A3 for two beats at 120 bpm, RMS from 20 to 980 ms, target −19 dBFS.
The song rolls the rattle off at 5.4 kHz. Keep it behind the log.

**Pipe.** Three sines at ratios 1, 2.02 and 4.15, relative levels 0, −9 and −20 dB.
A 2 ms attack, 136 ms decay, 0.23 sustain and 87 ms release make the C3 a hard
downbeat. Gate G3 and D4 shorter, and give them less velocity. See the generator.

**Two banks.** Strike one short drop at each downbeat. Four delays in
series have zero feedback and times of one, two, four and eight sixteenths.
Switch on the delays that add up to the row number, counting from zero.
At each active stage use a half-wet mix and restore 6.02 dB immediately.
For row 5 the first and third stages make hits at 0, 1, 4 and 5. This is
Pascal's triangle modulo two: each delay doubles the pattern so far.

Give each column a frequency offset from A4. A single-sideband shifter
after the delays moves the fundamental to the tune and shifts each upper
partial by the same number of Hz. Move the control in the gap before the
hit and centre it before the long rest. Pan left for an even number of
delay passes, right for odd. The full row goes L R R L R L L R, then
its opposite. In the river halve the offsets for A3 and take them out
for the last five notes. Pull the offbeat hiss back by up to 6.5 dB.

**Three mouths · v4.** A G3 with two sines and a Klatt vowel plays
once. Keep the sound inside a sixteenth, leaving a gap on each side.
Record that step. Keep it, play it backwards, play it forwards. Raise
the backwards copy by a quarter of G3 in Hz, the forwards one by half.
Now do the same to the entire result. After four passes there are
81 syllables from eight replay gestures. The heights go 0 1 2 3 2 1
2 3 4 and so on. Take out pass three and the last reversal leaves
steps 1–9, 46–54 and 55–63.

Shift the nine heights onto G3 A3 B3 C4 D4 E4 F4 G4 A4. Open the
talkbox vowel as the line climbs. Trade sides as the syllables
reverse, swapping the pattern every nine steps and again at 55.
Lean on every third step, harder every ninth.

Send the result to a mono capture. At step 55 play steps 1–27 on the
left and 28–54 on the right, 10.7 ms ahead of the live voice. The
first climbs a third below it. The other goes the opposite way.
Keep the voices out of the hall. As the five low notes approach,
dip the scrape, horn and pad by 6.5 dB at 1.92 kHz.

**Four locks · v5.** The same four strings play the whole solo.
Take a short send from each of six kicks, then three log strokes.
Fold to mono. High-pass at 390 Hz, low-pass at 675 Hz. Put two
sympathetic banks in series, each tuned to B4 C5 D5 A4 with 4.5 s
decay. The second bank holds the sound up for the third note.

Each string has a switch that silences it. At 48 kHz use delays
of 1215, 963, 1839 and 1473 frames respectively. Set feedback to
zero. Half wet puts a string against a copy close to an odd number
of half-periods late. They cancel. Pick long enough delays that
the neighbouring notes get through. To play B4, leave its delay
dry and put the other three half wet. Change switches in the gap
between notes. Bring the level up after the echoes have settled.

Lift the ends of the phrases into a compressor. Pan the notes
before recording them. For the low answers read the fifth, fourth
and third kick phrases in reverse order, each note backwards at
half speed. Start each head on the new grid, a little before the
high note comes through. Pull the last B3 back to leave D5 clear.

**Mill · v6.** This time take one hit from each drum. On each send
put two sympathetic A strings in series. Shift the result up 10 Hz.
Hold the ring with a stationary head. At 450 Hz the wave makes nine
whole turns between the head's grain starts, 20 ms apart.

To make the held note breathe once a bar, shift left up 0.28125 Hz,
right down the same amount, then fold to mono. The halves cancel
mid-bar. Do that four times in series. Two more pairs at twice that
rate draw a notch a beat either side of the swell. The shape is
cos⁴(x) cos²(2x), where x runs from zero to π each bar.

Send the skin down two pipes and the log down a third. Delay them by
2, 3⅓ and 4⅔ beats. The swells now take turns in triplets. Move each
pipe's pitch in its gaps. Fold the skin with Chebyshev polynomials;
rectify the log for a brighter second harmonic. Bring the folds in
towards the middle of the tune.

Pan the three pipes before they meet on eddy. Start the first reverse
head at beat 28, reading back from 25⅓. Take that result at beat 44,
reading back from 36. Both heads run at −2 and up an octave. Mute the
first read to lose both turns. Set the three delays equal to hear the
twelve notes become four chords. Let the chamber follow the heads.

**Opposite hands · v7.** The Tiv drum and log each keep the force of
their last blow. The hands share grip and travel. A short gap leaves
the skin tight. A long reach shifts the contact across the head.
Soften the preceding blow in the model without changing the score:
the next pitch fall, contact and grain change together.

Pair gbande with a second head coupled through air. Give indyer a short
free bar. Keep both close, with a little white noise under the tip.
Lower the barrel resonance on the low G so the bend settles back on
the bottom mode. When the reed and haze leave, ride the pair and the
returns down 3.2 dB together for the exposed bar.
Send both to two walls at 11.4 and 19.7 ms. Duck a separate Lex plate
from the close pair. Lift the return and open the decay into long gaps.

Take 96 ms from each log stroke, fold to mono and run it back at twice
speed. Finish 3 ms past the missing grid point one bar later. These
27 short reads need no pitch correction. The tape gives the octave.

**Two roofs · v8.** Take the tracker, the chord stabs and the little
Easel sparks out. Put a human lip whistle where the tracker was and a
hammered cimbalom across from it. Retire the three pipes of the mill.
The two players barely move in stereo. Their reflections cross.

The air takes a moment to catch up to the lip. Scoop up to the first
note, catch the short one from above and let the vibrato come in after
the attack. Keep the last B steady for half its length. Bend it as the
pressure falls. Open the send to the wall across the street on that
last breath. A longer note takes longer to reach the wall in the mix.

For the reply, alternate the hard edge of the beater with a softer face
on the second of each three strokes. Press the short notes shut. Let
the longer courses ring against one another. Catch the peaks after the
hammer has already gone through.

Take the whistler's early reflection from the right after 49 ms, the
hammer's from the left after 31. Give them a common courtyard. Let the
close whistle push the chamber down while the player is blowing.

Six times, take the bent note before the reflections and read it back
at half speed, backwards. Start a little after the end of the note.
A high B falling to E comes back as a low E rising to B. Send this
third sound into the court too. At the long fall stretch the tape
answer out to four beats. There is no extra note on the staff.

## 08 · One Stair Missing · v9

**One strike, five heads.** See `tine`, `head` and `remember` in the generator.
Render a two-beat E4 inside the song, without the room. Read the same print
on five tracks. Play it straight on rail. Keep about 17 ms on clack. Skip
73 ms on wake and 117 ms on choir, then crawl across the ring at 0.092 and
0.057 speed. On swell, let pitch and gate set how far back the reverse head
starts, up to the end of the tape. These are new readings of one strike,
not recordings of the last note as played.

**Distance.** Send the three ring parts to a sixteenth-note ping-pong delay
through tape. Let the dry thumb push that return down 12 dB. Bring the dry
voice forward as the chord folds up. For a solo on pin 901887e0 include the
inner track as well: `--solo wake --solo iron`. To hear what the bar loses,
use `--mute clack --mute wake --mute choir --mute swell` on the full song.

**The missing fundamental · v4.** On `well`, take F1 from the start of
each of the first two flights. Pass it twice through a narrow band at
43.65 Hz. For a missing note two octaves below the rail at frequency f,
read the filtered bass at f/2. Multiply by a sine at (n + ½) × f.
The pair that comes out is n × f and (n + 1) × f. Move n through
1 3 6 8 6 7 8 11 | 10 11 7 8 9 6 5 1. The two lines move in the same
direction even when the bass goes the other way. Keep the carrier steady
on each step. Switch during the gap between reads.

On `cellar`, take the F1 six strides before the turn. Read all sixteen
pairs from it in reverse order. Rectify the pair with an octave folder,
then low-pass twice at 198 Hz. That brings f out as a real bass note.
Raise the carrier by a fifth of its frequency: the pair moves but its
spacing stays put. Raise F1 to F#1 instead: the centre stays put and
the bass goes up a semitone.

Make room at the second gap by pulling the kick and iron parts back.
At the slow chord carve 355 Hz out of the four sustaining heads. Narrow
the hall return over the last two beats of the song.

**The turn in five · v5.** Take a third-generation sound. The tine
on the rail has already come back in reverse on `lost`. On `riser`
catch the B at beat 539.9. Stop the head. With a 20 ms grain interval,
ten cycles per hop give 500 Hz. Shift that line to five thirds of the
desired frequency. Multiply by a sine at 5, 4, 3, 2 and 1 Hz, half a
second each. The two sidebands meet and separate twice per cycle.
That's the rhythm. Run the multiplier a little fast before the first
attack to start on a zero crossing.

Feed this to `ferry` as one continuous sound. Run the whole bar
backwards at three fifths speed with pitch following speed.
The gaps grow by five thirds. The two rates cancel in the pitches.
Take away the multiplier to keep the notes but lose the rhythm.
Take away the frequency shift to keep the rhythm on one note
in each direction.

At 3:20 let the A bass dip by 5 dB while the B is ringing.
Ease into a 1380 Hz cut after the opening join. Dip the kick
at 49 Hz under the first part of the descending staircase.
That keeps the low drum out of the way of the two whistles.

**Catch a live chord · v3.** On the rail send, play the actual strike through
three overlapping heads on `echo`. The second opens on E4. The third runs
backwards. In the long chord the A3 and C#5 surround E4. Lower the velocity
of the thumb at beat 81 and the chord falls with it. Leave the fifteen
contacts independent so the gaps still close in the quiet version.

**Tune the stretch.** At 20 ms between grains, take the target frequency,
subtract a whole multiple of 50 Hz and divide by the source frequency.
For E4 to B3 that is (246.94 − 200) / 329.63. Set pitch to −5 semitones.
Each new head starts four cycles behind where the previous head would be.
Pick a cycle count that keeps the read inside the stroke. Negate the speed
for reverse. This locks the fundamental and lets the metal above it beat.

**Lost and found.** On `lost`, recover each absent pitch from the latest
usable strike of the corresponding key. Flatten C# and F# where the earlier
tune needs the naturals. Here speed follows pitch, so the grain boundaries
disappear. On the way back, allow for the pickup and the read offset before
choosing the source. The `shoes` send on the backbeat reverses the clap
before the turn and takes a fresh one just after. See `procession` and
`shoes` in the generator. For comparison drop each bus to −120 dB after
its effects, keeping the dry strikes in place.

**The missing E · v6.** On `ivory`, take the E from the C# and E
the piano plays at beat 560.25. Isolate it with two bandpasses.
Read the strike twice forwards, then three times backwards. Ride
up the tail on the way out and ride it down on the way back.

Shift the pitch a little high, then mix in a copy shifted down
659.256 Hz. That puts it below zero: the higher the live E, the
lower its reflection. Move the two lines together to play the tune.
Their distance clocks the pulses. Add 1.2 Hz to that distance with
each step. Move each read by a few frames to bring the two lines
through the quiet part of the beat together.

Route the returning whistle through `porch`. Close it for the E
and move the felt to its side of the stairs. Leave the harps and
the three short spring notes in the gap.

**The second hammer · v7.** In two passages replace the sound of
`negative`, not its written chords. Split the dyads between `jack`
and `lever`. In `pressure`, estimate how fast the wire is coming
back towards each hammer from two decaying modes. The other key
contributes more when low partials coincide. Follow the release
as well as the strike. This is score memory, not audio feedback.

For a hard contact, bring up three struck wire courses under the
felt and let more of the top through. Close that filter before
the damper falls. The two hands meet on `spruce`: open strings
tuned to these keys, then a grand board at 0.013 mix. At 0.52
the board all but swallowed the attack in the first bench.

A left wall at 10.7 ms and a darker right one at 23.4 ms precede
a moving steel plate. Feed the plate harder before a repeat and
harder again on the way into a gap. Back off the damping and
lengthen the decay at the same time. Key the compressor from
the piano, after the plate in the return path. For comparison
change the sends on `spruce` to `{"shaft": "-13dB"}`. That puts
the new hands back in the previous hall.

**Before the hammer · v8.** Give the six low calls to `maple`.
Keep a sine core and two slightly stretched partials under a plucked
upright. A short bar mode marks the fingerboard. In `pulls`, take
the distance from the last stop and the tension left by the finger
into the first 56 ms of the next note. Carry less across strings.
Let a little bow pressure grow as the pluck runs out.

Feed each pull to a separate pair of sympathetic strings, tuned
to three times the bass frequency and just above it. Close the
input as the high tine arrives. Ride the return up as the input
closes. Move the pairs from alternate sides towards the middle.
On the last pair, hold the return up until the felt keys take it.

Keep the 8.4 and 23.5 ms reflections apart from the steel plate.
Compress the plate from the bass body. On calls two, four and six
open the return, lengthen the decay and ease off the damping.
The piano board keys the wire returns, not the plate.

**Six steps to the street · v9.** Trade the sine and saw ribbon for
a baritone sax. Narrow the bell to a spot just right of centre.
Let air through as the pressure eases. Bring the bite and growl
up together on the hard syllables. Throw the short notes from above
and drag the long ones into pitch from below. Hang just sharp for
a moment before releasing them flat.

Take the rumble off the close mic. Leave the front of each note
clear of the compressor. Push the middle through a small speaker
on the left: mono, high pass, driven tape, low pass and a faster
compressor. Ride its fader from the same breath that drives the reed.
Keep the low end on the clean path.

On the right is a concrete wall a third of a beat away. Throw the
ends of the groups at it by hand. Duck it from the close mic so the
wall answers after the breath. Put the speaker, slap and triplet
cuts into one short room with the bottom rolled out. Leave the dry
mic out of the room. The first space between calls has no strong slap.

Cut up the held B from the first group of three notes. In each
triplet take two cuts from near the attack, then a backwards one
from deeper in the note. Keep the speed tied to pitch and lift the
backwards reads. Move from side to side, stepping wider through
each run. No fresh tongue on those nine notes before the stop.

## 09 · The Negative of Rain · v8

**The radio · v5.** Tune two receivers to 96 Hz. Send the frozen piano
to one and the hanging gong to the other. On each use a Bode shifter
to subtract the difference between the string you want and 96 Hz.
Alternate the strings at the piano, the two strokes C#3 and B2 at the
gong. Use three band-passes in series at 96 Hz, Q 28. Before them
trim the piano by 68 dB and the gong by 61 dB to allow for their gain.

One stop now fits the whole tune. At 48 kHz, 250 samples are half a
cycle at 96 Hz. On the piano receiver put that delay half wet without
feedback as the gong strikes. Open it again before the next beat. Sum
the two receivers. Restore the four pitches with one more shifter.
Slide into the next one over the last 0.15 beat. Keep the metal of the
original strokes in the hall.

To check who plays what, remove the last shift: both players should
hover around 96 Hz. Add 8 Hz instead and the tune moves 8 Hz, not
a fixed musical interval. Bypass the stop and the two fight for the
same note on every third beat.

**Two shutters · v6.** Catch the second partial of each aramba
0.15 beat into its stroke. Hold the old C# at 250 Hz and the new B
at 253.12 Hz. Their sum swells 3.12 times a second, thirteen times
in a bar of five at 72. Add them again with the C# delayed by 2 ms,
half a cycle at 250 Hz. The new sum fills the gaps in the first.

Keep both sums out of the mix. Let the second open a gate on the C#
gong and a grain of the silver hiss. Let the first gate the B gong
and a grain of brush. With either gong missing both gates stay shut.
Take the delay out and the two sides strike together.

On each side shift the gong to the notes of its tune before the gate.
The two shifts leave the timing signals alone. Let the gates make
the attacks, even as both sides stay on B at the end. Pan them through
each other. Bring the hiss and brush up 4 dB as the hands cross and
pull them back for the six Bs. Take eight dry parts down 17 dB and
let their room play on.

**Lantern.** Send the gong to a high-pass at 65 Hz and two low-passes at
155 and 162 Hz. Capture the filtered strikes with rollscore, dry at zero.
Use the B2 at beat 120 for the bar at 125, then 126 for 130, 132 for 135 and 138 for 140.
The source steps by six while the read head steps by five. Tune by +5, +2,
0 and −3 semitones. Match the speed to the pitch ratio.

For the return, read from the far end of each cut at the negative speed.
Move it to the other side and end it as far before the barline as its first
attack came after the downbeat. A 0.46-beat gate leaves a gap at the fold.

**Lens.** Send the left vibraphone to a mono capture. At beat 240 read
the first 0.58 beats of the four pickups together, each at its own pan.
Read backwards into beats 241, 243, 245 and 247, swapping sides. Use 0.73
beats for the near pickup and 1.52 for the others. Give them a chamber
after the heads. The low piano supplies the attacks where the tape stops.

**Four stops · v4.** Keep the chord steady. Give each string a sine
and two quiet odd harmonics. Put four delays in series, feedback zero.
At 48 kHz the stops for E5 C#5 B4 G#4 are 2439, 1169, 2770 and 867 samples.
Each delay is close to an odd number of half cycles for one pitch and
near whole cycles for the other three. Half wet cancels the pitch and
its odd harmonics. Dry lets it through.

Close one stop and use the flute to fill the gap. The flute sounds
two octaves above its key. When it rests, open one stop and close
the other three. Lift that print by 6 dB. Move the switches while
the sound dips, then let the pitch bloom on its own side of the room.

For F#4 E4 B3 C#4 use 1751, 3131, 3789 and 2338 samples. Use the
2338-sample stop again on the bowed glass as it moves from C# to B.
Pull the glass out of the big hall for the change. Leave the first
mirror clear.

**One breath · v7.** The old sira played four attacks two octaves
above the keys. Keep that edge but put a silver flute under it. Give
both one running air column. Drop the sira layer two octaves, leaving
the keys at concert pitch. As the breath runs out, lean a little flat.
Let the last pressure in the tube shape the next onset. Ease the edge
forward as it dies away. Let the B through without the old 495 Hz lift.

Give the walls 9.8 and 27.3 ms. On the way into the plate, make a
second set of four stops for the flute. Half wet again, but this
time take three half cycles. At 48 kHz use 109, 130, 146 and 173
samples. The short delays leave room for the pitch to move. While
the player holds the note the plate gets the breath and loses the
fundamental. Open the stop just before release. Duck the plate from
the dry flute; ride the tail back up.

Record the player before the walls. Read back from 0.34 beats before
each change at normal speed in reverse. Place the four reads in half
the time, keeping their pitches. Fade them in from the opposite side
to the surviving string.

**The empty shoe · v8.** Replace the string pad with a bandoneon.
Two brass tongues behind a wooden grille, a little under five cents
apart. Let the button click when the pallet opens. Take a moment to
fill the chest. The short E has less wind behind it and the shutter
doesn't open as far. Ease the pressure back before
the finger lets go. Let the pitch sag as the wind runs out.

Keep the box in the middle. Put a spring tank to the left. Drive it
from the close mic and let the close mic hold the return down while
the note speaks. Send the last short button to the right through a
half-beat delay with no feedback. Send that thump to the spring too.
Keep the first two statements out of the delay.

At the two shutters, lift the close brush for two strokes. Pull its
sends to the hall and the loop down by the same amount. Let the hand
come forward without bringing the whole machine with it.

Run a mono feed from the bandoneon to a rotating speaker. Bring
the cabinet mics up with the speed switch. On the long E,
speed up into the first gap and brake as the bellows open again.
Let the drum take longer to settle than the horn. Bring the speaker
back up through the missing strokes, then pull it behind the band.

Leave the piano running into the granulator. Shut the fader after it
when the room needs to empty. Stopping the keys changes what is on
the tape at the other end of the song. Keep both E pedals
open for their written lengths: even a small early release costs
a whole accent at the end of the brush figure.

## 10 · The Sky in Every Window · v8

**Make the empty bars sing.** In the generator, `gallery` takes a clock,
pitch, side and grain. Send the bowed line to two buses. Delay five beats
on the left and six on the right, no feedback, fully wet. Shift the left
up a fifth in 74 ms grains, the right up an octave in 58 ms grains. Let each
brush the A4 F#4 E4 C#4 B3 strings, tuned to sound. A small amount of tape,
a high-pass after it, a short plate. Duck both returns from the dry bow.

Ride both sends together with `arches`. Let a little through at the first
crossing. Bring the far players up close in the blackout and again on the
roof. The long echoes run on into the next section when the send closes.
To test the room, set the two bus gains to zero. Don't mute the cello.

**Two panes · v3.** The five and six beat delays stay. Take two more
sends from the bow. Let a little of each of the notes inside the call
stand for a different note in the answer. In rollscore set pitch in
semitones and speed to (target Hz modulo 50) divided by source Hz. Each
20 ms the next grain starts in phase. Use the positive remainder. Going
backwards reverses the grain too. Give the held note the octave below.

Now split each mono return into two copies. Shift one up and the other
down 0.75 Hz on the west bus and 0.9 Hz on the east. Fold each side to
mono before panning. The two copies beat at twice the shift. In a bar of
6/4 at 108 that is five and six pulses. Set both shifts to zero to feel
what the detuning plays. Change the first B3 to C4 to unsettle the first
answer without touching the next.

**A low pulse on the roof · v4.** Send 10.5 dB more bow to the panes.
On the first answer add two cosines at five and six cycles per bar, with
the crests near the pulses in the room. Let that move the gain of a held
F#1 over 17 dB. When the drums return, let the kick carry six and the
bass five. Keep the two bells counting 36 dB down. Ride the pad down
after its chorus and the wire harp after its tape cuts. Keep both effects
running through the breaks so they come home in time.

**Five against six becomes a chord.** On `flight` and `lift` read the
same 4.4 ms of the kick, starting 6 ms after beat 491.5. Start the two
rolls at 1.5 and 1.8 Hz. Raise the rate exponentially. To set the time
of strike i in seconds from the start, use log(1 + i × k / r) / k,
where r is the starting rate and k is the change in rate divided by
the number of intervals. Allow 110 intervals on flight and 132 on lift.
Narrow the lows below 155 Hz in the master. Back off as the roll
crosses the bass E. At beat 501 hold the
rates at 91⅔ and 110 Hz. Take both up two semitones on the next note.
Mute the source kick to lose the chord too. To keep the chord without
the run up, set the gesture levels before beat 501 to zero.

**One rhythm between two instruments · v5.** Read 4.4 ms from the kick
at beat 490¼, starting 6 ms into the strike. Fire it 75 times at 49 Hz.
Repeat three beats later. Split the stream: keep the bottom in the
middle, take two narrow passes at the fifth harmonic on the left.
Move them to the sixth on the right when the G repeats.

On the facing side, take the E4 the two bells gave to the horn.
Pick out its fundamental before the tape heads. Put it 3 Hz above
the fifth partial of the roll, then 3.6 Hz above the sixth. Set the
advance by the same 50 Hz remainder as the panes. Move the read point
by a fraction of a cycle so the swells fall inside the bar. Cut either
line to lose the pulse. Double the detuning to hear ten then twelve.

Pull the kit back further for the six. Let the two quickening rolls
through on sends. Ease back into the full beat at 4:40 on two rides,
one for the bottom and another for the bells, harmony and tune.

**Silver.** Let the falling glass notes inhale together. Their bright
partial is about 2.02 times the root. Read 0.53 beat of each backwards
at the speed that takes that partial to D5. Move the start of each pass
so all five attacks end at beat 594. Leave the C# in front of the rush.

**Eleven on the keys · v6.** On `slats`, read the five felt
keys as a single sound. Start a tenth of a beat into the stack.
Take about 145 ms, play it at twice the speed and start another
copy halfway through. At 27.56 reads per second the keys line up
near multiples 32, 27, 24, 20 and 18 of that frequency.

Use two moving bandpasses in series as the player. Start above
the A, touch each pitch and linger for a fifth of a step before
moving on. Change direction below the B. Carry on past the A
on the way up. Lift the last step to catch the low B's second
partial at 36. Cut the loop before the horn's pickup. No hall
on this return.

**The keyhole · v7.** Use the same Tiv korough that takes the middle
E4. The dry model has an attack bend, regular vibrato and a breath edge,
but on a held note the relative strengths of its harmonics barely move.
Keep the patch's starting values. Modulate from there, not from zero.
The opening of the horn changes its flare and where the bore rings.

In `valve`, a pressure rise makes the jet noisy before the cup opens.
Delay the lip behind it. Ease back, push a second time, let the tone
go dark as the player runs out of air. On four meetings pass the same
pressure through a slower response to the bow position. Leave the
lead's filter on the old light curve.

In `aperture`, spread the bells and cut around 1.22 kHz as they part.
Pull the horn out of the atrium. Two reflections arrive at 12.5 and
23.4 ms. Feed the lip and bow to a plate. Duck it from the horn and
ride it up when the player lets go. Against that continuous tail put
a hard-edged answer: five reverse cuts against six forward, read from
the E itself. The first two start together, close to the middle. The
last two land wide apart. Stop the cuts before the next bar.

Keep the last reverse read on the note. Start it 0.38 beats into E4.
Every 20 ms bring the next grain in a whole number of E cycles behind
the running head along its path. Let the lip bend across the join.

**Leave a light · v8.** Take the Juno off the horizon. Give its place
to a low singer with a long vocal tract. Start below pitch, reach
past it and leave a little flat. Give the long vowels time to catch
a drifting vibrato. On a push take air out of the sound and move
from speech towards singing. Back away from the mic on the word on
as the band drops out.

Keep the singer in the middle. Take the rumble out before the
compressor. Let the end of the line bounce across the landing at
three sixteenths. Open the send on the last vowel, not the whole
phrase. Duck the landing and the dark plate from the close mic.
Feed the echo into the plate too.

Turn a vowel into two instruments. Catch the front of light on one
reel and the back on another. Run them at the speed of the notes
they're meant to sing. Reverse one to put the change in mouth shape
at the other end. Give the backwards heads a little more level.
Move the fragments apart over each bar. Put the tape colour after
the cuts. Send both reels to the same plate. Take shorter pieces
of tape in the second bar of the blackout. Spread them wider while
they're short. Bring the two sides back in as they lengthen again.

Catch the long D in the middle of the vowel, after the band has gone.
Alternate reels. Bring each fragment closer to the middle than the
one before. Leave the last one long enough to lead back to the voice.
