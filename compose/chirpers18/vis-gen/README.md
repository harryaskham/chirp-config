# Swifts at the Lights · Inside Lane · study 01

This is a shot experiment against an **in-progress** recording, not a change to
the record. Read [the shot book](treatment.md) for the arc across the ten songs.
The original seven gouache-style plates and body/wing textures in art/ are inputs,
not prompts to run at draw time. Generated with Gemini 3.1 Flash Image; process.json
preserves the art direction and references. The pinned actual pixels, not regeneration
from a stochastic model, are the source of truth. The motion, deformations,
refracted second world, relighting, iris trails and camera are local software.

## Rebuild this excerpt

Use the exact v8 song from git 121520e748f8b5094a069e267163987a76f1a34b
(songs/chirpers18-t1.yaml) and the author's matching d2-0.wav on the seed-zero
master bus. See flight.py for required SHA-256s. Do not use a later live checkout
or a trimmed web preview. There is no song generation here. On a machine with
g++, Python 3.12+, Pillow, NumPy and FFmpeg incl libx264:

```
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
g++ -O3 -std=c++17 -Wall -Wextra -ffp-contract=off flight.cpp -o flight
SWIFTS_SCORE="$score" python3 test_flight.py
python3 flight.py "$score" "$wav" outside --frames 46 119 201 307 394
python3 flight.py "$score" "$wav" first.mp4
python3 check.py first.mp4 "$wav"
```

Use only an approved, guarded render window on a live music machine.
All outputs are new files. No internet, GPU, audio plugin, simulation warm-up
or display is needed. check.py decodes the entire export, checks both channels
against the live samples, and makes an annotated contact sheet *outside* the movie.
For cause-and-effect review, repeat a chosen picture with e.g. `--mute iris`
in a fresh directory. This option withholds only that visual control.

## What changes the image

* Read each chair's decimal durations as rational beat offsets, including its
  rests, microtiming and velocities. Extract [48,96) quarter notes at 128 bpm,
  with history into the scene. That's [1080000,2160000) stereo frames at 48 kHz,
  mapped to 540 pictures at 24 fps. Keep the extract at source gain; only encode
  AAC when making the MP4. The frame counter and the audio never steer each other.
* Wrist drives the root of the wing; the tip and rear edge flex behind it and
  lose energy on the glide. Light travels through the small windows. Intake's
  breath pitches the whole bird. Iris is a **separate** lower-octave part, often
  starting on release of a pluck. It moves the second bird out of registration.
  Thread opens the space underneath the signal. Under moves water; Step and
  the faster voices leave smaller delayed rings and flakes.
* Valve opens the kitchen on a close view of the moving plumage.
  The terrace tracking view, glass-level pursuit and high flight are different
  cameras. The close view uses three articulated meshes. Switch to the dorsal
  rig on the cut. Lights and reflection are computed again for every exposure.
  The film is clean: no titles, lyric overlays or burnt-in marks.
* On a song revision, check the composer’s handoffs again before changing pins.
  Read the bar window, role names and turn in test_flight.py together. This study
  assumes a constant tempo, 4/4 and the opening chair vocabulary. New meters or
  a change of score syntax require a new timing map. Do not move old shots in
  seconds or blindly accept an unverified master.

## Two cameras inside the feather, then the warm seat

Run from a fresh private copy of this directory (never render in the shared
song checkout). The two kitchen presets apply the original textual lighting
and lens overrides to upstairs.py; preserve its spelling for this study.
Use Blender 5.2.2 LTS, Cycles CPU and OIDN. Each pass writes a PNG plus
projected anchors. Render at these exact dimensions; the hand-painted
mattes depend on them. No music is needed to develop the shots.

```
set -eo pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shot() { blender -b --factory-startup -t 1 --python-exit-code 1 -P "$1.py" -- "$2.png" "$3" 1024; }
shot velvet velvet 15
shot saucer cup 12
shot biscuit bay 13
encode() {
    python3 -B "$1.py" $(seq 0 "$2") | ffmpeg -nostdin -n -v error -threads 1 -filter_threads 1 \
        -f rawvideo -pix_fmt rgb24 -video_size 1024x576 -framerate 24 -i - \
        -c:v libx264 -threads:v 1 -preset veryfast -crf 14 -pix_fmt yuv420p -movflags +faststart "$3.mp4"
}
encode gate 359 crossing
encode sleeper 205 sleeper
```

* Threshold, Inside Lane v8. turn.json contains onset relative to beat
  160, duration in beats, velocity and pitch initial. gate.py starts eight
  beats earlier. hush.py projects the chasing, advects the steam and reads
  the thumb for surface ripples. At picture 270 cut to the second lens.
  sync.py takes precisely [3420000,4140000) from the verified 48 kHz
  source on stdin as signed 16-bit stereo LE, for private sync review.
  It checks picture packets, priming, duration and channel lag.
* One Stop Short v8, silent timing study. trace.json is a frozen control
  strip from songs/chirpers18-t2.yaml at 4499ac4db850e17522e7e1cffb001ed4192698c0.
  Each entry: onset in 96ths of a beat relative to beat 128, duration in
  ticks, velocity and pitch. 112 bpm; pass 9 occupies [128,144). 206 frame
  starts fall inside. For a continuous cut carry the fraction forward.
  The felt notes part the fibres; the little ring marks rise on film.
  On the answer, draught develops the two prints. Revisit from the score
  on revision; neither the film nor the control files are an album lock.

## Sounding · 03 Night Bus Window · v7

Six bars in five at 100 bpm, score beats [140,170), 1:24–1:42. Revisit the
arrangement on revisions: the wheel falls out six seconds in, but it takes
another two bars to hear the tunnel close. The reflected street rolls over
inside each water cap. In the one that stays, light crosses from the street
to the upper windows of four houses on the swimmer's back. The shoulder,
flukes and flipper move at different phases. tide.jpg is an original cutout;
art/tide.json records the image model and prompt, not a build dependency.

Frozen input passing.json: onset and duration in 400ths of a beat, velocity,
pitch. Includes pre-roll from beat 130 of songs/chirpers18-t3.yaml at
6d8946a01, SHA-256 a579ad3e90107a614d50ad0be11e2633aea03259ccee1d4a75597084283406d4.
In a private working copy, one thread, no display or music required:

```
set -eo pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
g++ -std=c++17 -O3 -ffp-contract=off -Wall -Wextra -Werror -o sounding sounding.cpp
python3 -B pour.py | ./sounding $(seq 0 431) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 24 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart sounding.mp4
python3 -B verify_sea.py
```

The check decodes 432 pictures, compares 17 seeks to adjacent frames, and
withholds note lanes individually. The upper part at picture 180 is a
negative control: the swimmer is still hidden. sync03.py is a separate
private check only: pipe exactly frames [4032000,4896000) of approved seed
zero in 48 kHz stereo s16le. It checks the excerpt digest before muxing,
then compares AVC packets, AAC priming and decoded offsets in both channels.

## The Thread · 04 The Long Way Round · v7

