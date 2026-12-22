# Rated for Violence — picture workshop

Start with the music. Never change a score to land a shot. Work against a snapshot with its own section sheet, not the writers' working files. The first roughs are seed zero, config `b0fb1bb44`, groove pin `chirp-2af04649`. Treat them as private dailies, not release audio or picture. No on-screen track names, numbers or explanatory copy. Titles are player chapter metadata only.

## The continuity to keep

A piece of the mechanism with a drilled eye and two side notches escapes. The hole can be an eclipse, a rivet, a pupil. Two travellers go down through the picture, one taller, one always behind. At first the shorter one is late; then the reflection is early. By the last machine the image below is giving the orders. Don't announce them, stop the action for them, or illustrate hell. Make the cut pleasurable without ever noticing the story.

| Song | Next dramatic beat | Rhythm / material |
| --- | --- | --- |
| Kill the Flywheel | A missing tooth is bigger than the people. The reflection falls first. | The kick drives the ram, two guitars drive opposing clamps. From sparks and ink into a flooded nave. |
| Dead Man's Switch | One hand holds two contacts apart; the shadow lets go. | Yellow relay ceramic, carbon arc, unreliable contact prints. |
| The Hounds Are In | A pack chases the pair only in the glass. | Paired fences cut red woodblock masks; a low tracking shot overtakes them. |
| The Bell Foundry | A bell is cast around the hole. A third shadow rings it. | Cast bronze in cross-section; one blow reveals the inside of the city. |
| Gravity Knife | The two now fall in different directions. | Knife held still, sky dropping past it; cut paper to mirrored ice. |
| Minefield Disco | Dancers repeat the pair's steps a bar too early. | The bass makes the floor tilt; mirror flecks disclose the crowd. |
| Black Mass Transit | A carriage arrives above their heads. Only one boards. | A carriage window showing the previous station; three beats to the bar. |
| Nothing Turns | The one outside watches the other grow old across one revolving door. | A jammed iris; the room turns instead. |
| A Thousand Teeth | The missing tooth is everywhere except in the wheel. | Serrated red enamel; the last E hangs over the cut. |
| The Last Machine | What looked like the reflection is now carrying the whole mechanism. | Flatten the jaws to green rails. Come home to the first shot with the wrong shadow. |

These are intentions. `rough.py` is the pacing pass: ten graphic scores, seven four-bar treatments, two-bar shot changes, recurring witnesses and the key. The four rendered passages below replace their corresponding graphics. Keep varying scale, process, actor or point of view on a phrase (roughly every ten seconds); avoid arbitrary strobes. Look at and listen to each replacement with its lead-in and return. The mill, nave and handoff use the FFmpeg photosensitivity filter; Hounds and the 30 fps graphics use a per-pixel shutter that reduces repeated high-contrast changes without stopping the whole frame. Neither is a flash safety certification. Don't run the full reel through a second whole-frame hold filter: one test swallowed the entrance of The Hounds Are In for nearly seventeen seconds.

## Signals anyone can use

`tools/visbridge.py` needs Python, NumPy, SciPy, `songmap.py` and the pinned Chirp executable. It reads a plan, named MIDI tracks and either renders or takes `--wav` (caller must supply the exact matching seed from sample zero). It requires constant meter, not constant tempo. No server or Blender install needed to bake. Test with `python3 tools/test_visbridge.py`.

* `mix.wav`: original PCM, trimmed to `round(plan.seconds * 48000)` stereo sample frames for this album. Never keep file tails, even on the last track.
* `bus.json`: `chirp.bus/1`, plan, seed, input and PCM-file hashes, tempo points `[quarter beat, seconds, seconds per beat]`, and MIDI events `[start sample, exclusive stop sample, key, velocity]` on the song clock. Not a stem separator. MIDI timing has the engine's tick resolution.
* `frames.csv`: frame one starts at sample zero. `beat` and `bar` are continuous from zero, unlike the one-based bars in the section sheet. Each exposure contains `audio.sub/body/bite/air` (24–90, 90–400, 400–3000, 3000–16000 Hz), positive spectral `flux`, signed RMS `pan`, full-scale `rms` and `peak`. Bands and flux use a centred 2048-sample Hann and song-local 99th percentiles. Each `track.NAME` has `hit` (max attack velocity), `gate` (max sounding velocity), `pulse` (last attack, 78 ms exponential), `key` (last pitch), `count` (onsets to date). Velocities here are divided by 127. Use JSON when you need every chord member.
* `tools/visblender.py` attaches an empty with editable custom properties and linear curves, a sound strip and scene clock. Use `attach(path, bars=8, tracks=['boot'])` to stay small. It sets scene range, fps, audio sync and disables picture sequencing; save a copy first. Open the empty in Object Properties, Copy as New Driver, paste onto a light, material or transform. Keep `mix.wav` with the project. No runtime Python needed.

