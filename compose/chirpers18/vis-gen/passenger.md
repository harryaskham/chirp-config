# The last passenger · Green Again

A silent follow-up, **not** part of eleven-proof.md. Green Again 10v12d2
Lift, 5a19c81f9462165fd601c561f2269492dfd6a71c, plan abedf49c698a06a3.
greenlift.json contains absolute 96-tick score rows, not audio. At 108 BPM
and 27 fps each beat takes 15 exposures. Song frames 2316–2454 inclusive.

A swift on the crossing sign splits down the middle. The camera moves
inside and finds a traveller waving over her teacup. The keeper lets the
house go, watches it fly off, waves back, then looks at his empty palm.
Faces, shutters, wrist and fingers, roof ring, bird and pennant-like wing
tips are spatial parts on a 31-bone rig. The distant street is painted.

Thumb A1 at 15153 now lasts 46 ticks, not 180. Its written end meets Wire
A3 at 15199 (f2374.84375, sample 4221944). The release overlaps; this is
not an acoustic gap. Wire lasts 144 ticks. The claws meet the ring at its
end (f2397.34375). Heel, Wire, Body, Vessel and Air enter across ticks
15360–15364: one lift, not five separately visible flashes.

## Review recipe

Use an empty private work directory with these files and art/parade.jpg
and art/backwater.jpg from this tree. Blender 5.2.2 CPU Cycles, Python
with Pillow and NumPy, FFmpeg/ffprobe. Run under the host's approved
resource guard, one process at a time. Do not reuse an output directory.

```sh
blender -b --factory-startup -t 4 --python-exit-code 1 -P onemorewave.py -- goodbye2 448 4 2316 2409 2416 2422 2428 2434 2441 2454
blender -b goodbye2/handoff.blend -t 4 --python-exit-code 1 -P reachcheck.py
blender -b --factory-startup -t 4 --python-exit-code 1 -P onemorewave.py -- passenger 768 7 $(seq 2316 2454)
python3 -B thimble.py
```

reachcheck.py samples all 139 poses, not just the eight preview stills.
Require `nonempty []` on the 11 selected pairs; this does not test every
part or subframe. Earlier takes clipped the shutters through the house
and the keeper's hand through his cheek. thimble.py requires identical
world-space registers at both resolutions, checks the hook vs claw
midpoint after catch, and counts decoded frames. Review the silent
thimble/last-passenger.mp4 at 27 fps; the GIFs omit alternate exposures.