From 7abe93ab1 (score SHA-256 31671d3c01a22674a5af5ca930edfb39ca89a3c1b546828b93b6795ad70dd1f0),
quarter notes [256,304) at 168 bpm. breaths.json stores per-chair rows
[onset relative to 256 in 96ths, pitch, length in 96ths, velocity]. The
thumb is still here. Each of seven rim notes ends at the exact onset of
the matching pitch in round. At tick 3844 the high E is taken in reverse:
the rubbed note ends on the next flute attack at tick 4145. arco.py checks
these gates before rendering. The free thread loops once per transfer.

In a fresh private directory with the CPU settings above:

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P needle.py -- duet.png 15 1152 0
blender -b --factory-startup -t 1 --python-exit-code 1 -P needle.py -- pipes.png 6 864 1
python3 -B arco.py $(seq 0 479) | ffmpeg -nostdin -n -v error -threads 1 \
    -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 -framerate 28 \
    -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 14 -pix_fmt yuv420p \
    -movflags +faststart join.mp4
```

At 28 fps each quarter is ten pictures. Private check sync04.py expects
[4388571,5211429) stereo sample frames on stdin (same format as above).
Round both absolute boundaries, not the duration. The 822858-frame excerpt
outlasts 480 pictures by 6/7 of one sample. Keep it intact; the MP4 movie
timescale is 336000 so neither track has to round to milliseconds.

## Winter Garden · 05 Towpath · v7

Beats [360,408) at 132 bpm, score SHA-256
558a2f0f837a19c32a858832830bccb1fe1a820cf1f95cf1304a58b9c97e3df9.
reach.json is in beats relative to 360, including the lead-in. After the low
D ends, the bow takes it up an octave 0.005 beat later. Separate the keel
from its reflection there. The two stone notes have their own water rings.
Keep the plate art/meres.jpg as supplied; meres.json records its origin.

Run from a clean copy, with the same CPU and thread limits:

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P wick.py -- garden.png 13 1536
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o mooring mooring.cpp
python3 -B moor.py | ./mooring $(seq 0 719) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 33 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 16 \
    -pix_fmt yuv420p -movflags +faststart winter.mp4
python3 -B verify_flood.py
```

The motion check uses reduced pictures; compare luma at full size for the
21 alignment probes so subpixel boat travel survives resampling. sync05.py
takes only the private stereo seed-zero interval [7854545,8901818) on stdin;
the movie clock is 528000 and the sound runs 3/11 of a sample past picture.

## White Gap · 06 Double Yellow · v7

Beats [168,216) at 124 bpm from ebb31f337, score SHA-256
f374478647894799c1bf75532ad3291fed460b3d2ff56d1d138d0585d64a3816.
copies.json gives onset relative to 168 in ticks of 1/96 beat, pitch,
duration in ticks and velocity. Two eight-beat turns belong to the echoes.
The overhead camera takes the next four beats too, then returns to the
presser before low A flat at tick 3537. The asphalt comes from macadam.py
(NumPy, SciPy and Pillow); use frozen art/gilt.jpg for the embroidery.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P treadle.py -- shuttle.png 9 1152
g++ -std=c++17 -O3 -Wall -Wextra -ffp-contract=off -o carbon carbon.cpp
python3 -B macadam.py | ./carbon $(seq 0 719) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 31 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 17 \
    -pix_fmt yuv420p -movflags +faststart stitches.mp4
python3 -B verify_stitches.py
```

Check the two edits at frames 240 and 540. For the negative control, removing
chips should not change the overhead view. Private sync06.py expects stereo
[3901935,5016774) at 48 kHz; do not include the master’s silent tail.

## Landings · 07 Under the Flyover · v7

Beats [156,204) at 136 bpm from d33578f5f, score SHA-256
d75eb60fbcafd79300e70e855d7581f98d910fcf9b6b737ef20009c4c12bb3b1.
landings.json is beat-relative to 156. At 77.436397 s the organ catches
F4 for 75 ms, then the wood takes the same pitch without a new gap.
The room behind the third step is art/upstairs.jpg from Inside Lane.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P gallery.py -- land.png 9 1200
blender -b --factory-startup -t 1 --python-exit-code 1 -P gallery.py -- passage.png 8 1152 1
g++ -std=c++17 -O3 -Wall -Wextra -ffp-contract=off -o egret egret.cpp
python3 -B locks.py | ./egret $(seq 0 719) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 34 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 16 \
    -pix_fmt yuv420p -movflags +faststart underpass.mp4
python3 -B verify_landings.py
```

The contact test preserves the positions of the twenty footfalls while
withholding their force. sync07.py takes only [3303529,4320000) frames
of the private 48 kHz stereo master. The MP4 clock is 816000.

## Escapement · 08 Loose Change · v7

Beats [240,272) at 96 bpm, 186328d80, score SHA-256
487cc4e77bec6e465f9560a590f1ac565d6774a37a7610e993eb3b3b3a3f4f50.
The last answer alternates node and brass at ticks 2156, 2228, 2300,
2372 and 2444 of change.json. Five hammers send five beads up to the
same image. The upright is two separate passes, strings and action.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P celeste.py -- unison.png 8 1152
blender -b --factory-startup -t 1 --python-exit-code 1 -P celeste.py -- felts.png 10 1152 1
g++ -std=c++17 -O3 -Wall -Wextra -ffp-contract=off -o beads beads.cpp
python3 -B node.py | ./beads $(seq 0 639) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 32 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart escapement.mp4
python3 -B verify_action.py
```

sync08.py takes private 48 kHz stereo [7200000,8160000) as s16le on stdin.
The video and audio tracks should both measure exactly twenty seconds.

## Pendulum · 09 Last Light on the Estate · v7

Beats [216,272) at 118 bpm, 93d09175d, score SHA-256
47119cfa6a84963e956e8fb1e23d4c3acf1d4943f31bace75bd54f8945d3714f.
The 18 changes of load are timed by lift in pendulum.json. Cutaway and
counterweight share a cable. Stay holds G3 as Amber lands on A3; the cat
wakes. The kitchen on the television is sampled from the same atlas.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P estate.py -- flats.png 5 1248
g++ -std=c++17 -O3 -Wall -Wextra -ffp-contract=off -o suspension suspension.cpp
python3 -B atlas.py | ./suspension $(seq 0 839) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 59/2 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart pendulum.mp4
python3 -B verify_lift.py
```

sync09.py takes [5271864,6638644) private stereo frames at 48 kHz.
These independently rounded boundaries include the G4 change of material.
Keep the unmodified transparent flats.png for Green Again.

## After You · 10 Green Again · v7

Beats [336,384) at 108 bpm, 7a0af2e59, score SHA-256
3868e2240b89610895f0744d608953b2ebee1fc4508d192df9fa36e191edff98.
Use flats.png from Pendulum and the original street, terrace and flight
textures from Inside Lane. Print returns the four rooms; the last two
Wire notes change the lights, then Print A4 opens the other window.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P crossroads.py -- green.png 10 560
g++ -std=c++17 -O3 -Wall -Wextra -ffp-contract=off -o again again.cpp
python3 -B zebra.py | ./again $(seq 0 719) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1280x720 \
    -framerate 27 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart after-you.mp4