## The Hounds Are In — r02

The whole song, not a loop. `kennel.py` builds the pack: 9,844 triangles per animal in 28 joint spaces, long ceramic shells on exposed iron, articulated teeth, seven tail links. `hunt.py` has 51 lenses/cuts and a two-link leg solve plus ankle and paw. `race.vert` instances the three skeletons. `shadow.vert` projects their silhouettes along the key light; the 1536² depth map is filtered over armour and water. `marsh.frag` makes the landscape from seeded texture and analytic silhouettes. `bite.frag` handles cel edges, burning ink, reflections, grit and gate bars; `shutter.frag` gives fast edges a variable exposure. No runtime asset downloads or typography.

One bar is 80 frames. Start clips on bar zero, end exclusive. The two picked parts operate different jaws; the heel pushes the stride, the rim kicks the lens, the high chain shakes the water. At bars 40–48 listen for Hare getting to Runner's note first: the second animal surges past its own shadow, then reverse the camera on the exchange at bar 44. When the picks disappear at bar 72, the pack stops in a cold passage. The bars drop during the snare roll. When only one traveller is left, the reflected hound has a bar to itself. Use `--bars 39 49` to test the swap with its entry and return; never give a partial test the full plate's filename. Motion history resets at the first frame of each clip.

## Rebuild

From the config root, using a new output directory `$R` outside Git. `snapshot.py` reads the scores by full Git revision, never from the working tree. The default `r02.json` is Eco's 48 kHz cue sheet for `e69da0a2d` (07v25, 10v27); `$PIN` is the `chirp-2af04649` executable. For Hounds alone use `--tracks 3`, then run only `hunt.py` below. `inputs.json` records the exact binary and signal hashes. For this revision `snapshot.py` also compares every selected audio and control table to `r02-inputs.json` and fails on a mismatch. Use `--reuse OLD_DIR` only for trusted bakes from the same binary. Expect small GPU/codec differences on other systems. Blender 5.2, Python with ModernGL, Pillow and NumPy, EGL and FFmpeg with libx264 and photosensitivity. Use an available EGL device; on shared AMD pass the matching DRM device guard. No GPU reservation is implied by these commands.

```bash
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$R" --pin "$PIN"
python3 "$D/album.py" "$R"
blender -b --factory-startup --python-exit-code 1 -P tools/visblender.py -- "$R/bus1" "$R/controls.blend" 2
blender -b --factory-startup --python-exit-code 1 -P "$D/flywheel.py" -- "$R/bus1" "$R/wheel" 16
gpu=(--device "$DEVICE" --guard "$DRM_DEVICE")
python3 "$D/print.py" "$R/wheel" "$R/bus1" "$R/ignition-01.mp4" --width 1280 --ss 2 "${gpu[@]}"
python3 "$D/exchange.py" "$R" "$R/coast-01.mp4" --coast "${gpu[@]}"
python3 "$D/exchange.py" "$R" "$R/teeth-01.mp4" "${gpu[@]}"
python3 "$D/test_hunt.py"
python3 "$D/hunt.py" "$R" "$R/hounds-01.mp4" --width 1280 --ss 2 --crf 18 "${gpu[@]}"
python3 "$D/rough.py" "$R" "$R/rough.mp4" "${gpu[@]}"
python3 "$D/check.py" "$R" "$R/rough.mp4"
```

Use `--stills 1 73 192` with a directory instead of a shot movie to sample zero-based pictures. `rough.py --sheet` takes a JPEG path and shows three graphic treatments per track without replacements. `check.py` verifies timing and chapters, decodes the video looking for possible holds, and writes a forty-frame index for inspection. The four optional movie names above require matching JSON sidecars. Rebuild stale plates, don't rename old ones. The rough uses every other picture from 60 fps inserts, the original continuous WAV rather than any AAC excerpt, and chapter metadata. Local clips use a local 60 fps grid. At album assembly only round **after** adding the album offset. `record.wav`, `record.ffmeta` and the excerpt WAVs are working files; don't run concurrent builds into the same directory.
