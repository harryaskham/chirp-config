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