python3 -B verify_green.py
```

The camera stops with the percussion. Check changes inside the lamp and
window during that hold. sync10.py takes [8960000,10240000) private stereo
frames at 48 kHz, excluding 26178 silent pad frames.

## Same E · 01 Inside Lane → 02 One Stop Short · both v9

Keep the last Wrist E5 and the opening Felt E5 1.400390625 seconds apart
(release to attack). The cup becomes the bell at frame 420. Use cup.png,
bay.png and art/lights.jpg from the first two studies. Scores 9a22e6f87
and 2eb250e5f; echoes.json uses billionths of a beat on 01, 96 ticks per
beat on 02. The zero in each score strip is the join, not the first frame.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P farebox.py -- toll.png 8 1536
blender -b --factory-startup -t 1 --python-exit-code 1 -P farebox.py -- piston.png 8 1536 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P saloon.py -- toy.png 8 704
g++ -std=c++17 -O3 -Wall -Wextra -ffp-contract=off -o knell knell.cpp
python3 -B same.py | ./knell $(seq 0 779) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 28 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart one-ring.mp4
python3 -B verify_rim.py
```

sync_e.py takes private stereo s16le 48 kHz frames 01 [8280000,9000000)
then 02 [0,617143) on stdin. Keep the silent interval, no crossfade.

## Beneath · 02 One Stop Short v9 → 03 Night Bus Window v8

Match the opening of the key to the upper deck porthole as Left releases
A2 to Breath. The pictures switch at frame 360. The scores are 2eb250e5f
and f35db9971. submerge.json counts from the join: 96 ticks per beat
before, 10,000,000 per beat after. Retain lookout.png for the carousel.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P ward.py -- ward.png 7 1408
blender -b --factory-startup -t 1 --python-exit-code 1 -P nautilus.py -- lookout.png 8 1152
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o diving diving.cpp
python3 -B keel.py | ./diving $(seq 0 779) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 28 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart beneath.mp4
python3 -B verify_bow.py
```

sync23.py takes private stereo s16le 48 kHz frames 02 [8845714,9462857)
then 03 [0,720000). Exclude 3539 frames of file padding, not the rest
between notes. Picture boundary and audio join differ by 1/7 sample.

## The Borrowed Fair · 03 Night Bus Window → 04 The Long Way Round · v8

From Breath F#3 release to Glass F#5 attack is 724.5 ms. The first Catch
F#4 answers after 725.446 ms. The pole arrives before the pier. Keep the
turntable still until the low G enters on the second phrase. Use the
original mirror and tide plates, deepstreet.jpg, lookout.png (Beneath)
and garden.png (Winter Garden). Scores f35db9971 / d21032644.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P gallopers.py -- whorl.png 7 1248
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o waltzer waltzer.cpp
python3 -B froth.py | ./waltzer $(seq 0 899) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 28 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart gallop.mp4
python3 -B verify_pier.py
```

Private input to sync34.py: 03 d2 [9072000,9792000), 04 d3 [0,822857)
stereo s16le 48 kHz. Join 720000 / frame 420. Keep the original strict
assertion and JSON: 151/152 lag zero, first 9600 samples left +1 (zero-lag
correlation .998934). compare34.py reads identical PCM against that mux.
Fixed support [1,9600): left +1 by .0000247688, right zero by .0000112505,
joint +1 by .0000068801. Starting instead at 1024 or 2048, or extending
[4,24000), [4,48000), [4,96000), left/right/joint all peak at zero.
Join [700000,736000) and full [4,1542853) also all zero, combined .9999955563
and .9999684921. Localized onset discrepancy; do not shift the track.

## The Locksmith · 04 The Long Way Round → 05 Towpath · v8

Round releases its last C4. The enamel bird holds the unresolved thread for
1.885639 s until Kite picks up C4. Follow its shadow out along the aqueduct.
The mechanism and coverts have separate hinges. From d21032644 and 6c5a8f90b.
Reuse duet.png and pipes.png (The Thread) and garden.png (Winter Garden).

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P halcyon.py -- fisher.png 8 1280
blender -b --factory-startup -t 1 --python-exit-code 1 -P halcyon.py -- coverts.png 8 1280 1
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o ratchet ratchet.cpp
python3 -B spool.py | ./ratchet $(seq 0 1214) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 33 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart locksmith.mp4
python3 -B verify_pin.py
```

Private sync45.py input: 04 d3 [9154286,9874286), 05 d1 [0,1047273)
stereo s16le 48 kHz. No ramp. Frame 495 is sample 720000 on both clocks.
100 picture probes, 172 audio offsets and 21 fixed-support checks peak at zero.

## The Lamplighter · 05 Towpath v8 · beats [144,216)

Follow the tick as it changes instruments. Four Pawl plucks work the wing
hinges among the cogs. After the chain stops there are two more over the
canal. Watch the reflection before the upstairs window. From 6c5a8f90b.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P lamina.py -- luna.png 8 1152
blender -b --factory-startup -t 1 --python-exit-code 1 -P lamina.py -- cog.png 6 800 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P lamina.py -- varnish.png 5 1216 2
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o lucent lucent.cpp
python3 -B pinion.py | ./lucent $(seq 0 1079) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 33 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart spindle.mp4
python3 -B verify_luna.py
```

Private sync_tick.py input: 05 d1 [3141818,4712727) stereo s16le 48 kHz.
Pawl attacks at relative samples 186764, 448582, 710400, 972218, 1070455,
1332273. 117 picture probes, 146 audio offsets and 36 fixed-support checks
all peak at zero. The 14 score controls are tested independently.

## Paper Tide · 05 Towpath → 06 Double Yellow · v8

The last low B flat reappears one octave up, spelt A sharp. The camera
backs out of the canal to find a puddle. The paper map turns inside out
on the first Paper clap, leaving its window in the fox's chest. Follow the
creases through the tail and legs; the steps are not a constant-rate cycle.
Scores 6c5a8f90b and aa765b5ba. Negative beats at 132, positive at 124.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P sycamore.py -- autumn.png 7 720
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o reynard reynard.cpp
python3 -B keelson.py | ./reynard $(seq 0 1184) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 31 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart gully.mp4
python3 -B verify_pleats.py
```

Private sync56.py input: 05 d1 [8705455,9425455), 06 d3 [0,1114839)
stereo s16le 48 kHz. Frame 465 is sample 720000. 134 picture probes,
176 audio offsets and 21 fixed-support checks peak at zero. All 22 score
controls change their own test frame. Lip is tested after the ear opens.

## Counterstep · 06 Double Yellow → 07 Under the Flyover · v8

Beam's last five notes pick out the thread at the roadside. G sharp becomes
A flat in three octaves. Each of the fifteen Sole attacks tips an organ key
under a paper paw. Watch the water: the fox's reflection walks on heron legs.
Scores aa765b5ba and daae94981. Negative beats at 124, positive at 136.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P abutment.py -- rose.png 6 944
blender -b --factory-startup -t 1 --python-exit-code 1 -P abutment.py -- raft.png 6 592 1
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o counterstep counterstep.cpp
python3 -B wetfoot.py | ./counterstep $(seq 0 1229) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 34 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart stepping.mp4
python3 -B verify_sole.py
```

Private sync67.py input: 06 d3 [8941935,9661935) excluding 1815 frames
of padding, 07 d2 [0,1016471), stereo s16le 48 kHz. Frame 510 is sample
720000. All 137 picture comparisons, 176 audio offsets and 33 fixed-support
checks peak at zero. All 21 score controls change their own test frame.

## The Penny Moon · 07 Under the Flyover → 08 Loose Change · v8

The low E flat becomes D sharp. Follow the coin through the brass letter
plate and out over the snow. Its reeded edge runs on three piano strings.
The relief shows a swift above nine houses. Keep passage.png from Landings.
Scores daae94981 and 609740d56. Negative beats at 136, positive at 96.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P obverse.py -- farthing.png 8 864 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P obverse.py -- brasswork.png 7 1344
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o moonrise moonrise.cpp
python3 -B struck.py | ./moonrise $(seq 0 1119) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 32 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart branches.mp4
python3 -B verify_toll.py
```

Private sync_moon.py input: 07 d2 [9105882,9825882), 08 d2 [0,960000),
stereo s16le 48 kHz. Frame 480 is sample 720000. All 117 picture comparisons,
170 audio offsets and 33 fixed-support checks peak at zero. The 22 score
controls each change their own test frame, including Pedal in the water.

## Night Watch · 08 Loose Change → 09 Last Light on the Estate · v8

Wool hands G3 to Amber. The coin on the piano strings becomes a bell
on a cat's collar. Follow the first kick into the first footfall, then
the reflection of the flats in her eye. Keep farthing.png from The Penny
Moon and flats.png and art/roofline.jpg from Pendulum.
Scores 609740d56 and 3c92193ed. Negative beats at 96, positive at 118.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P nightwatch.py -- coping.png 5 1136
blender -b --factory-startup -t 1 --python-exit-code 1 -P nightwatch.py -- pots.png 6 1136 1
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o malkin malkin.cpp
python3 -B fur.py | ./malkin $(seq 0 1191) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 59/2 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart snowbell.mp4
python3 -B verify_fur.py
```

Private sync89.py input: 08 d2 [8832000,9600000), 09 d2 [0,1171525),
stereo s16le 48 kHz. Frame 472 is sample 768000. All 139 picture checks,
184 audio offsets and 33 fixed-support comparisons peak at zero.
Removing each of the 26 controls changes its own test frame.

## Morning Lift · 09 Last Light on the Estate → 10 Green Again · v8

Amber D4 becomes Wind D4. Print D5 releases the kettle and the kitchen
wall falls away to reveal six flying rooms. Keep flats.png from Pendulum
and art/ember.jpg and art/sickle.png from Inside Lane. Scores 3c92193ed
and ae92dc3aa. Negative beats at 118, positive at 108.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P damask.py -- whistle.png 10 1216
blender -b --factory-startup -t 1 --python-exit-code 1 -P damask.py -- crate.png 7 1152 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P damask.py -- jacquard.png 6 912 2
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o orbiter orbiter.cpp
python3 -B morning.py | ./orbiter $(seq 0 1151) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 27 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart kettles.mp4
python3 -B verify_whistle.py
```

Private sync_lift.py input: 09 d2 [8604203,9372203), 10 d2 [0,1280000),
stereo s16le 48 kHz. Frame 432 is sample 768000. All 137 picture checks,
192 audio offsets and 33 fixed-support comparisons peak at zero.
Removing each of the 20 controls changes its own test frame.

## The Lending Library · 01 Inside Lane · v10, beats 0–96

The A3 leaves Thumb for Long; a swift pulls a whole library out of
the sound box. Keep the original Inside Lane study separately. This
pass uses score a57e3e5df, flight.cpp and the same seven artworks.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P lending.py -- indexroom.png 7 1152 0
blender -b --factory-startup -t 1 --python-exit-code 1 -P lending.py -- soundboard.png 6 1536 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P lending.py -- nacre.png 7 1352 2
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o vellum vellum.cpp
for i in 0 540; do
    python3 -B loans.py | ./vellum $(seq "$i" "$((i+539))") | ffmpeg -nostdin -n -v error \
        -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1280x720 \
        -framerate 24 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
        -pix_fmt yuv420p -movflags +faststart volume-$i.mp4
done
printf 'file %s/volume-0.mp4\nfile %s/volume-540.mp4\n' "$PWD" "$PWD" | \
    ffmpeg -nostdin -n -v error -threads 1 -protocol_whitelist pipe,file -safe 0 \
    -f concat -i /dev/stdin -map 0:v -c:v copy -movflags +faststart library.mp4
python3 -B verify_loans.py
```

Private sync_loans.py input: 01 d1 [0,2160000), stereo s16le 48 kHz.
All 187 picture checks, 224 audio offsets and 57 fixed comparisons
peak at zero. Removing each of the 15 controls changes its test frame.

## The Conductors · 02 One Stop Short · v10, beats 56–128

Ring to Draught, twice A3 to A4 then twice B3 to B4. Last exchange
only 81 ticks. Use toy.png from Same E and score 1023eb3af.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P conductors.py -- cast.png 6 1152 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P conductors.py -- carriage.png 7 1376 0
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o matin matin.cpp
python3 -B cuebox.py | ./matin $(seq 0 1079) | ffmpeg -nostdin -n -v error \
    -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
    -framerate 28 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
    -pix_fmt yuv420p -movflags +faststart platform-dance.mp4
python3 -B verify_grip.py
```

Private sync_cast.py input: 02 d2 [1440000,3291429), stereo s16le
48 kHz. All 140 picture checks, 182 audio offsets and 30 fixed
comparisons peak at zero. All 19 controls change their test frames.

## Southern Deep · 03 Night Bus Window · v9, beats 140–230

The first 18 seconds revisit Sounding with the new score at 6b78519c7.
Use sounding.cpp and its original artwork. Each Wiper B3 hands its
note to Rail: at relative ticks 13229 and 17229 (400 per beat) a
track and then a carriage appear. Wheel takes us through the glass.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P terminus.py -- railway.png 7 1152 0
blender -b --factory-startup -t 1 --python-exit-code 1 -P terminus.py -- manifold.png 6 1216 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P terminus.py -- fanlight.png 6 1248 2
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o subway subway.cpp
for k in 0 432 864; do
    python3 -B gradient.py | ./subway $(seq "$k" "$((k+431))") | ffmpeg -nostdin -n -v error \
        -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
        -framerate 24 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
        -pix_fmt yuv420p -movflags +faststart tunnel-$k.mp4
done
printf 'file %s/tunnel-0.mp4\nfile %s/tunnel-432.mp4\nfile %s/tunnel-864.mp4\n' \
    "$PWD" "$PWD" "$PWD" | ffmpeg -nostdin -n -v error -threads 1 -protocol_whitelist pipe,file \
    -safe 0 -f concat -i /dev/stdin -map 0:v -c:v copy -movflags +faststart onward.mp4
python3 -B verify_turn.py
```

Private sync_deep.py input: 03 d1 [4032000,6624000), stereo s16le
48 kHz. All 152 picture checks, 280 audio offsets and 48 fixed
comparisons peak at zero. All 14 controls change their test frames.

## The Tide Watch · 04 The Long Way Round · v9, beats 416–544

Glass hands E5 to Print twice, at relative samples 122678 and 945535.
The koi turn at the two four-note answers; Print gives F#5 to Round
an octave below at 1886428 and 2146250. Use duet.png and pipes.png
from The Thread. Score 73c0354bb, 96 ticks per beat.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P cloisonne.py -- pendant.png 8 1152 0
blender -b --factory-startup -t 1 --python-exit-code 1 -P cloisonne.py -- saffron.png 7 960 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P cloisonne.py -- ivory.png 7 960 2
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o clepsydra clepsydra.cpp
for k in 0 644; do
    end=643; if [ "$k" = 644 ]; then end=1279; fi
    python3 -B turnover.py | ./clepsydra $(seq "$k" "$end") | ffmpeg -nostdin -n -v error \
        -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
        -framerate 28 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
        -pix_fmt yuv420p -movflags +faststart balance-$k.mp4
done
printf 'file %s/balance-0.mp4\nfile %s/balance-644.mp4\n' "$PWD" "$PWD" | \
    ffmpeg -nostdin -n -v error -threads 1 -protocol_whitelist pipe,file \
    -safe 0 -f concat -i /dev/stdin -map 0:v -c:v copy -movflags +faststart hours.mp4
python3 -B verify_bezel.py
```

Private sync_tide.py input: 04 d2 [7131429,9325714), stereo s16le
48 kHz. All 147 picture checks, 262 audio offsets and 75 fixed
comparisons peak at zero. All 18 controls change their test frames.

## The Harpist · 05 Towpath · v9, beats 96–228

The spider passes D4 from Post to Wake to Kite at relative samples
371564 → 381982. The moth takes the bow and holds it longer the next
time, 1451564 → 1467710. The last flute D4 runs from 2788037 to 2852455.
Use lucent.cpp, cog.png, luna.png and art/rushes.png from The Lamplighter,
and art/silverbirch.png from The Tide Watch. Score 1fe077182, 10⁶ ticks per beat.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P orchid.py -- chenille.png 9 1024 0
blender -b --factory-startup -t 1 --python-exit-code 1 -P orchid.py -- resonator.png 7 1280 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P orchid.py -- maybells.png 6 1104 2
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o harpist harpist.cpp
for k in 0 660 1320; do
    python3 -B riverbank.py | ./harpist $(seq "$k" "$((k+659))") | ffmpeg -nostdin -n -v error \
        -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
        -framerate 33 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
        -pix_fmt yuv420p -movflags +faststart song-$k.mp4
done
printf 'file %s/song-0.mp4\nfile %s/song-660.mp4\nfile %s/song-1320.mp4\n' "$PWD" "$PWD" "$PWD" | \
    ffmpeg -nostdin -n -v error -threads 1 -protocol_whitelist pipe,file \
    -safe 0 -f concat -i /dev/stdin -map 0:v -c:v copy -movflags +faststart recital.mp4
python3 -B verify_strand.py
```

Private sync_harp.py input: 05 d1 [2094545,4974545), stereo s16le
48 kHz. All 149 picture checks, 316 audio offsets and 72 fixed
comparisons peak at zero. All 14 controls change their test frames.

## The Night Post · 06 Double Yellow · v9, beats 160–256

The fox rides a postal bicycle. Its envelope falls an octave on the
C5 to C4 handovers at 95.8165 and 103.5585 seconds; Crease lets
the reflection set off on a different route. Score 48b554301, 96 ticks
per beat. Use counterstep.cpp from Counterstep for the folded-paper rig.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P lightpost.py -- scarlet.png 8 1504 0
blender -b --factory-startup -t 1 --python-exit-code 1 -P lightpost.py -- spokes.png 6 640 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P lightpost.py -- seal.png 7 544 2
blender -b --factory-startup -t 1 --python-exit-code 1 -P lightpost.py -- gaslight.png 6 544 3
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o dispatch dispatch.cpp
for k in 0 496 992; do
    end=$((k+495))
    if [ "$end" -gt 1439 ]; then end=1439; fi
    python3 -B pouches.py | ./dispatch $(seq "$k" "$end") | ffmpeg -nostdin -n -v error \
        -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
        -framerate 31 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
        -pix_fmt yuv420p -movflags +faststart letters-$k.mp4
done
printf 'file %s/letters-0.mp4\nfile %s/letters-496.mp4\nfile %s/letters-992.mp4\n' "$PWD" "$PWD" "$PWD" | \
    ffmpeg -nostdin -n -v error -threads 1 -protocol_whitelist pipe,file \
    -safe 0 -f concat -i /dev/stdin -map 0:v -c:v copy -movflags +faststart overnight.mp4
python3 -B verify_route.py
```

Private sync_rounds.py input: 06 d3 [3716129,5945806), stereo s16le
48 kHz. All 160 picture checks, 246 audio offsets and 60 fixed
comparisons peak at zero. All 15 controls change their test frames.

## The Four Locks · 07 Under the Flyover · v9, beats 144–336

On four C4 handovers from Latch to Tread the gates open, quicker each
time: six, four, three, then two sixteenths. Tread gives D♭4 back at
sample 3177944 and the cottage unfolds. Use seal.png from The Night Post
and autumn.png from Paper Tide. Score 22941e243, 10⁸ ticks per beat.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P keeper.py -- heartwood.png 7 848 0
blender -b --factory-startup -t 1 --python-exit-code 1 -P keeper.py -- diapason.png 6 480 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P keeper.py -- fen.png 8 1216 2
blender -b --factory-startup -t 1 --python-exit-code 1 -P keeper.py -- primaries.png 7 1024 3
blender -b --factory-startup -t 1 --python-exit-code 1 -P keeper.py -- gatehouse.png 8 1152 4
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o windlass windlass.cpp
for k in 0 544 1088 1632 2176 2720; do
    end=$((k+543))
    if [ "$end" -gt 2879 ]; then end=2879; fi
    python3 -B waterways.py | ./windlass $(seq "$k" "$end") | ffmpeg -nostdin -n -v error \
        -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
        -framerate 34 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
        -pix_fmt yuv420p -movflags +faststart keeper-$k.mp4
done
for k in 0 544 1088 1632 2176 2720; do printf 'file %s/keeper-%s.mp4\n' "$PWD" "$k"; done | \
    ffmpeg -nostdin -n -v error -threads 1 -protocol_whitelist pipe,file \
    -safe 0 -f concat -i /dev/stdin -map 0:v -c:v copy -movflags +faststart lockflight.mp4
python3 -B verify_keel.py
```

Private sync_locks.py input: 07 d2 [3049412,7115294), stereo s16le
48 kHz. All 195 picture checks, 426 audio offsets and 81 fixed
comparisons peak at zero. All 13 controls change their test frames.

## The Ballroom · 08 Loose Change · v9, beats 128–240

On two flights the high D passes from Sky to Float after 12,
then 24 ticks. The marionettes lose their strings but keep dancing;
the brass washer gives them wings. Use duet.png from The Thread and
art/gilt.jpg from White Gap. Score 863cae781, 96 ticks per beat.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P masque.py -- cardinal.png 8 1376 0
blender -b --factory-startup -t 1 --python-exit-code 1 -P masque.py -- teal.png 8 1376 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P masque.py -- chandelier.png 7 1152 2
blender -b --factory-startup -t 1 --python-exit-code 1 -P masque.py -- pianola.png 7 1024 3
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o gavotte gavotte.cpp
for k in 0 448 896 1344 1792; do
    end=$((k+447))
    python3 -B minuet.py | ./gavotte $(seq "$k" "$end") | ffmpeg -nostdin -n -v error \
        -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
        -framerate 32 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
        -pix_fmt yuv420p -movflags +faststart jetes-$k.mp4
done
for k in 0 448 896 1344 1792; do printf 'file %s/jetes-%s.mp4\n' "$PWD" "$k"; done | \
    ffmpeg -nostdin -n -v error -threads 1 -protocol_whitelist pipe,file \
    -safe 0 -f concat -i /dev/stdin -map 0:v -c:v copy -movflags +faststart quadrille.mp4
python3 -B verify_sky.py
```

Private sync_ball.py input: 08 d2 [3840000,7200000), stereo s16le
48 kHz. All 201 picture checks, 398 audio offsets and 108 fixed
comparisons peak at zero. All 16 controls change their test frames.

## The Silvering · 09 Last Light on the Estate · v9, beats 272–368

The cat goes through the eye of its reflection into two inverted
cities. Fourteen Neon to Lastpane exchanges, then four reversals:
D, G, F sharp, D. The tiger steps out on the near side of the window.
Use flats.png from Pendulum, art/roofline.jpg and art/august.jpg.
Score 03fde3f56, 100000000 ticks per beat.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P jasmine.py -- mullion.png 6 1024 0
blender -b --factory-startup -t 1 --python-exit-code 1 -P jasmine.py -- balcony.png 6 1088 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P jasmine.py -- winterbloom.png 6 1024 2
blender -b --factory-startup -t 1 --python-exit-code 1 -P jasmine.py -- glider.png 7 848 3
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o lookingglass lookingglass.cpp
for k in 0 472 944; do
    end=$((k+471)); if [ "$k" = 944 ]; then end=1439; fi
    python3 -B mica.py | ./lookingglass $(seq "$k" "$end") | ffmpeg -nostdin -n -v error \
        -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1024x576 \
        -framerate 59/2 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
        -pix_fmt yuv420p -movflags +faststart twins-$k.mp4
done
for k in 0 472 944; do printf 'file %s/twins-%s.mp4\n' "$PWD" "$k"; done | \
    ffmpeg -nostdin -n -v error -threads 1 -protocol_whitelist pipe,file \
    -safe 0 -f concat -i /dev/stdin -map 0:v -c:v copy -movflags +faststart meniscus.mp4
python3 -B verify_pane.py
```

Private sync_glass.py input: 09 d1 [6638644,8981695), stereo s16le
48 kHz. All 185 picture checks, 290 audio offsets and 87 fixed
comparisons peak at zero. All 14 controls change their test frames.

## The Returning · 10 Green Again · v9, beats 304–384

Four C5 and B4 pairs close from 50 to 42 to 34 to 26 ticks. A house
unfolds on each. Three longer C replies bring back the double-decker,
the moth and the penny. Follow Print A4 through the upstairs window to
the first picture of The Lending Library. Only the picture loops here.

Use again.cpp, green.png and its backgrounds, flats.png, toy.png,
luna.png, farthing.png and indexroom.png. Build The Lending Library
above first: street.py pipes loans.py into ./vellum 0. Score b0a552ae3.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P hardback.py -- gazetteer.png 10 1536 0
blender -b --factory-startup -t 1 --python-exit-code 1 -P hardback.py -- laurel.png 7 1056 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P hardback.py -- myrtle.png 7 1056 2
blender -b --factory-startup -t 1 --python-exit-code 1 -P hardback.py -- privet.png 7 1152 3
blender -b --factory-startup -t 1 --python-exit-code 1 -P hardback.py -- flyleaf.png 8 1136 4
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o returning returning.cpp
for k in 0 405 810; do
    end=$((k+404)); if [ "$k" = 810 ]; then end=1199; fi
    python3 -B street.py | ./returning $(seq "$k" "$end") | ffmpeg -nostdin -n -v error \
        -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1280x720 \
        -framerate 27 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
        -pix_fmt yuv420p -movflags +faststart folded-$k.mp4
done
for k in 0 405 810; do printf 'file %s/folded-%s.mp4\n' "$PWD" "$k"; done | \
    ffmpeg -nostdin -n -v error -threads 1 -protocol_whitelist pipe,file \
    -safe 0 -f concat -i /dev/stdin -map 0:v -c:v copy -movflags +faststart bookend.mp4
python3 -B verify_return.py
```

Private sync_return.py input: 10 d2 [8106667,10240000), stereo s16le
48 kHz, excluding 26178 frames of render padding. All 196 picture checks,
298 audio offsets and 105 fixed comparisons peak at zero. All 17 active
controls change their test frames. Glow is a silent negative control.
Frame 1199 matches raw Lending Library frame 0 byte for byte before AVC.

## The Glassblower · 01 Inside Lane · v11, beats 96–192

Valve hands A4 to Light and the glass swift hatches. Each time
Thumb, Light and Valve share B3, another bubble rises. Thread
pulls the narrowboat and the whale up on B4 and C5.

Use garden.png from Winter Garden and art/{estuary.png,tide.jpg,ember.jpg}.
Build The Lending Library above first: pontil.py pipes loans.py into
./vellum 1079. This is a picture match, not an audio splice between
masters. Score 2a656677a, 100000000 ticks per beat.

```
blender -b --factory-startup -t 1 --python-exit-code 1 -P automata.py -- boiler.png 7 1360 0
blender -b --factory-startup -t 1 --python-exit-code 1 -P automata.py -- howdah.png 8 1408 1
blender -b --factory-startup -t 1 --python-exit-code 1 -P automata.py -- saffire.png 6 1024 2
blender -b --factory-startup -t 1 --python-exit-code 1 -P automata.py -- dresden3.png 7 1216 3
blender -b --factory-startup -t 1 --python-exit-code 1 -P automata.py -- dresden4.png 7 1216 4
g++ -std=c++17 -O3 -Wall -Wextra -Werror -ffp-contract=off -o catalyst catalyst.cpp
for k in 0 360 720; do
    end=$((k+359))
    python3 -B pontil.py | ./catalyst $(seq "$k" "$end") | ffmpeg -nostdin -n -v error \
        -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1280x720 \
        -framerate 24 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 \
        -pix_fmt yuv420p -movflags +faststart trumpet-$k.mp4
done
for k in 0 360 720; do printf 'file %s/trumpet-%s.mp4\n' "$PWD" "$k"; done | \
    ffmpeg -nostdin -n -v error -threads 1 -protocol_whitelist pipe,file \
    -safe 0 -f concat -i /dev/stdin -map 0:v -c:v copy -movflags +faststart fireside.mp4
python3 -B verify_heat.py
```

Private sync_heat.py input: 01 d2 [2160000,4320000), stereo s16le
48 kHz. All 195 picture checks, 300 audio offsets and 105 fixed
comparisons peak at zero. All 15 controls change their test frames.

## The Early Shadow · 02 One Stop Short · v11, beats 192–272

Ring gives the note to Held; the reflection steps off the kerb and
opens an umbrella of houses. The reflected boarding leads by 48 ticks,
267.857 ms (7½ frames). Score c1a73f947, 96 ticks per beat.

Render raincheck.py as above with plate arguments shelter.png 7 1408 0,
motor.png 7 1584 1, canopy2.png 7 1216 2 and canopy3.png 7 1216 3.
Build halfway.cpp as ./halfway with the preceding flags. Use the same
AVC pipeline at 28 fps on python3 -B kerb.py | ./halfway $(seq 0 1199)
(split into ordered pieces if needed), output halfpedal.mp4. Run
python3 -B verify_rain.py. Private sync_pedal.py input: 02 d3
[4937143,6994286), stereo s16le 48 kHz. The picture is shorter by
1/7 sample. All 247 picture checks, 294 audio offsets and 108 fixed
comparisons peak at zero. All 20 controls change their test frames.

## The Kite String · 03 Night Bus Window · v10, beats 230–320

The Rail takes C from the Wiper and the ray takes flight. Rail
gives B back to the Wiper; wind the observation car back in.
Score e1ea72219, 400 ticks per beat, 72 samples per tick.

Render manta.py with papillon.png 8 1616 0, watchtower.png 7 1344 1
and drag.png 7 1280 2. Needs toy.png from Same E and manifold.png
from Southern Deep. sentinel.py runs gradient.py | ./subway 1295:
Lanczos-upscale that last raw picture, not its sound. Compile luff.cpp
as ./luff with the Glassblower flags. Use the same AVC pipeline at
25 fps with python3 -B sentinel.py | ./luff FIRST ... LAST (all frame
indices in order, 270 per piece starting at 0, 270, 540, 810, 1080).
Concatenate as windward.mp4 and run python3 -B verify_lanterns.py.

Private sync_kite.py input: 03 d1 [6624000,9216000), stereo s16le
48 kHz. All 235 picture checks, 332 audio offsets and 102 fixed
comparisons peak at zero. All 14 controls change their test frames.

## The Catch · 04 The Long Way Round · v10, beats 336–560

Sun and Moon have a smaller theatre inside their own. Spoke's D5
ends both Thumb B3 and Round D4, revealing the stage, then the wings.
Score 11dda0911, 96 ticks per beat.

Render playhouse.py with summerwheel.png 7 1536 0, auric.png 8 1440 1,
vesper.png 8 1440 2, footlights.png 7 1328 3 and stalls.png 6 1376 4.
Build limelight.cpp as ./limelight with the Glassblower flags. Use
the same AVC pipeline at 28 fps on python3 -B fair.py | ./limelight
followed by 224 successive frame numbers per piece (ten pieces, from
frame 0 through 2239). Concatenate as circus.mp4. Run verify_catch.py
three times: motion, first, last.

Private sync_troupe.py input: 04 d3 [5760000,9600000), stereo s16le
48 kHz. All 283 picture checks, 468 audio offsets and 126 fixed
comparisons peak at zero. All 18 controls change their test frames.

## The Horse Painter · 05 Towpath · v10, beats 192–312

The pier pearl pulls a towrope. Sweep passes D4 to Post and then
Wake; the next D4 goes from Pawl through Wake and Kite to Sweep.
Score d755405ac, one million ticks per beat.

Render delft.py with halter.png 7 1504 0, shire.png 7 1536 1,
madder.png 6 1344 2 and camellia.png 6 1200 3; keep footlights.png
from The Catch. Build willow.cpp as ./willow with the Glassblower
flags. Same AVC pipeline at 33 fps on python3 -B hoghair.py | ./willow
followed by successive frame numbers (seven pieces of 231 from 0, then
1617–1799). Concatenate as brushstroke.mp4. Run verify_mare.py
three times: motion, first, last.

Private sync_paint.py input: 05 d1 [4189091,6807273), stereo s16le
48 kHz. All 295 picture checks, 378 audio offsets and 135 fixed
comparisons peak at zero. All 14 controls change their test frames.
Bank changes 308 in colour but not the monochrome wash at 8.

## The Concertina · 06 Double Yellow · v10, beats 256–384

The postal fox takes out a paper band. The dragon follows Line
lifting off Rubber 23 times, not a second attack on Rubber. On
Beam's last G♯4 the heron comes to take the piano room.
Score 2e68842a4, 96 ticks per beat.

Render rosette.py with festival.png 7 1504 0, pennants.png 6 1152 1,
bandsman.png 7 1408 2, reeds.png 6 1280 3 and arcade.png 6 1184 4.
Keep fen.png and primaries.png from Four Locks. Build jamboree.cpp
as ./jamboree with the Glassblower flags. Same AVC pipeline at 31 fps
on python3 -B brassband.py | ./jamboree followed by successive frame
numbers (seven pieces of 248 from 0, then 1736–1919). Concatenate as
cavalcade.mp4. Run verify_parade.py three times: motion, first, last.

Private sync_stops.py input: 06 d2 [5945806,8918710), stereo s16le
48 kHz. All 372 picture checks, 492 audio offsets and 198 fixed
comparisons peak at zero. All 16 controls change their test frames.
Chips at 11 and Beam at 8 remain negative controls.

## The Third Hand · 07 Under the Flyover · v10, beats 224–352

From the mirrored organ a third hand reaches up. Two exchanges
583 samples apart share one frame: Shadow C5 to Tread C4, and
Roof C5 to Hang C5. Score 2e85d1e9e, 100 million ticks per beat.

Render nocturne.py with console.png 7 1440 0, organist1.png 6 1120 1,
organist2.png 6 1120 2, organist3.png 6 1120 3, choir.png 6 1408 4,
parish.png 7 1440 5. Keep fen.png and primaries.png from Four Locks
and reeds.png from The Concertina. Build nocturne.cpp as ./nocturne
with the Glassblower flags. Same AVC pipeline at 34 fps on
python3 -B vesper.py | ./nocturne followed by successive frame
numbers (nine pieces of 204 from 0, then 1836–1919). Concatenate
as voluntary.mp4. Run verify_parish.py three times: motion, first, last.

Private sync_choir.py input: 07 d1 [4743529,7454118), stereo s16le
48 kHz. All 304 picture checks, 578 audio offsets and 279 fixed
comparisons peak at zero. All 13 controls change their test frames.

## The Penny Divers · 08 Loose Change · v10, beats 192–320

The gap between the fish changes on each of the last three dives.
Knot F3 leads Wool F4 by 29 ticks, then 19, then 9, then trails by
one. Score b2a507858, 96 ticks per beat.

Render baths.py with nautilus8.png 7 1408 0, argonaut.png 7 1408 1,
fantails.png 7 1440 2 and dais.png 7 1408 3. Keep farthing.png,
flats.png, coping.png and art/velour.jpg. Build gainer.cpp as
./gainer with the Glassblower flags. Same AVC pipeline at 32 fps
on python3 -B bather.py | ./gainer followed by successive frame
numbers (ten pieces of 256). Concatenate as springtide.mp4.
Run verify_bell.py three times: motion, first, last.

Private sync_bell.py input: 08 d2 [5760000,9600000), stereo s16le
48 kHz. All 422 picture checks, 796 audio offsets and 372 fixed
comparisons peak at zero. All 16 controls change their test frames.

## The Wash Line · 09 Last Light on the Estate · v10, beats 192–352

An enamel cat walks the line. On the way into the piano E4 passes
from Thread to Amber, back to Thread, then Neon and finally Lastpane.
Score d9b3ce7b8, 100 million ticks per beat.

Render washhouse.py with grimalkin.png 8 1536 0, boots.png 7 1536 1,
pulley.png 7 1376 2 and draught.png 7 1376 3. Keep fantails.png,
flats.png and dresden3.png. Build kites.cpp as ./kites with the
Glassblower flags. Same AVC pipeline at 59/2 fps on python3 -B
hems.py | ./kites followed by successive frame numbers (ten pieces
of 240). Concatenate as highwire.mp4. Run verify_pegs.py three
times: motion, first, last.

Private sync_linen.py input: 09 d1 [4686102,8591186), stereo s16le
48 kHz. All 353 picture checks, 672 audio offsets and 276 fixed
comparisons peak at zero. All 14 controls change their test frames.

## The Projectionist · 10 Green Again · v10, beats 240–384

The projector rides a swan. The passenger and her shadow walk on
separate moving films. The last frame returns to The Lending Library.
Score 9804a7afc, 96 ticks per beat. C and B pairs separate by 50,
42, 34 and finally 26 ticks. Wire E3 ends on the Print E5 attack;
the last Wire A3 holds right through Print A4.

Render carbonprint.py with lamphouse.png 7 1376 0, magazines.png
6 1216 1, curtains10.png 7 1280 2, pedalo.png 7 1440 3, sovereign.png
8 1376 4. Keep green.png, flats.png, dresden3.png and art/marigold.jpg.
Run python3 -B splicer.py rushes once with the previous nine silent
movies (see rushes for basenames), making workprint.rgb. The two
picture callbacks use hems.py | ./kites 2399 and loans.py | ./vellum 0.
Build nitrate.cpp as ./nitrate with the Glassblower flags. Same AVC
pipeline at 27 fps with python3 -B splicer.py | ./nitrate followed by
successive frame numbers, nine pieces of 240 named by starting frame.

```
for i in $(seq 0 240 1920);do printf 'file %s/showing-%s.mp4\nduration 8.888889\n' "$PWD" "$i";done | ffmpeg -nostdin -v error -n -protocol_whitelist pipe,file -safe 0 -f concat -i /dev/stdin -map 0:v -c:v copy -bsf:v setts=pts=PTS:dts=DTS:duration=512 -movie_timescale 1296000 -movflags +faststart upperdeck.mp4
for part in motion first last; do python3 -B verify_deck.py "$part"; done
```

Private sync_deck.py input: 10 d2 [6400000,10240000), stereo s16le
48 kHz. Exclude 26178 frames of render padding. All 364 picture checks,
760 audio offsets and 348 fixed comparisons peak at zero. All 18
controls change their test frames.

## Firstlight · 01 Inside Lane · v12d2 · whole song

Second tap, 05849c683 (score SHA-256
8e9f7f4bb01b320429fc28d7a0656579f0e0acac6a247673c832fd4ebf4a9605).
Seed zero, plan 511797c3f85f1111. Beats [0,400), 128 bpm. This is
one continuous master, not the audio of the earlier excerpts.

* [0,96): The Lending Library. Its 290 events still agree.
* [96,192): The Glassblower, re-scored. Twelve changes. In the
  new B3 relay Valve follows Thumb, then gives way to Light.
* [192,400): The Night Exchange. The room in the whale's back is
  a telephone exchange. An owl patches the calls between thirty-two
  jacks. At 2:45 follow the two As across the wires. The passenger
  takes a red telephone box to the bus stop.

Use the earlier Library, Glassblower and Early Shadow plates, toy.png
and their dependencies. Build vellum, duplex and nightline using the
single-thread settings above. The final movement uses raw frame 1079
of duplex, which in turn uses frame 1079 of vellum. Times in duplex.json
and calls.json are local in hundred-millionths of a beat; keep carries.

```
for spec in 'telefonist 8 1472 0' 'uniform 7 1408 1' 'trader 7 1536 2' 'receivers 7 1344 3' 'kiosk 8 1464 4' 'cabinet 7 1376 5' 'porcelainwire 7 1280 6'; do
    set -- $spec
    blender -b --factory-startup -t 1 --python-exit-code 1 -P extension.py -- "$1.png" "$2" "$3" "$4"
done
set -eo pipefail
for i in $(seq 0 360 1800) $(seq 2160 260 4240); do
    if [ "$i" -lt 1080 ]; then src=loans; exe=vellum; k=$i; n=360
    elif [ "$i" -lt 2160 ]; then src=refire; exe=duplex; k=$((i-1080)); n=360
    else src=operatorline; exe=nightline; k=$((i-2160)); n=260; fi
    python3 -B "$src.py" | "./$exe" $(seq "$k" "$((k+n-1))") | ffmpeg -nostdin -n -v error -threads 1 -filter_threads 1 -f rawvideo -pix_fmt rgb24 -video_size 1280x720 -framerate 24 -i - -c:v libx264 -threads:v 1 -preset veryfast -crf 15 -pix_fmt yuv420p -movie_timescale 48000 -movflags +faststart "tap-$i.mp4"
done
```

Preserve the negative control: join_call.py creates second.ffconcat
and secondtap.mp4, then fails its last packet assertion (automatic
conversion changed 32 packets). Check that specific failure before
running join_lines.py, which reads those two files for comparison.
firstlight.mp4, made without conversion, preserves all 4500 AVC
packets. Run verify_lines.py separately with motion, 0, 1, 2, 3, 4.
All 750 luma probes pick the intended frame; all 45 controls respond.

Private sync_lines.py is the original, strict diagnostic; do not
repeat the transfer. Stereo s16le 48 kHz [0,9000000), SHA-256
299df9b8f468a5e5f66c4923e9f81e4e32150dc8625a28275e28736ea12cec1f.
187.5 s, AAC skip 1024, no excess decoded frames. The mux and report
completed before its strict assertion failed: argmax on NaNs in the
silent tail. 1226/1230 offset and 375/378 fixed comparisons passed
directly at zero. One left offset at 8979600 has a unique finite peak
at zero (1.0, runner-up .912421); that right window, both last windows
and the last three fixed comparisons are silent, not lag evidence.
Separate proof: decoded and source [8976000,9000000) are identical,
96000 bytes SHA-256
7c816e3e1e9a18edda0761cdac121e786097a43067ff4f864442db4071916cc9.
