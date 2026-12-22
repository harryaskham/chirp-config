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

These are intentions. `rough.py` is the pacing pass: ten graphic scores, seven four-bar treatments, two-bar shot changes, recurring witnesses and the key. The thirteen optional prints below replace their corresponding graphics when present. Keep varying scale, process, actor or point of view on a phrase (roughly every ten seconds); avoid arbitrary strobes. Look at and listen to each replacement with its lead-in and return. The mill, nave and handoff use the FFmpeg photosensitivity filter; the ten full-song renderers (except the submerged sequence and the two halves of the shared bridge) and the 30 fps graphics use a per-pixel shutter that reduces repeated high-contrast changes without stopping the whole frame. Neither is a flash safety certification. Don't run the full reel through a second whole-frame hold filter: one test swallowed the entrance of The Hounds Are In for nearly seventeen seconds.

## Signals anyone can use

`tools/visbridge.py` needs Python, NumPy, SciPy, `songmap.py` and the pinned Chirp executable. It reads a plan, named MIDI tracks and either renders or takes `--wav` (caller must supply the exact matching seed from sample zero). It requires constant meter, not constant tempo. No server or Blender install needed to bake. Test with `python3 tools/test_visbridge.py`.

* `mix.wav`: original PCM, trimmed to `round(plan.seconds * 48000)` stereo sample frames for this album. Never keep file tails, even on the last track.
* `bus.json`: `chirp.bus/1`, plan, seed, input and PCM-file hashes, tempo points `[quarter beat, seconds, seconds per beat]`, and MIDI events `[start sample, exclusive stop sample, key, velocity]` on the song clock. Not a stem separator. MIDI timing has the engine's tick resolution.
* `frames.csv`: frame one starts at sample zero. `beat` and `bar` are continuous from zero, unlike the one-based bars in the section sheet. Each exposure contains `audio.sub/body/bite/air` (24–90, 90–400, 400–3000, 3000–16000 Hz), positive spectral `flux`, signed RMS `pan`, full-scale `rms` and `peak`. Bands and flux use a centred 2048-sample Hann and song-local 99th percentiles. Each `track.NAME` has `hit` (max attack velocity), `gate` (max sounding velocity), `pulse` (last attack, 78 ms exponential), `key` (last pitch), `count` (onsets to date). Velocities here are divided by 127. Use JSON when you need every chord member.
* `tools/visblender.py` attaches an empty with editable custom properties and linear curves, a sound strip and scene clock. Use `attach(path, bars=8, tracks=['boot'])` to stay small. It sets scene range, fps, audio sync and disables picture sequencing; save a copy first. Open the empty in Object Properties, Copy as New Driver, paste onto a light, material or transform. Keep `mix.wav` with the project. No runtime Python needed.

## r05 · take 0 · one-generation album print

Soundtrack `40201ef54f6a3b30170e1817ad3a17c2dd721e70`, cues `c1fba85cb19ec489119d14f5e8ec5f803fe24f11cb3388311e9fc5e7b08d8537`, signals `c5ee2d00e333d6972ca7c7e1c0711089cdc7019717a09b5e2c7db343b29bae74`.

The film uses the **whole** of each locked performance, not excerpts cut from the studies. No picture or audio from a previous MP4 enters this print. The shot list in `reprise.py` is the authority. Use the dependencies under Rebuild, a clean external directory `$R`, and `$PIN` named `chirp-2af04649`. The r04 commands below still rebuild the earlier cut.

```bash
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$R" --cues "$D/r05.json" --pin "$PIN"
python3 "$D/album.py" "$R"
blender -b --factory-startup --python-exit-code 1 -P "$D/flywheel.py" -- "$R/bus1" "$R/wheel" 120
python3 -m unittest discover -s "$D"
python3 "$D/pressures.py" "$R" "$R/witness.npz" --make
python3 "$D/screenproof.py" "$R" "$R/references"
driver=(--software)  # or (--device "$DEVICE" --guard "$DRM_DEVICE") on a reserved XTX
for n in 10 1 5 9 4 3 2 7 8 6; do
  python3 "$D/negative.py" "$R" "$R/negatives" --song "$n" "${driver[@]}" || exit 1
done
python3 "$D/negative.py" "$R" "$R/negatives" --assemble
film=$R/negatives/rated05.mp4
python3 "$D/strip.py" "$R" "$film"
python3 "$D/pressures.py" "$R" "$R/witness.npz" --movie "$film"
python3 "$D/projection.py" "$R" "$film"
python3 "$D/screenproof.py" "$R" "$R/projection" --reference "$R/references" --movie "$film"
# Optional: directory containing the original named studies + .studies.json receipts
python3 "$D/register.py" "$film" "$REFERENCES"
```

Camera release `c3617d5ab574dc164f7dd6f6bf5ceb47c9554c8b`. Use the newer **verification** scripts above for this same release. In the film the inspection slit at 00:48.050 inherits the moving steel's shutter load. The mill carries 91% of the previous load forward: an isolated proof with five preceding frames was 5.49 luma codes too bright. Both software checks now expose 2827–2883 in order for this shot alone, including the muted comparison. With 56 preceding frames the bias fell to 1.40, like its neighbours. Rebuild a fresh witness file and still directory rather than reusing the cold proofs. No change to the full-song cameras, encode or tolerances. The centre of each five-picture window is scored as-is; neither a crop nor a neighbouring frame can replace it.

The production equivalent of the snapshot command used verified seed-zero renders, trimmed before `visbridge.py --wav`, and matching existing bakes for unchanged recordings. `r05-inputs.json` pins every WAV and table. When reusing a read-only signal snapshot, create a private working directory with links to the individual buses, scores, inputs and cues. Put the new rig in that directory, never in the shared snapshot. Standard stereo s16le at 48 kHz, no file tails, crossfades, resampling or gain changes: 97,524,035 frames. Raw SHA-256 `112177093f640e28f7f236a11fcafe2a113d423728bfb5bcea32e1e4f244a4b7`, standard WAV `6ee45709a764ec875432195b3890694699183b62763ef36698eea016681e7380`.

* **01–04:** rebuild all 11,676 poses on Clamps. Swage, Mandrel and Relief work the hot rim, slit and cold reflection respectively. Keep the footsteps and the restart coils. Then the pinned moth, the submerged hound and steel mask, the bell's granular bronze and its wax negative.
* **05–08:** keep the fans inside the paper fall, the silver tiles in the dance, the punched ticket and lift together in Transit, frost before the red escapement. The missing passenger must come back in 10. At the other end of Moulting leave room for the silence. The last kick starts at local exposure 11753. The last 800-sample block above −48 dBFS is 11770; drain the colour from there, hold on the silver fingers crossing the mouth, then take the frame to black before Transit. No train in the silence.
* **09–10:** Psaltery into Ivories; use both sides of the enamel handoff from these exact mixes. The station plays Piston [1600,2000), Winding and Diadem [2400,3200), Dispatch [3900,4500), the wired banks [5600,6400) and Return [9600,10400). Each change of apparatus resets the exposure history. Crosscut and Ratchetbar move opposite banks. Ballast heaves the lower city twelve pictures before it moves the upper one. Keep the three wire pulls and the last four strikes. The earlier two-bar pivot and unpublished Swage experiment are not edits in this cut.

`tension.py` is the detail pass for Clamps and Crush. The hot spokes keep their heat. On the steel alone, evaluate RGB thin-film interference under a travelling pressure wave, in local coordinates so the scar goes round with the plate. Three pick and whistle controls include pitch draw, pull, choke and load. A pick upstroke reverses travel. In the station, 32 spans of three wound strands reach between the moving plungers, 12 bevelled links per strand. Ballast's bend sets wave speed; bore, bite and fin agitate the conductors. The shadow moves through the facades and throws the wire back into tension. The first crest arrives at 5988 downstairs and 6000 upstairs. `pressures.py` re-exposes sixteen active frames and the quiet gap at 6084 on the CPU with and without these two responses and checks the projected difference against the actual encode.

`negative.py` checks both bridge buses, and one song per process bounds GPU memory. The silent H.264 reels use the global exposure counts, not the length of a standalone song. Drop the extra local picture on 02 and 08 and hold the last one on 10 for the fraction left over. Use 60 Hz and a 48,000 tick container clock for every reel. Assembly copies AVC with auto-conversion off, authors ten seekable chapters, and encodes a single gapless AAC stream from the live WAV. It checks every packet's timing, compares every compressed payload and the parameter sets to the inputs, then tests three audio positions in each of 120 sections. The frame comparison across all nine edits requires **zero** RGB error. `projection.py` runs the `check.py` decoder and flags possible holds, black frames and neighbouring large luma changes for review, saves each section on a contact sheet and records bar-scale motion alongside PCM level. It does not certify flash safety. Separately, `register.py` checks motion at thirteen insertions against the archived studies at offsets −2 through +2, not just their first frames. Expect slightly different pixels and compressed file hashes on other drivers or encoders.

## Four studies beyond r04 · take 0

These are alternate performances, **not** revisions of the r04 master. The new parts are read from the song, never added to the soundtrack. The new Hounds, Knife and Machine gestures are inactive on the old event lists. Switch uses a separate camera on its original performance. No captions are burnt in.

* At 1:20–1:42 in Dead Man’s Switch, watch the upper and lower hands. Tripwire sends the charge towards the contact; Contact sends it back. In Fuse the mineral print dissolves, leaving the wires and the older exposure. The second pass in `silverprint.py` uses 21 articulated volumes, including the two forearm bones. Each is a projected 3D field: a thin mineral shell, warped lattice in the joints, and two branching conductors. Take the optical depth along the actual camera ray before developing the image. The illumination travels along the fingers, not across screen pixels. Use `relay.py` instead for the original r04 capsule print.
* At 0:33–0:37 in The Hounds Are In, count the legs above and below the surface. The return of Spoor's high note turns only the leading animal underwater. The other runner stays faithful. Each stroke leaves a refracting wave at the lowest reflected paw; the ring drifts away with the marsh. Scent opens the jaw. Tendon takes the reflection away in a sliding 2 + 2 + 1 + 2 semitones. The real pack clears the water on the cut to Vault.
* At 1:18–1:23 in Gravity Knife, Plummet takes the bird down nineteen semitones. The four Barb picks peel away the actual near-wing primaries in flights of 3, 3, 3 and 5. Their foil is still engraved in the flat sheet. They hang in the foreground across the cut to profile, then the low Counterweight double stop pulls them up through the frame. The next shot is empty.

* At 3:10–3:33 in The Last Machine, the falling fifth in Hounds comes back upside down. Field, Jaw and Ripcord pull the same conductor up in successively shorter strokes. The first pull runs below the road. The second and third cross above it. When the road goes, Striker plucks from alternate sides. The three strands have 96 tangent-aligned links each; the otherwise continuous note is lit by integrating the 18 slots in Shutter’s gain automation over each exposure. The last strand retracts before the iris count.

Use a **fresh** output directory outside the repository and the pin below. The archived sheet `study-9dbde65b5.json` identifies the four performances plus Teeth, which supplies the Machine handoff. The reel checks their five seed-zero WAV and table digests against `study-9dbde65b5-inputs.json`. Don't use this folder to build the ten-song film.

`studies.py` uses software EGL. It draws directly into the encoder and copies each audio excerpt from the original stereo WAV, without fading, stretching, or joining AAC tails. The four chapters begin on pictures 0, 1292, 1532 and 1809. The 3,209-picture film is 53.483 s. Compare the `.studies.json` receipt and the four chapter positions on other systems rather than expecting bit-identical AVC across Mesa and x264 builds.

```sh
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$R" --cues "$D/study-9dbde65b5.json" --pin "$PIN" --tracks 2 3 5 9 10
diff -u "$D/study-9dbde65b5-inputs.json" "$R/inputs.json"
python3 "$D/studies.py" "$R" "$R/studies.mp4" --width 768

# Optional single shots
python3 "$D/silverprint.py" "$R" "$R/silver" --stills 4935 5848 --software --width 768
python3 "$D/machine.py" "$R" "$R/filament" --stills 11503 11916 12308 12672 --software --width 768
python3 "$D/hunt.py" "$R" "$R/turn.mp4" --bars 25 28 --software --width 352 --ss 1 --crf 15
python3 "$D/knife.py" "$R" "$R/barbs.mp4" --bars 34 36 --software --width 384 --ss 1 --crf 15
python3 "$D/hunt.py" "$R" "$R/marsh" --stills 2119 2131 --software --width 1280 --ss 2
python3 "$D/knife.py" "$R" "$R/wing" --stills 4834 4939 --software --width 1280 --ss 2
```

## Four materials · alternate cameras on r04

These four inserts use the **original r04** sound and control tables, not the later recording used for the four studies above. The album cameras are still `foundry.py`, `disco.py`, `transit.py` and `turns.py`. The alternatives below keep the original clocks. They can each shoot an isolated still or any bar range; don't replace approved album plates to try them.

* **Iron · The Bell Foundry.** In the close shots at 0:52 and 2:20 the Flame notes are the same. Bronze is not. `nodes.py` integrates 16,384 iron filings along a cylindrical surface toward nodes of a standing wave. This is a Chladni-inspired displacement field, not a physical solver for bell acoustics. The grains are individual solid octahedra on the moving flare of the bell. They use the same vibration, light-space map and camera as the casting, so the grain bed stays on the surface as the camera orbits.
* **Silver · Minefield Disco.** The lead dancer's helmet separates at 1:23. Three clicks release three groups of 168 bevelled mirrors. Five toms throw them off in bands from crown to neck. The upper body and the tiles stop together; the dancer on the other side of the floor has a whole helmet. Beyond the short reel, the last kick at 3:15.88 runs the launch backwards in the final close-up.
* **Water · Black Mass Transit.** On the stopped coach at 2:05, look one window to the right. `condensation.py` projects 3,072 nuclei and the moving water trails onto a half-float relief. The shader uses its gradient, two reflection strips and a refracted ray through each meniscus. The second figure only develops where moisture catches it. The last rising fifth carries the figure up through the arch. The next angle shows what was overhead.
* **Ruby · Nothing Turns.** At 2:20 and again at 2:26 the camera is inside the bearing. `bearing.py` first shoots a clean plate of the locked room, then traces it through a stone cut by 38 planes. The three claws and turned housing stay on the outside. Arc tips the stone, Wedge and Spatter rattle the seat, and each of the six Needlepoint attacks opens a permanent new split. The strikes change the directions of the transmitted rays. Refraction uses a single index with a small colour separation on lookup, not a spectral renderer.

The 36.55 s reel is 2,193 exposures. It uses 0:48–0:56 for the bell so the grains fill the screen; at the second entrance they are high on the shoulder of the casting. The four IDRs begin at 0, 480, 1115 and 1490. Use a new `$M` outside the repo; `$PIN` and prerequisites are under Rebuild. No Blender scene required here.

```bash
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$M" --pin "$PIN" --cues "$D/r04.json" --tracks 4 6 7 8
python3 "$D/materials.py" "$M" "$M/materials.mp4" --width 768
python3 "$D/nodes.py" "$M" "$M/iron" --software --width 832 --stills 3190 8470 8613
python3 "$D/tessera.py" "$M" "$M/tiles" --software --width 832 --stills 5039 5071 5217 11786
python3 "$D/condensation.py" "$M" "$M/rain" --software --width 960 --stills 7500 7695 7759 7800
python3 "$D/bearing.py" "$M" "$M/stone" --software --width 832 --stills 8457 8926 9094
```

## Restart · two magnetic poles, one throat

An isolated 01v27 take, six bars, `[7395,7978)` at 60 Hz. Use a new directory `$T` and the pin from the snapshot recipe. Re-evaluate the entire machine in Blender: the v26 animation depends on its own recording, even in unchanged passages.

```bash
python3 "$D/snapshot.py" "$T" --pin "$PIN" --cues "$D/restart-c3eed8107.json" --tracks 1
blender -b --factory-startup -t 3 --python-exit-code 1 -P "$D/flywheel.py" -- "$T/bus1" "$T/wheel" 120
python3 "$D/flux.py" "$T" "$T/restart.mp4" --width 768
python3 "$D/induction_check.py" "$T/restart.mp4"
```

The left guitar closes the copper pole, the right closes the blue one. Keep both in view. Gate area over the exposure drives the chuck, feedback shapes its light, the pitch curves twist the film. `poles.vert` turns a 32-station profile, winds 20 turns on each bobbin and pinches two surfaces into a single neck on the shared strokes. This is a parametric surface, not a magnetohydrodynamics simulation. The solenoid plays three attacks through the two coils together. Push in so the bent last one fills the frame. For the missing fourth contact the high register must stay dark as both guitars return; the right jumps up alone. `oil.frag` integrates narrow reflected strips over the slopes and colours them by film thickness. The macro plate runs at twice the picture dimensions and goes through the existing exposure history. At 7784 it is gone. Eight isolated controls matched `Undertread` including the frames immediately before and after the insert.

Two conventional audio correlation probes fall in rests. `inspect_cut.audible` searches either side in 100 ms steps up to one second, staying inside the same excerpt. Here both shift forward 300 ms. An empty passage still fails the study window count.

## Crossings · the two remaining studies

This pair uses **01v26 and 09v4 on r04**, even if the live score has moved on. It shows the third crossing in Coast and the two-bar pivot in Glass, each with a bar of its aftermath. The two studies share an eye, a horizon and a direction of travel, not a transition effect. The cut at 14.60 s is a hard picture and PCM cut. There are no fades, time changes or words on the frames. Use a fresh `$C` outside Git and the same `$PIN` and prerequisites as Rebuild.

```bash
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$C" --pin "$PIN" --cues "$D/r04.json" --tracks 1 9
blender -b --factory-startup --python-exit-code 1 -P "$D/flywheel.py" -- "$C/bus1" "$C/wheel" 120
python3 "$D/crossings.py" "$C" "$C/crossings.mp4" --width 768
```

The software renderer reads the same evaluated 120-bar rig as the album camera. The expected length is 1,376 pictures at 60 Hz (1,100,800 stereo sample frames at 48 kHz). Source intervals are `[6616,7492)` and `[8400,8900)` in exposure numbers. The rig restarts at reel picture 779, the first blade appears in close-up at 1,076, and picture 1,276 restores the full crown. `crossings.studies.json` records the source plans, program and output digests, chapter positions and six audio comparisons. This is a preview, not a change to the released album.

## Glass / Return · one omission in two different materials

This camera pair is for **09v5 / 10v33 on `d419064e1`** only. Not the r04 print, not the pivot shot, not a change to the album master. Give `snapshot.py` a fresh `$G` outside Git, and the `chirp-2af04649` executable as `$PIN`. The sampler, timing, dependency and cut checks in `studies.py` apply here too.

```bash
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$G" --pin "$PIN" --cues "$D/glass-d419064e1.json" --tracks 9 10
python3 "$D/antiphon.py" "$G" "$G/glass-return.mp4" --width 768
python3 "$D/contact_print.py" "$G/glass-return.mp4" "$G"
# Individually, with the ordinary cameras either side:
python3 "$D/psaltery.py" "$G" "$G/wing.mp4" --width 768 --ss 2 --bars 79 89 --software
python3 "$D/clerestory.py" "$G" "$G/station.mp4" --width 768 --bars 95 105 --software
```

Eight bars from each song: `[8000,8800)` and `[9600,10400)`, 1,600 pictures at 60 Hz, 1,280,000 stereo frames at 48 kHz, chapter two at 13⅓ s. In the first half Grip and Slip take two bars for six strokes, two for five, then just one for six. In the second half the same opening appears inside three single bars, **above** three full lines of six on Axle. Watch the fourth overhead die at reel pictures 1,250, 1,350 and 1,450. On the middle turn, look down. No missing kick, no cut, no full-frame blackout. `counterpoint.py` rejects the wrong number of attacks, shifted seats, pitch classes or source plans. It uses measured sample times and velocities; the sixteenth grid tells it where the gap belongs, not when to fire. Never advance the remaining strokes to fill the space.

`contact_print.py` checks the **delivered** picture, independent of whether a sidecar reports the right notes. It projects the nominal world-space contact faces through the three camera positions and lens distortion. It samples the white-hot metal in twelve decoded frames (the strike and three exposures of shutter response on each turn). It checks for two high marks with a clear gap between and three unbroken low marks. For the wings, sum warm colour in the outer thirds, away from the spindle. The steepest rise within each nine-frame window should line up with the nearest exposure of each attack, even if the peak comes later. Require no new rise at the missing C. In the 768-wide software proof all 17 attacks landed on their target pictures. The three upper contacts measured 205, 99, 211 and the three lower contacts 218, 215, 217 on a 0–255 scale. These are local legibility tests for this particular lighting, not a general measure of picture quality.

* `psaltery.py` replaces the flock for Glass. Two open pivots carry twelve tapered spines, twelve taut strings, 288 swept lancets and 108 bindings. `psaltery.vert` builds a tangent frame along each moving rail. Grip and Slip favour opposite sides; Bow's note-local `draw` and `bite` curves come from the sealed score because MIDI alone loses the slides. `leadglass.frag` bends three colour rays through a first pass of the same eclipse, travellers and fall. The dispersion uses a screen-space thickness estimate, not a closed-volume path trace. Use 2× sampling on each axis for the glass to resolve the finer barbs. The normal flock lens then exposes the whole shot. The final five drum attacks fold the six ranks away, the last two ranks falling together.
* `clerestory.py` keeps the inverted station, shadow pass and road, fitting six pairs of moving presses into it. The two links in each elbow are 1.61 m long; solve both pivots from the actual travel before building the castings. The double B around 2:42 is two strikes, not one held note. The JawR crossing draws one jaw back; Halo's glass automation reheats the fourth seat only when its C returns. `copper.glsl` lights the castings and nearby city from the local moving contacts, with directional highlights over worn copper. For all three answers, open the side of the vault nearest the camera and hold a lateral view in a cyan gel. It keeps the upper die from disappearing into the light at the end of the road. The thin windings on the visible faces glow independently. On the final isolated kick cut under the arches and pull back.

## Ivories · A Thousand Teeth 09v6, Glass into Press

The split between Punch and Die is not left/right metering. One key per pitch class (E F G♭ B C) on each hand, one joint chain per key. Give the brass wrist Punch, the nickel wrist Die. Upper and Lower play underneath them even on the supposedly empty eighth slot. No edits to the music, r04, the v4 pivot insert or the v5 Glass / Return camera.

Use the pin and software EGL environment under Rebuild and a fresh directory `$T` **outside** the checkout. The cue sheet is for `ece9a92b5f2294110251920f9e82e0af9a5df387`, not a new album lock. Only 09 is needed. The old `psaltery.song()` authenticates v5. Instead call its string, bow and roll functions on v6, then give those rows to the original Psaltery camera. Don't copy the v5 CSV: even where the PCM matches, spectral normalization can change, including the integrated speed into 10.

```sh
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$T" --pin "$PIN" --cues "$D/ivories-ece9a92b5.json" --tracks 9
cmp "$T/inputs.json" "$D/ivories-ece9a92b5-inputs.json"
python3 "$D/ivories.py" "$T" "$T/ivories.mp4" --width 1280
python3 "$D/touchstone.py" "$T/ivories.mp4" "$T" --reprint
```

Seed 0, plan `04de1a3fbaf2e272`, full live WAV `5f64b7fa6cccf6d4fe7a6ee024363bff6e328c38a2f3e75ea14ab16ac771c285`. Hash the sorted compact JSON of the note events separately from the score and the table; `ivories.play` checks all 29 event lists before using the score expressions. The 35-second excerpt is song pictures `[8600,10700)`, stereo s16le 48 kHz frames `[6880000,8560000)`, PCM SHA256 `f68c9061e301cb29d31a7c9a88805e0e835af338cee29530c72132599a5a4c18`, excerpt WAV `adf845f66ad75f4559cbfa10a310da0257afff6db14c32785e7d2b06fcbea3de`.

| Picture | In the print | Look for |
| --- | --- | --- |
| 8600 | 0:00 | Last two bars of Glass; fold the lancets in five ranks. |
| 8800 | 0:03⅓ | Seven, seven, seven, six. G♭ trades hands at 8825, 8931, 9019. The other wrist answers on B. |
| 9038 | 0:07.30 | Left F♯, neither new contact on the snare at 9050, right B at 9063. C B E descend. |
| 9200 | 0:10 | Turn the keyboard overhead. Watch the distance between the pads and the inlay as Wrench bends. |
| 9500 | 0:15 | Down at the surface a traveller is standing on one key. Follow the loose end of the scarf. Let the octave drop at 9662 die away. |
| 9700 | 0:18⅓ | Return with the first three G♭s reversed. Vent bows the cloth high on the second fourth. This time take C B F♯ E, landing on the little finger at 10063. |
| 10100 | 0:25 | Go over the rim: a single helix, eighty steps per revolution. Motor and the foot drive the travelling light. |
| 10500 | 0:31⅔ | Look down the bore. Keep the second stop. Return to the enamel flock at 10600. |

`marquetry.py` builds 73,864 triangles for the palms and fingers. Thirty moving link frames connect the knuckles to exact fingertip targets; wrist recoil follows cabinet automation. Wrap every part in the same screw transform, **including the shadow pass**. Reuse the traveller from `aureole.py` and the drilled blade from `quill.py`. Draw 28 fully fitted keys near the hands; the long shot fills out the thousand with simplified steps and 125 arched bays. `pearl.frag` combines grain, thin-film colour, metal and cut tongues. Seed 99146, 2048×1536 shadow, 1440×810 half-float plate at 720p. `binding.*` weaves the long red band, `cantus.*` adds the inner streams and motes. `reservoir.frag` clears history at six cuts.

`touchstone.py` tracks the projected centre of every contact across a 640×360 decode. Check 23 rises against both the previous picture and the brightest other key. Test all ten again at 9050 and 9950: the old band keeps moving, but neither new wrist should play. With `--reprint`, rebuild sixteen motion strips with pre-roll, inspect finite plates, then make eight negatives with the named finger alone jammed above the key. Leave its jewel, the other fingers, the blade and the illumination alone. Compare the delivery only where the finger should have moved. Use decoded tolerances, not a portable byte identity claim: on llvmpipe 36 stills matched in sequence, but an isolated 10520 differed by one red level at one pixel.

## A Thousand Teeth · through the pivot (separate two-bar insert)

At 2:23.33 the smaller traveller has already dropped below the horizon. Look through the drilled eye of the loose blade instead: in the oil film the same figure **rises**. `parallax.py` removes instance zero from the swarm for 200 frames. The other 999 blades stay in the original light and shadow passes. `oculus.frag` brings that one blade up to the camera, using the original decagonal section, both openings of the drill, the milled shank and a distorted lookup of the live background. Pin's five attacks on three pitches lift and rock the pivot. Five strokes of the fill kick it out of shot. The lathe marks lose contrast when their frequency approaches one cycle per two pixels. This insert isn't in either four-shot reel or the album print.

```bash
# Use the full r04 snapshot below or request just track 9.
python3 "$D/parallax.py" "$R" "$R/pivot.mp4" --software --width 768 --bars 86 88 --crf 16
python3 "$D/parallax.py" "$R" "$R/pivot-stills" --software --width 832 --stills 8600 8686 8724 8772
```

The original camera and insert produced identical isolated 512px PNGs at frames 1024, 3318, 7913, 8450, 8599, 8800, 11887, 12251 and 12599, including the 09→10 bridge. The 200-picture local proof measured zero lag at all three probes against stereo frames `[6880000,7040000)`.

## Winding · Corner and Anvil

Two ends of one cable. **03v27 and 10v35 on `526175fa2`**, not the locked r04. Keep 09v5 for the station's bridge. Use the prerequisites and pin under Rebuild and a fresh `$T` outside the repo. No Blender bake is needed. `drawing.py` checks the sealed PCM and tables, then the score SHA and a canonical hash of the note events before the new shots.

```sh
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$T" --pin "$PIN" --cues "$D/drawing-526175fa2.json" --tracks 3 9 10
python3 "$D/drawing.py" "$T" "$T/winding.mp4" --width 1280
python3 "$D/tensile.py" "$T/winding.mp4" "$T"
```

| Song | Song frames, half-open | Live stereo samples | Excerpt frames |
| --- | --- | --- | --- |
| The Hounds Are In | `[5280,5760)` | `[4224000,4608000)` | `[0,480)` |
| The Last Machine | `[2400,2900)` | `[1920000,2320000)` | `[480,980)` |

Cut directly from the torn ends to the open rollers at 8.00 s. No time stretching, fades, new notes or captions. The new action occupies `[5440,5760)` and `[2400,2800)` on the respective song clocks. The regular cameras still work independently. `Fence` uses `Hunt`, including Pursuit; `Mill` uses `Station`, not a proposed composite of the Piston, Anvil and Return cameras.

* **Corner.** The guitars share some notes but their `letgo` gain lanes alternate. Read both, or the two strain insulators answer in unison. The last guitar reply is absent. Burr catches on frames 5478, 5558 and 5638. `snag` bends and twists the strands; `grit` lights them. On the third scrape the lay comes apart. Pull focus beyond it to the pack; the rain keeps moving.
* **Anvil.** Start on the same fork and reverse the pull. Quench and Press exchange F♯ F♯ F between the rolls. The early B on Clapper strikes at 2447, 2547 and 2647, where the scrape was. Pawl strikes once at 2563. The camera turns by almost a quarter turn while the cable stays in the nip. The teeth withdraw and the road reappears.
* **Construction.** `capstan.py` builds six helices around a core, barbs, lathed glaze and flanges, then two 32-tooth wheels with bearing blocks and pressure lines. The two foreground meshes have 133,488 and 165,640 triangles. `hawser.vert` uses the same deformation in the shadow and colour passes. `hawser.frag` combines turning marks, oxidation, strip reflections, enamel and heat. Pressure and release are choreographed from the score, not a rigid-body simulation. The background is the song's own independently exposed plate. `shavings.vert` throws three short-lived sprays; `halation.frag` resolves edges and limits shutter carry. Reset both histories at the new cuts.

The WAV assembled by the two hard cuts has 784,000 stereo frames; SHA256 `d735689c1f08a27d7b22b88f52d3e1874a64700d5dcfeb1efdcc585431e1e86e`. In the decoded 384×216 check, `tensile.py` tracks the contact region through the camera roll. Require three local mean RGB rises of at least 20 on each side. Across pictures 479→480, locate each frayed tip independently by normalised cross-correlation on red. Require a match within four analysis pixels and correlation ≥0.60. On the 720p proof the two offsets were (+1,−2) and (−1,−2), correlations 0.799 and 0.766.

## Dispatch · Ignition and Stall

Five passengers cross from **Black Mass Transit v27** into **The Last Machine v37**. Follow the one in the middle. The five amber lamps stay registered on the cut while the entire material, lighting and shutter change around them. The music divides the same five pitch classes after the third note in the waltz and the second note in the machine. Let the colours change hands on those notes, not on a general measure of loudness.

This is a paired study on `2100aa2c6`, not an album edit. Use the pin, packages and working directory in Rebuild, with a fresh `$T` outside the repo. Include 09v5: Station builds the integrated opening of 10 even for an excerpt. The scene uses no external models, fonts or image assets.

```sh
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$T" --pin "$PIN" --cues "$D/dispatch-2100aa2c6.json" --tracks 7 9 10
python3 "$D/dispatch.py" "$T" "$T/dispatch.mp4" --width 1280
python3 "$D/callbutton.py" "$T/dispatch.mp4" "$T" --reprint
python3 -m unittest discover -s "$D"
```

| Source pictures at 60 Hz | Stereo frames at 48 kHz | Plan | Action |
| --- | --- | --- | --- |
| 07 `[8400,8850)` | `[6720000,7080000)` | `3f2099b26a40c0a7` | Start inside a moving brass lift diagram. Pull back on Wheel; each cabin arrives separately. |
| 10 `[3900,4500)` | `[3120000,3600000)` | `ebc0042ccfac8d03` | Flood the station. Track the opposed slides from below; cut out to open water on Reed. |

Cut at picture **450**, stereo frame **360000**, without dissolving or retiming. Total 1,050 pictures, 840,000 stereo frames. Seed-zero PCM s16le SHA256 `46731b080abf4beadb5b9042fb2d3122815be598c1ff0801016ff60d292d051a`; WAV `ecec12becb7f2c5f68b2cf9c2ab326fbf44cf50b9e343d576dd75a229d1edebd`. Use only the first 10,560,000 frames of the Machine render. Check `dispatch-2100aa2c6-inputs.json` for full-wave and table digests. The camera also checks the score against its bus and the complete event map against a canonical hash.

* **07.** Collector takes G, B♭, A at 8550/8569/8575. Drawbar takes G, D at 8600/8613: use chord roots, not four calls. Dispatch answers D, F, G on the fifth, third and first cars at 8625/8650/8663. The fifth car and the two hands meet again at 8675. Integrate the inverted Uncouple lanes across each exposure; use Lurch for print displacement and Wind, Door and Valve for the light and suspension. Return the five heads to level before the change of room. Outside this shot, `Depart` uses Punch with the v27 bus, including Fare and the wet glass.
* **10.** At 4000 the two bars of six Axle strikes travel along the columns. The D on Quench at 4003 is handed to Reed at 4103; the lower Quench rises at 4141 against the second fall. Read those three bends from the note envelopes, not the chromatic grid. At 4200/4219 Reed has G and B♭; 4225/4250/4263 give A, G, D to Quench, with a fracture opening in each successive pane. The high D, F, G at 4300/4325/4337 now belongs to Quench. The centre reflection turns upright and crosses the surface. On Tubs at 4363 all five flash cold together. Four descend, one rises; leave the impossible sixth traveller standing there. `Arrive` otherwise uses Station, not a composite of the other Machine studies.

`paternoster.py` builds 207,948 triangles of figured passengers, fluted cars, pistons, pipes, shaft indicators and arches plus 10,880 triangles of curved windows. The five riders use the cowl, fluted mantle and case from Diadem with separate postures and reached hands. `elevator.vert` deforms the same assembly for a 2048×1536 shadow pass, direct view and reflected view. The centre passenger alone can break the reflection plane. `belljar.frag` refracts the developed metal through the five separate shells; `lockgate.frag` resolves the paper screen or water ripples with half-float history. At 720p the two working plates are 1600×900. Reset both room and shutter at the handoff and cut the shutter again at 4000 and 4200.

`callbutton.py` projects the moving lamp rims at the note times into a 640×360 decode. Check each strike against its previous exposure (the four neighbours on the 4200 camera cut), fit all five amber centres on both sides of the join and track the red figure rising from the pool. With `--reprint`, independently regenerate seven short strips with pre-roll on software EGL. Compare 34 frames at 320×180 with the AVC, allowing a mean absolute RGB error below six per frame. Check the two plates and shutter for non-finite components. Without that flag, no GL context is needed.

## Actinic · Dead Man’s Switch, 02v39

In Fuse the radiograph retains an older performance of the hand. Here the second exposure has a life of its own. Stay close enough to see the ribs through a wing, pull out until both sets of leads are taut, then watch what leaves the plate on the last three high notes.

Use the pin and environment in Rebuild. Start from the repository root with a fresh `$T` outside Git, or omit the snapshot command and point `$T` at a checked r04 folder with a fresh output path.

```sh
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$T" --pin "$PIN" --cues "$D/r04.json" --tracks 2
python3 "$D/actinic.py" "$T" "$T/actinic.mp4" --width 1280
python3 "$D/flight.py" "$T/actinic.mp4" "$T" --reprint
```

The 1,108 pictures at 60 Hz are zero-based bars `[102,114)` on r04, not 12 times a rounded bar. Song pictures `[9415,10523)`, stereo frames `[7532000,8418400)` at 48 kHz, seed zero. Plan `916f2d1b1a5c8480` on `1492a0979`. Raw stereo s16le SHA256 `da533c47edc5ca50974b5828d7ee1e4927d4f313ef902ff3dd82f41b52e9c401`; assembled WAV `4d7bd9d22e9568add0c990e989eb45fb406142cb78c78170869cb04b5c9caa77`. The usual `r04-inputs.json` check precedes the score and event checks. Neither the sealed mix nor the original album film changes.

| Song pictures | Camera and drive |
| --- | --- |
| 9415–9599 | `silverprint.Silver` on the warm negative. Keep its index, leads, contact and spring moving underneath the new shot. |
| 9600–9968 | Sixteen paired Windlass / Coupler notes alternate the wings and draw the leads tight. Use the signed rakefall on each note for the twist. Swarf roughens the edge and Hookline lights the combs. |
| 9969–10153 | The left side of the frame takes three Arc strikes, A–G♯–E. Drop into the paper negative between phrases. Shear L/R flap separately; the short RecoilSaw octave bend is visible in the folded wing. |
| 10154–10309 | Change angle. B–A–F♯ releases the three leads on the right. The scales shed upwards; the red exposure is beginning to slip. |
| 10310, 10321, 10327 | The high A–G♯–E answer. Bank the second print up and through the lens. The pinned one stays behind. |
| 10338–10522 | Return to the original relay on the nearest exposure of Hook 3. No afterimage crosses the cut. |

`bombyx.py` builds a 2048×1536 plate of discal cells, branching veins, capillaries and sensory dots (seed 215639). The four separate sails have 177,408 triangles. The 43,500 body triangles include ten abdominal segments, a coiled proboscis, internal ribs, six legs, antennae with 216 individual branches, and 2,100 guard hairs (seed 29156). The costal scallops and tail tips deform in three dimensions; the engraved linework, scales and eyespots move with the membranes. No borrowed geometry or textures.

`imago.glsl` supplies the pose to the silk, body, wire and powder passes. Use two 1920×1080 additive half-float plates at 720p. The second is a separately posed specimen, not a translation of the first bitmap. Only the positive has wires and 6,700 loose scales. `fixer.frag` combines them with the live X-ray from `silverprint.py`, changing chemistry and suppressing shutter memory on camera cuts.

`flight.py` reads the decoded sides of the film on the last eight Coupler strikes and all six Arc strikes, the paper reversal, and the separation and disappearance of the red exposure. With `--reprint` it also builds four independent software-EGL strips, checks the light buffers for non-finite values at key poses and compares 53 frames to the encode at 320×180, including the complete escape. The per-picture mean absolute RGB error must stay below six levels. Omit the switch to check a print without a GL context. Unit tests: `python3 -m unittest discover -s "$D"`.

## Effigy · The Bell Foundry, 04v38

A face takes shape under four alternating stamps. Look away from the face and the feathers lift. At the second bell plate the raised casting gives way to the hollow that made it. The hollow opens its eyes; gold runs upward. The next cut goes back underneath the city.

Use the r04 pin, environment and repository working directory under Rebuild. `$T` is a fresh directory outside Git; a checked full r04 snapshot also works in place of the first command. No external images, fonts or downloaded models.

```sh
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$T" --pin "$PIN" --cues "$D/r04.json" --tracks 4
python3 "$D/effigy.py" "$T" "$T/effigy.mp4" --width 1280
python3 "$D/assay.py" "$T/effigy.mp4" "$T" --reprint
```

Seed zero, `1492a0979`, plan `c7f2f51baf33c2a6`. One continuous excerpt: zero-based bars `[58,68)`, pictures `[6960,8160)`, live stereo frames `[5568000,6528000)`. Exactly 20 seconds, 1,200 exposures. Raw stereo s16le SHA256 `e37dbef1c36af1f0af99f14f5459849d4d4dfaebfe044360245fe2c25f2f8327`; assembled WAV `833e0f05917417cb88fff4c62104cc2df6875ef3e521bac4f691390d15255fcb`. The shot uses `r04-inputs.json`, a separate digest of the note list, and the score that produced the table. The new camera delegates to `nodes.Filings` outside `[7200,7920)`, including both anthems. Do not change the r04 album print to try the study.

| Song pictures | What to watch |
| --- | --- |
| 6960–7199 | The last four seconds of Roll. Keep the original bell and camera. |
| 7200–7439 | Pull back from the left seal. A C B E rotates one place each bar. Every fourth visit to a corner completes that quarter of the mould. |
| 7440–7559 | Six Taper attacks seat the leaf. Follow the signed curl through each note, not just the transients. The only Clapperhead blow at 7530 lights the whole network. |
| 7560–7679 | Bowedrim's push heats the seams at the mouth and eyelids. Stay close during the release. |
| 7680–7919 | Reverse the relief and clear history on Bellplate. Wire and Flame take opposite sides. Each Weight stroke moves the camera closer. |
| 7920–8159 | Return to the standard suspended city before the anthem. |

`burin.py` engraves four channels of line, recess, fracture and stud detail (seed 41738). `gesso.frag` builds two 3072×1920 half-float atlases, with a sculpted face, fluted veil, feathers, beading and gold settings. The 307,520 triangles of the die receive the same deformation for the 2048×1536 light view as for the camera. `orant.frag` uses the finer relief gradient for bronze, verdigris, slip and cut gold. The eyelids and tears are shaded in the coordinates of the die. `funeral.frag` takes depth and light from the 1600×900 stage, with a short shutter reset on each new cut. The rising streams and the cracks are choreographed, not a fluid or fracture simulation.

`assay.py` independently projects all twelve strikes in the three full wide bars onto a 640×360 decode. Opening and closing moves deliberately crop some seals. Check the same patch one frame earlier, count hot veins at Clapperhead, then measure the two eye apertures and the rise of the two gold trails. `--reprint` also regenerates four short windows around the cuts and the hammer on software EGL. Allow ten pictures to prime shutter history; compare 28 frames with the decode at 320×180, mean absolute RGB error under six levels per frame. Omit this switch to inspect the encode without re-rendering. Run `python3 -m unittest discover -s "$D"` as well: the tests cover all six rotations, the pressure and curl envelopes, die winding and negative controls.

## Diadem · The Last Machine, 10v36

The wire comes out of the rolls as a three-strand loop. On the other side of the bore the passenger is still holding a case. A short study on `3d2858e22`; not an album lock. Use a new `$T` outside Git and the environment and executable under Rebuild.

```sh
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$T" --pin "$PIN" --cues "$D/diadem-3d2858e22.json" --tracks 9 10
python3 "$D/diadem.py" "$T" "$T/diadem.mp4" --width 1280
python3 "$D/strike_check.py" "$T/diadem.mp4" "$T"
```

Keep 09v5: even a solo station performance starts with the integrated handoff. `diadem-3d2858e22-inputs.json` seals both WAVs and tables. The 10v36 source is the first 10,560,000 stereo frames of the seed-zero render; drop the four seconds beyond the live plan, not the release inside it. Use one unbroken WAV through Anvil, Crown and the return to Station. Pictures `[2400,3400)` are stereo samples `[1920000,2720000)` at 48 kHz. The 800,000-frame excerpt has s16le SHA256 `a2b40cf338cfe582cfd8503f177180ceb19625f25f9f9467176a483c16d67721`, WAV `733f3e7a5c3d36f1039ea099c80992847baaa33044d3bfa41f2d546275fb7ec5`. Do not paste in the end of Winding: only the first 400 pictures' worth of audio agree with v35, and samples still differ past 3200.

| Song picture | Direction |
| --- | --- |
| 2400–2799 | Rebuild Anvil from the new score using the same drawbench. The mill winds down; follow the vertical cable into the next shot. |
| 2800–2899 | Fall in from the side. Mandrel's held F bends the wire at six points. Lean and the two cuts in post-distortion gain change the light, not the shape. Axle fires the second and fourth blade pairs at 2819 and 2850. |
| 2900–2999 | Recoil takes the bend, the other three pairs close on Mandrel at 2900, 2938 and 2962. Track across the opening until the two tunnels align. |
| 3000–3099 | E F B♭ B low B, up one octave from Flick. Score times round to 3000, 3012, 3031, 3038, 3062 on Axle. The two high pulls tilt their own blades separately. |
| 3100–3199 | The last open bend. Ripcord drops an octave against the four Tubs attacks at 3175, 3181, 3188 and 3194. Close in. The passenger overturns faster than the camera. |
| 3200–3399 | Cut to the upper station without borrowing shutter history. This is still inside the larger Crown section. |

`aureole.py` reuses the lathe and tube tools in `capstan.py`. Ten sliding blades in five opposed pairs, ten reaction masses with twin rams and fin stacks, three 97-turn lays, six receding arches and a pleated coat. 340,854 vertices, 226,796 submitted triangles. One deformation for colour and the 2048² shadow map. `aureole.frag` shades scoring, interference colour and reflected strip lights; `vespers.frag` lights the far end; `cinder.vert` and `cinder.frag` draw 4,608 drifting flecks. At 720p the new shot has a 1600×900 half-float plate. `nimbus.frag` integrates a backlight up to the first visible surface and resolves the reflected water, scatter, shutter and moving mask. These are art-directed approximations, not a physical furnace simulation.

`strike_check.py` projects the blade flats onto a 640×360 decode, using the note times, **not** the peaks of a brightness trace. For each pair compare both 13×13 patches with the same screen coordinates a frame earlier. Also check that the amber and blue wires both darken in their gaps, then locate the red scarf on opposite sides before and after the turn. Fit angular harmonics 1–12 to the visible cyan wire at 240 azimuths. The sixth mode measures the bend independently of the centre drift, perspective ellipse and fine ripples. On the 720p proof, the median amplitude on the analysis raster is 14.55 pixels at the high point (2949/51/53), falling to 2.75 (2972–2974). The weakest of twenty blade rises was 44.82 levels. The bright collar stays near the centre, so use red saturation rather than brightness to follow the loose cloth.

## Hackles · The Hounds Are In, 03v27

An alternate shot through Corridor, **not** an edit to r04. Reuse the Winding snapshot above, or restore only 03 in a fresh directory outside Git. Use the pin and environment under Rebuild. The shutter, pre-roll and output of the following commands require no live service or GPU.

```sh
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$T" --pin "$PIN" --cues "$D/drawing-526175fa2.json" --tracks 3
python3 "$D/hackles.py" "$T" "$T/hackles.mp4" --width 1280
python3 "$D/pawlcheck.py" "$T/hackles.mp4" "$T" --reprint
```

Song pictures `[5680,6880)` at 60 Hz, 20 s. Unaltered stereo s16le at 48 kHz, samples `[4544000,5504000)`, SHA256 `1b0040e4f6a7f5ef3808dcc3b4cb626d02ed8fb46c5ea84e3088a4eb14531727`; excerpt WAV `9da92fd480686d3c44abcff173f23b195367d573403dc616d099a7d0c2c405da`. Use the existing plan `e48bcced450a75d0`, seed 0 and the 03 row of `drawing-526175fa2-inputs.json`. The inherited Corner driver checks the score hash and canonical events before reading the expression tokens. Outside `[5760,6720)` delegate to Fence, including the submerged Pursuit turn and the wire. The album master and standalone Hunt and Winding cameras do not change.

| Picture | In the study | What moves |
| --- | --- | --- |
| 5680 → 5760 | 0:00 → 0:01⅓ | Behind the severed wire, the pack shrinks to the gap. Cut into one animal’s mouth. |
| 5778 | 0:01.633 | Fifteen Breath entrances. Use the grit, scoop and muzzle curves; the mist leaves the moving nose. |
| 5840 | 0:02⅔ | First of six A3/E3 Pack calls. Follow mouth and fall, not just gate length. |
| 5920 | 0:04 | Reverse the woodcut; turn the moon white. Knuckle hits on 5921, 5936, 5951. Alternate pulls on the two chains. Drag shakes the head; Padlock and Throat bend it against the chain. |
| 6160 | 0:08 | Come around the front as the call returns, until both leads pull wide. |
| 6400 → 6560 | 0:12 → 0:14⅔ | Close one iron slat on every Snap, from the two outer edges in. Sixteen at ten exposures apart, then twenty-two at five. Move in on one eye at the change of speed. |
| 6665 → 6666 | 0:16.417 → 0:16.433 | The last strike. Hold the skull still. In the pupil there is a second moon, one gate and a walker with a pennant. |
| 6720 | 0:17⅓ | On Pack’s first downbeat return to the original running shot; leave room for Fetch and Biteback. |

`wirehair.py` generates the head (seed 30727, 207,752 vertices, 256,670 triangles). Shape-preserving lofts, two ranks of curved teeth, braided tendons, an independently hinged lower jaw, a lamellar collar, 92 chain links, 11,940 tapered iron bristles. `jawbone.vert` deforms the same mesh for the 2048² depth and colour passes. `jawbone.frag` lays gold, charcoal and lacquer over the striated bone and works the fibres and reflection in eye coordinates. `wildwood.py` (seed 34403) cuts three independent parallax planes into a 3200×1536 RGB atlas. `briar.frag` lights the planes; `exhale.*` places vapour and falling ash in depth. At 720p `gash.frag` resolves the 1600×900 half-float exposure with a fresh shutter on each of the six cuts.

`pawlcheck.py` reads both ends of each blade on the decoded 640×360 image. The correct row must beat its preceding exposure **and** the opposite bank. At the end the red disc must surround a dark body and the light must not precede the cut. With `--reprint`, compare 37 pictures at 320×180 against fresh 720p exposures with shutter pre-roll. For four Pack calls, also reprint with the jaw pinned at 0.127 radians, everything else unchanged. Test only pixels that separate those two versions; the movie must be closer to the moving jaw by more than a factor of two.

On the native 720p print the weakest of 38 rises was 74.74 and the smallest margin over the opposite blade was 83.16 (red minus 0.3 blue, 8-bit scale). Maximum mean absolute RGB error on a reprint was 2.502. At 5870, 6035, 6195 and 6355 the moving jaw scored 2.18–2.52 against 74.84–100.39 for the locked hinge. The last 34 pictures before the return are quiet, not digitally silent: −60.3 dBFS RMS over both channels, against −13.5 dBFS for the next 80 pictures. Keep the decay.

## The Hounds Are In — r02

The whole song, not a loop. `kennel.py` builds the pack: 9,844 triangles per animal in 28 joint spaces, long ceramic shells on exposed iron, articulated teeth, seven tail links. `hunt.py` has 51 lenses/cuts and a two-link leg solve plus ankle and paw. `race.vert` instances the three skeletons. `shadow.vert` projects their silhouettes along the key light; the 1536² depth map is filtered over armour and water. `marsh.frag` makes the landscape from seeded texture and analytic silhouettes. `bite.frag` handles cel edges, burning ink, reflections, grit and gate bars; `shutter.frag` gives fast edges a variable exposure. No runtime asset downloads or typography.

One bar is 80 frames. Start clips on bar zero, end exclusive. The two picked parts operate different jaws; the heel pushes the stride, the rim kicks the lens, the high chain shakes the water. At bars 40–48 listen for Hare getting to Runner's note first: the second animal surges past its own shadow, then reverse the camera on the exchange at bar 44. When the picks disappear at bar 72, the pack stops in a cold passage. The bars drop during the snare roll. When only one traveller is left, the reflected hound has a bar to itself. Use `--bars 39 49` to test the swap with its entry and return; never give a partial test the full plate's filename. Motion history resets at the first frame of each clip.

## The Bell Foundry

Clock: 100 bars at 120 BPM, 12,000 pictures. The incised skirt, movable headstock, clapper, two hammers, wheel teeth, roof ribs, pouring lips and inverted city are generated by `casting.py`. No image assets. `cast.vert` drives the damped swing, two modes of shell distortion, the travelling metal, the split shell and a 2048² light-space depth pass. Each face of the bell carries its own centroid for the fracture, so the front can come away in courses. `cast.frag` chases the bronze in polar coordinates: a cut groove, a different alloy, changing roughness and a light under the rosette. `splatter.*` instances 3,904 streaks, sparks and points on the moving wavefront. `patina.frag` integrates shafts up to the first surface, gathers aperture samples and lays down the five colour treatments. Shots and bindings in `foundry.py`.

The mallets anticipate the two picked parts: don't start the stroke on the note. The other end of the blow sets the shell ringing. Inside, the districts answer Bronze, Mould and Rim; the note chooses the azimuth. Run `--bars 38 48` for the drop at 1:20. Two cuts inside the table entries revisit the footbridge at 1:26 and 3:08. They face opposite ways, and one passenger is missing. At the end the bronze breaks apart and closes down to an inclined sliver.

## Pleat · Gravity Knife 05v27, through Flick

Five taps open a paper fan; five more turn the same leaves over. The high answers set two little swallows free, then three. As the fan folds away a blue bird takes their place. The paper is cut apart under it, but the reflection of the passenger walks on. Use a new `$T` outside Git and the environment under Rebuild. The commands use the specific `bbad94915` score, not a new album lock.

```sh
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$T" --pin "$PIN" --cues "$D/pleat-bbad94915.json" --tracks 5
python3 "$D/pleat.py" "$T" "$T/pleat.mp4" --width 1280
python3 "$D/pivot_check.py" "$T/pleat.mp4" "$T"
```

`[34,42)` in zero-based bars, `[4708,5815)` in song pictures, `[3766400,4652000)` at 48 kHz. 1,107 pictures, 885,600 unaltered stereo frames. The excerpt WAV hashes to `c8635f4c8efeb535725f547becc64d0a3e9d0628e1ef29aaecbaf70221edd5a3`. The production input used the matching seed-zero master (9,304,615 stereo frames, raw s16le SHA256 `d689a504438998f3b00f6c17a5f4e1ca58535b8883af4a4bee17f6168f9cf301`). `pleat-bbad94915-inputs.json` checks the regenerated WAV, CSV, seed and plan; `fan()` checks the score and canonical note times before the camera can run.

| Song pictures | What moves |
| --- | --- |
| 4708–4984 | Keep the fall through Sky, including the four flights of primaries and two Counterweight notes. |
| 4985–5122 | Boot kicks the folded stack open a little further on each stroke. The camera stays on the paper. |
| 5124, 5141, 5167, 5176, 5211 | Detent E1 F1 B♭1 B1 B0 drives the pivot, moving the five leaves in order. Splinter bends up through the eyes of leaves two and four at 5145 and 5178. |
| 5262, 5279, 5306, 5314, 5349 | Turn the leaves over, one at a time. The three answers bend down through the remaining eyes at 5266, 5308 and 5354. |
| 5400–5537 | The stack closes the other way. Crack makes five slits as the original blue swallow grows out of the sheet. Cut to Shear at 5538. |

`fanleaf.py` builds the cut block in flat coordinates: scored paper, scalloped foil hems, seven ribs, tang, milled boss and three ribbons, plus the same 596 triangles of folded bird as `Sky`. Five instances, each 25,390 triangles before clipping. `pleat.vert` mounts each rosette and the bird it releases on the same hinge. `lacquer.frag` cuts the holes during the 2048×1280 shadow pass as well as in the colour pass. The reverse has a separate pattern. `washi.frag` prints overlapping waves and a sun; `overprint.frag` shears the top register, lets the witness in the water turn back and uses a shorter shutter than Sky so the high answers stay legible. The fan is sampled at 2560×1440 for the 1280×720 delivery. Outside `[4985,5538)` the camera delegates to Sky; no state carries across either cut.

The print check follows the brass pin in the decoded movie. All ten onsets must brighten it, each leaf must change from dark to light and the final slashes must reach the left margin. In the first print, minimum rises were 56.56 and 47.97 mean RGB levels respectively. The sampled margin went from 0 to 2,668 red pixels. These are response checks, not hardcoded pixel hashes for one driver.

## Gravity Knife

84 bars at 104 BPM. `fold.py` makes a double-sided paper swallow from 596 triangles with a pair of streamers and 14 primaries per wing. No bird loop: strikes feed damped oscillators for the two wings and the wire; a separate integrated clock pulls the world past the bird. The flock is instanced from the same pattern with different phases. `ridge.frag` cuts the ridges, reed thicket and waves in layers. `swift.*` folds and lights the paper. `shear.frag` separates the colour plates, mirrors them in broken facets, opens a real aperture in the knife silhouette and changes the frame itself. `knife.py` has the 47 shot entries. Sample the camera at the centre of each exposure so the shot boundaries agree with the nearest-frame bar cuts. Start each new sheet with an empty shutter history. The audio clocks are untouched.

In the 720p edition, follow the water rather than the bird. At bars 14, 27, 42, 48, 54 and 66 (zero-based) the lower sheet is a second render, not a screen copy. At first it trails by half a beat. Sometimes the lead swallow simply isn't there. It comes back half a beat ahead, then a whole beat. The mountains and sky stay in sync. The two clocks come from the same 60 Hz table, so even a still drawn out of order has the right reflection. The engraved lines belong to the unfolded paper; foil goes out of focus with distance. The reflected image separates at the bevels of the ice as Knife and its damped recoil take turns catching the edge.

At 1:50 the knife stays level and the two horizons slip past one another. By 2:09 the kit and the flock have left the screen. Follow the sustained Knife note on the line, the two weights falling away from it, then the clipped strokes on the return. `--bars 55 66` includes both sides of that change. The three low Drop notes in Wings increase the flying paper. Don't place a graphic over the empty bars.

## Minefield Disco

112 bars at 136 BPM, 9,487,059 stereo samples. `masque.py` builds the costume from scratch: 15 joint frames, 8,184 triangles, bevelled boot soles, five articulated-looking tips per hand, double-jointed limbs, a tiled helmet in two shells and an optical core. `steps.py` scores ten two-bar movement phrases. Solve the wrists and heels against those beat paths, with kicks and spring notes driving the hips, the two guitar parts throwing the hands and the backbeat snapping the wrists. Work the left flank in canon. `disco.py` cuts 62 setups, from the ankle to the ceiling. `mirror.*` draws two different performances about the mirror, `club.frag` traces the set, the bank of moving lights and the pressure plates. `fallout.vert` throws mirror shards from the nearer grounded foot using note times, not a periodic particle loop. `lens.frag` integrates highlights, splits the negative, retains silver in the first run and solarises the second; `night.glsl` is shared by the passes.

Watch `--bars 46 58`: the reflection, which was late, now performs a bar early. Hold the real skeleton when the band drops out at 1:24.706. Keep the spring and rim moving underneath. Roll the frame back on the last bar before the return at 1:38.824. Later the helmet starts opening and the wires above the stage tighten. Watch the people who aren't dancing.

### Moulting · Minefield Disco, 06v38 on r04

The lead sheds a helmet in the earlier Silver insert. This time the *room* sheds its mirrors. The floor closes around the dancer, bursts, then closes around the reflection alone. `Bauble` extends `Splinter`, retaining the earlier 504 mirrors and the reflection's one-bar lead. The original `disco.py` and `tessera.py` entry points do not select the new sequence. No new soundtrack, rig bake or album lock.

Use a fresh `$T` outside Git and the pin and EGL environment in Rebuild. For an existing verified r04, skip the snapshot command and point the input at r04, keeping the output separate.

```sh
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$T" --cues "$D/r04.json" --tracks 6 --pin "$PIN"
python3 "$D/moulting.py" "$T" "$T/moulting.mp4" --width 1280
python3 "$D/silvering.py" "$T/moulting.mp4" "$T"
```

The excerpt uses song pictures `[9741,10800)` (bars 92–102, zero-based), 1,059 at 60 Hz. Start at stereo sample 7,792,800 and keep 847,200. The assembled PCM WAV SHA256 is `4ad128e0616a974ff8f856140d5d54ad2031a9904844a374eae75f7a529e9a5b`. In addition to checking the r04 audio and table, `company` hashes the canonical event list. The 720p print uses a 2560×1440 stage, 14,400 kbit/s VBV ceiling and the existing 60 Hz shutter with history cleared at the cuts.

| Song frame | Excerpt | Action |
| ---: | ---: | --- |
| 9953 | 3.53 s | Ten Click attacks run a fracture around the disc. Five descending Toms lift successive rings. |
| 10165 | 7.07 s | Hold on one dancer. Four Neon attacks cup the floor; the six remaining notes turn it. Four Beam replies part the front. Sidekick checks the left at 10429, right at 10535. |
| 10588 | 14.12 s | Both feet. Cut low and throw the glass past the camera. The Spring notes start pulling it back underneath the floor. |
| 10694 | 15.88 s | Drop the colour to blue. The last dancers are free; the lead's reflection is not. |

`cells` clips jittered sunflower sites against a 144-sided disc and their neighbours' bisectors. Each of the 1,224 cells has a face, bevel, edge and back (44,280 triangles total). `bauble.glsl` transports the local frames to an equal-area spherical cap. `glitter.vert` projects light from those same facets onto the floor. `facet.frag` resolves refraction and colour separation from a clean plate of the independently posed dancers, not a recursive sample of the glass. Shadows and glints are approximations, not offline ray tracing.

`silvering.py` decodes the print, checks the light change on the ten clicks, five drum strikes and four Beam attacks, and compares new edge detail outside the left and right rims at the two checks. It also checks the crown, the final half-second below the floor and the four cuts. Compare isolated 720p frames 117, 5012, 5390, 9901, 9952, 10800, 11200 and 11769 with `Splinter` at the same supersampling and reset history to check the surrounding film.

## Dead Man's Switch

The switch is a radiograph, not a surface render. `phalanx.py` poses the wrist, carpus, thumb and four articulated fingers, runs the flexor wires around them and returns the index position to the relay. Behind it is a second hand exposed separately. The shutter sometimes shows both prints at once. A spring follows the contact to a stop; the bypass and tripwire voices fork an arc through the gap. `dose.vert` and `dose.frag` accumulate crossed filaments, the soft envelope, the walls of the bones and the second exposure in separate channels. `developer.frag` moves the slit and prints the result as positive film or a warm paper negative.

`relay.py` runs at 156 BPM for 128 bars. Try `--bars 52 70` for the hand letting go. Look at the two exposures as the song cuts out around 1:32.3. See which one came back at 1:44.6. The last bar releases the contact again.

## Screening a different performance without changing the release

`python3 compose/chirpers17/vis-gen/conform.py CUES.json` prints a read-only camera plan with the Python standard library alone. For 06v38 it selects `moulting` and screens both the helmet and floor sequences. It compares each score, plan and version with r04 and the separate `d419064e1` studies. The 120 section records and all song boundaries must still match. `screen_local` and `screen_album` are half-open 60 Hz picture ranges to review, **not** an instruction to splice a new excerpt over a different performance. The chapter grid uses the same `album.cuts` as the master; audio stays on the absolute 48 kHz sample clock. This selects proposed alternate cameras, not a history of the released album. In particular the pivot is a study for 09v4 only; on 09v5 use the wings instead. The two edits occupy the same time.

On `d419064e1` the five changed performances are 03, 05, 07, 09 and 10. For 01/02/04/06/08 evaluate the proposed visual changes separately even though the scores are unchanged. A null camera requires a new decision, never a silent fallback. A new Flywheel needs a fresh Blender evaluation, not just a new soundtrack. If Teeth changes, recheck the two halves of the shared handoff even when Machine itself has not changed. No new album lock is implied.

## Piston · six lightning conductors

10v34, isolated from the original Machine and the 10v33 Return. Build the 09v5 bus too: the opening exchange consumes the last four hundred pictures of the bridge, even when screening only `[1500,2100)`. `$T` must be a new directory.

```bash
python3 "$D/snapshot.py" "$T" --pin "$PIN" --cues "$D/piston-2f62fd834.json" --tracks 9 10
python3 "$D/discharge.py" "$T" "$T/piston.mp4" --width 768
python3 "$D/flashover.py" "$T/piston.mp4" "$T"
```

The two people on the road see the high answer from Restart take over the whole sky. In bars 16–19 (zero-based) the blue upper register plays four strokes. Amber steals the first and third. Then three from above, three from below. At the missing fourth, Recoil picks out the six intervals of Teeth at four times the speed. The attacks come from seed-zero PCM sample positions rounded to pictures; the bend curves change plunger travel and Bleeder rings both braces. `leader` subdivides a 3D path with a fixed seed every other picture, splits it into four branches, and fits chamfered links along the path. `plasma.glsl` lights the road, insulators and spectators from six local sources. Compare the entrance and exit with `Station`: shutter history resets on both cuts. `flashover.py` projects the travelling electrodes into the decoded picture and checks the on-frame luma rise at all 20 strikes.

## Black Mass Transit · a punched fare and the wet passenger

This is the separate 07v26 study on `d419064e1`, not a change to the locked print. Make a fresh `$T` outside Git and use the same pin as Rebuild. The inputs file locks only 07. Use the same cue sheet as Glass / Return, not a later live score. The excerpt includes one bar before the punch and one after the wet window; 750 exposures, 600,000 live stereo frames at 48 kHz.

```bash
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$T" --cues "$D/glass-d419064e1.json" --tracks 7 --pin "$PIN"
python3 "$D/runaway.py" "$T" "$T/fare.mp4" --width 768
```

`runaway.wind` checks the five notes and the accelerating 42, 33, 24, 15 tick gaps at 48 ticks per beat. It integrates the two stop lanes across each exposure and samples the opposed pitch curves of Flyback and Relief directly from the score. The stamp uses the real attack times, not evenly spaced animation keys. Three earlier whistle calls feed the stock. In `fare.frag` the counter-rotating rollers and shoes work over a strip of guilloché paper. Each cut exposes the moving train underneath, through the existing intaglio lens. The rosette carries a pale cut-out in front of the eclipsed sun. The last black figure turns on the third whistle. The first four punched figures drop away as the paper feeds; the last hangs from the upper jaw. That die uses the same passenger negative as `condensation.py`. At 2:05, cut to the empty window. Let the figure emerge in the condensation; no new cut or further perforations over the long Boiler notes.

## Black Mass Transit

156 bars at 144 BPM, **three** beats to a bar. `plates.py` draws six glass negatives: locomotive, carriage, skyline, viaduct, station roof and two passengers. Values, light, vermilion and coverage are separate. No type or bought imagery. `palace.frag` sets the layers at different depths, turns the wheels from distance travelled, drives the rods from the same crank angle, lights the windows and adds the steam, blown scale and reflection in the glass. For the view out of the tail window, project the spacing of the ties and tunnel ribs in depth. `intaglio.frag` misregisters the red, crosshatches the half-tones, then exposes the print through an iris, slit, triptych or reflection.

There are 64 camera setups in `transit.py`. One quarter note = 25 pictures. Wheel, Bogie, Piston, Shoe, the two guitars and the low band pull the scenery; Hammer kicks the camera. The boiler and chapel light the windows. Cut `--bars 56 64` for the transfer. One of the two leaves the platform before the shot rolls through 180 degrees. At 2:05 the iron stops. Look at what keeps moving in the window. The last shot holds on the person who missed the train.

## Rime · Nothing Turns, the twelve bars of No Air

On 08v38 the print arrives before the hand. When the hand pulls away, the passenger is still inside the print. **One take** between the hollow gong and the full-band return. Use the pinned environment under Rebuild. `$T` is a new directory outside this repository; an existing sealed r04 also works in place of the snapshot command.

```sh
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$T" --pin "$PIN" --cues "$D/r04.json" --tracks 8
python3 "$D/hoarfrost.py" "$T" "$T/rime.mp4" --width 1280
python3 "$D/contact_ice.py" "$T/rime.mp4"
```

The study takes bars `[58,74)` (zero-based), pictures `[5093,6498)` at 60 Hz. The bar grid rounds **absolute** 48 kHz samples to picture boundaries. Stereo `[4074400,5198400)` gives a 1,124,000-frame WAV, SHA256 `ea6060bfcb60db06d33777ee013b403251eec99f81054ac7d336cad5bfdc468d`. No retime, fade or other musical alteration. The study checks the sealed mix and table plus a separate canonical event digest. The only new shot is `[5268,6322)`; `Breath` delegates to `Ruby` otherwise, including Highwire. No depth or shutter history carries over at either new cut.

| Song frame | Picture and performance |
| ---: | --- |
| 5268 | Open out to the lock. Glass seeds 23 crystals; pitch chooses a direction, velocity influences advance. Intake fogs the pane. |
| 5620, 5707, 5795, 5883 | The four Wire notes clear the pads in sequence. Follow a single fern in close, pull back to see the print. |
| 5971, 6059, 6146 | Three Swarf attacks bring a second hand into registration. Low and high Toms flex opposite sides; Clutch lights the bones, recalling the relay in Dead Man's Switch. |
| 6234, 6240 | Two kicks with the guitars. A blue fracture at the ring finger, an amber one at the heel. |
| 6256 → 6322 | Last Intake pulls the hand away. Keep the mark, let motion die away, then cut on Chain, **not** the double stab. |

`frostwork.py` draws six primary axes with paired side branches and a separate fracture network. Each prism segment has a start time, end time, width and face orientation. A depth pass retains the tallest ridges (56,700 segments on 4096×2400; 1,331 fracture segments on 2048×1200). `rime.frag` gates each texel by its own age before interpolating, so a branch cannot leak into its own future. This is deterministic procedural growth, not a thermodynamics simulation. `palm.frag` builds two fields: tapered, curved digits with friction ridges and palm folds at 1536×2048, and projected cortical thickness with flared joints at 768×1024. Only the latter hand moves; the condensation image is attached to the glass. `sump.frag` and `silver.frag` use separate compile-time variants for the view inside the lock and the close lens. At delivery size the refraction and lighting pass is 1920×1080, reduced to 1280×720.

`contact_ice.py` checks cold → warm → cold in the pads, two opposed local rises (a uniform flash fails), black dropouts, repeats, the last 18 quiet exposures and the return cut. In the decoded 320×180 probe the first strike rose by 70.72 left / 57.72 right, the second 10.12 / 66.67. Median motion in the hold was 0.69 RGB levels; the return changed 46.18. The original release is separate.

## Nothing Turns

162 bars at 164 BPM, 11,379,512 samples. `turns.py` takes a 20-channel score from the bridge. Shoot from 13 positions, including inside the catching teeth. `sump.frag` projects a ray through a stack of independently driven frames, seals and bosses, then traces the view from below the waterline for the return path. The iris blades stay in register even when the housing moves. The kick drives the throat, Clock and Clang catch the milled edges, the strings light the two banks of wires. `silver.frag` reads depth for close focus, collects horizontal flares and limits the step per pixel.

`--bars 56 76` crosses No Air. The room loses its momentum at 1:27.8. The Glass notes choose the fault in the window; the person behind it starts to stoop. Watch the reflection from 1:39.5. Then the two sets of drums pull the catch back into place. The seal is almost shut by the last look at the other side.

## A Thousand Teeth

`quill.py` makes one curved enamel blade with a bored pivot. `fang.py` draws 1,000 instances in both the shadow map and the camera. The two combs answer Upper and Lower independently. The same blades form two pairs of wings, a double spine, a crown with an empty socket and two smaller rotors. `flock.vert` and `flock.frag` light the edges and cut the groove, `roost.frag` exposes the eclipse through them. Look across the middle when the flock breaks apart at 2:13⅓.

126 bars at 144 BPM, 100 pictures per bar. `--bars 36 37` for a single wingbeat, `--bars 80 89` to cross Glass. The last 400 frames use `teeth.frag` and the same distance origin as `exchange.py`. Integrate in double precision from the original CSV. If both prints are present the rough uses the continuous bridge for the overlap. With only `fang-01` the whole ninth song plays.

## The Last Machine

The last station is built twice. In `pylons.py` the towers, pistons, their return lines, the travellers and five nested rings are instances of one chamfered casting. No random frame-to-frame scatter. The upper station follows the performance. The lower one starts with it, leads by half a beat in Stall, then leads by a beat by Return. The cameras in `machine.py` cross the deck at the end of Stall. The shadow map's light crosses it too. The two halves of the same frame are no longer in the same time.

`station.vert` transforms each casting into both camera and lamp space; `station.frag` uses the light depth map, scratched metal, edge reflections and animated windows. `abyss.frag` integrates occlusion, light shafts, lens scatter and the shutter. Use `--bars 40 48` to check which traveller moves through the road. Listen to the spaces at the very end (`--bars 128 132`): four, three, two, one. Vice L drives a mechanical iris, one detent per attack; never keep a free-running camera move through these gaps. The first attack lands just before the bar, so round event samples to the nearest picture.

Render with both buses even for a solo. The first 400 pictures pick up the integrated distance of `exchange.py` from 09, not zero. The manifest pins **both** plans and mixes. With a valid `teeth-01` the album uses the 800-frame handoff once and skips 400 source pictures of `machine-01`. Without it, the two standalones already contain their halves.

## Kill the Flywheel · the third crossing (alternate Coast)

Use this only with the 01v26 plan and the 120-bar rig below. `undertread.py` keeps the two travellers on the landing. A third set of footsteps crosses the wet floor without a body. The two notes of each of Finger's eight pairs depress heel and toe separately. When the nave rolls over, sixteen Shell attacks on two pitches draw water **in** from opposite sides. The timing offset is deliberate: a crest reaches its focus on the attack, not one beat afterwards. `ignition.py` and the released r04 film keep their original outward wakes.

`Cistern` superposes three wave responses sampled at 60 Hz. Each is a 192² patch on a 32 cells/m grid, a damped five-point wave stencil with Courant number 0.49. The contacts are rounded heel, oval toe and a circular strike. The table holds 100 exposures for each shape. One 192×384 RG32F upload per exposure carries height and oil coverage, not normal maps. `meniscus.glsl` takes the slope and curvature after adding the waves, deflects the ray through the original reflected scene, and approximates interference in the oil at three wavelengths. It's a linear height field and an artistic light model, not a full fluid simulation. There is no frame-to-frame simulation state: rendering a frame alone gives the same disturbance as seeking through the whole passage.

```bash
# After the full Blender rig was evaluated on r04, with $D and $R as in Rebuild.
python3 "$D/undertread.py" "$R" "$R/third-crossing" --software --width 768 --stills 6608 6654 6773 6810 6892 7006 7029 7213 7247 7297 7395 7612
python3 "$D/undertread.py" "$R" "$R/third-crossing.mp4" --software --width 768 --bars 68 76
```

## Kill the Flywheel · full print

`flywheel.py` evaluates all twelve pieces through 120 bars. In Sky and Burn, the rotor, inverter and escapement come out of their seats on separate Blender curves. The surface pass in `lathe.vert` tears them out of register. `bloom.frag` alternates carbon, two-colour relief and hot metal. Watch the notched key turn edge-on in Slip: the same profile already hangs over the submerged stairs in Coast. The restarting mill exposes the barrel in cold pulses in the gaps between the notes.

The full renderer passes the same deformed 227,108 triangles through the camera and a 2048² light map. The slit moves across the turned faces; the grain directions give the two axes of the specular highlight different widths. In Coast, the Shell pitch chooses which bank launches a wake. The inverted stairway catches the wake before the restart. For a timing proof, use `--bars 75 78`: the first Inverter attack starts inside picture 7394, the last picture of the water. Round to the nearest exposure *before* selecting the attacks. It must light 7395. One, two, three, four catches move the inspection lamp a quarter turn per note in the next four bars. The afterimage decays while the lamp stays put.

The optional 16-bar `print.py` test is **not** the full film. Use a separate `wheel-test` directory. `ignition.py` checks the 120-bar rig against the sound and bus, takes Coast from the same song grid and prints `mill-01`. `rough.py` uses that instead of both `ignition-01` and `coast-01` when present. A new plan needs a new rig, even if the head sounds identical.

## Rebuild

From the config root, using a new output directory `$R` outside Git. `snapshot.py` reads the scores by full Git revision, never from the working tree. The default `r04.json` is Eco's 48 kHz cue sheet for `1492a0979` (01v26, 03v25, 09v4, 10v29). Use `--cues "$D/r03.json"` for `3157902cf` or `--cues "$D/r02.json"` for `e69da0a2d`. All 120 section timings are unchanged. Against r03 only 01 and 10 have new signals. Brush, Beacon and Tow drive the clamps, axial travel and side lighting in Brake. Pinion knocks the upper ribs loose by pitch in Crownfall. Rebuild the bridge on r04: even before Crownfall, normalisation changes every Bite value in the first 400 pictures of 10. Only the 09 half stays identical. For all three, `$PIN` is the `chirp-2af04649` executable. For Hounds alone use `--tracks 3`, then run only `hunt.py` below. `inputs.json` records the exact binary and signal hashes. For these revisions `snapshot.py` also compares every selected audio and control table to the respective `r??-inputs.json` and fails on a mismatch. Use `--reuse OLD_DIR` only for trusted bakes from the same binary. Expect small GPU/codec differences on other systems. Blender 5.2, Python with ModernGL, Pillow, NumPy and SciPy (correlation checks), EGL and FFmpeg with libx264 and photosensitivity. Use an available EGL device; on shared AMD pass the matching DRM device guard. No GPU reservation is implied by these commands.

```bash
D=compose/chirpers17/vis-gen
python3 "$D/snapshot.py" "$R" --pin "$PIN"
python3 "$D/album.py" "$R"
blender -b --factory-startup --python-exit-code 1 -P tools/visblender.py -- "$R/bus1" "$R/controls.blend" 2
blender -b --factory-startup --python-exit-code 1 -P "$D/flywheel.py" -- "$R/bus1" "$R/wheel-test" 16
gpu=(--device "$DEVICE" --guard "$DRM_DEVICE")
python3 "$D/print.py" "$R/wheel-test" "$R/bus1" "$R/ignition-01.mp4" --width 1280 --ss 2 "${gpu[@]}"
python3 "$D/exchange.py" "$R" "$R/coast-01.mp4" --coast "${gpu[@]}"
python3 "$D/exchange.py" "$R" "$R/teeth-01.mp4" "${gpu[@]}"
python3 -m unittest discover -s "$D"
blender -b --factory-startup --python-exit-code 1 -P "$D/flywheel.py" -- "$R/bus1" "$R/wheel" 120
python3 "$D/ignition.py" "$R" "$R/mill-01.mp4" --width 1280 --ss 2 --crf 19 "${gpu[@]}"
python3 "$D/relay.py" "$R" "$R/relay-01.mp4" --width 1280 --ss 1 --crf 18 "${gpu[@]}"
python3 "$D/hunt.py" "$R" "$R/hounds-01.mp4" --width 1280 --ss 2 --crf 18 "${gpu[@]}"
python3 "$D/foundry.py" "$R" "$R/foundry-01.mp4" --width 1280 --ss 2 --crf 17 "${gpu[@]}"
python3 "$D/knife.py" "$R" "$R/knife-01.mp4" --width 1280 --ss 2 --crf 18 "${gpu[@]}"
python3 "$D/disco.py" "$R" "$R/disco-01.mp4" --width 1280 --ss 1 --crf 17 "${gpu[@]}"
python3 "$D/transit.py" "$R" "$R/transit-01.mp4" --width 1280 --ss 1 --crf 19 "${gpu[@]}"
python3 "$D/turns.py" "$R" "$R/turns-01.mp4" --width 1280 --ss 1 --crf 18 "${gpu[@]}"
python3 "$D/fang.py" "$R" "$R/fang-01.mp4" --width 1280 --ss 1 --crf 20 "${gpu[@]}"
python3 "$D/machine.py" "$R" "$R/machine-01.mp4" --width 1280 --ss 1 --crf 19 "${gpu[@]}"
python3 "$D/inspect_cut.py" "$R" 10 "$R/machine-01.mp4"
python3 "$D/inspect_cut.py" "$R" 9 "$R/fang-01.mp4"
python3 "$D/inspect_cut.py" "$R" 8 "$R/turns-01.mp4"
python3 "$D/inspect_cut.py" "$R" 7 "$R/transit-01.mp4"
python3 "$D/inspect_cut.py" "$R" 6 "$R/disco-01.mp4"
python3 "$D/inspect_cut.py" "$R" 4 "$R/foundry-01.mp4"
python3 "$D/inspect_cut.py" "$R" 5 "$R/knife-01.mp4"
python3 "$D/inspect_cut.py" "$R" 3 "$R/hounds-01.mp4"
python3 "$D/inspect_cut.py" "$R" 2 "$R/relay-01.mp4"
python3 "$D/inspect_cut.py" "$R" 1 "$R/mill-01.mp4"
python3 "$D/join.py" "$R" 1 "$R/mill-to-contact.mp4"
python3 "$D/join.py" "$R" 2 "$R/relay-to-marsh.mp4"
python3 "$D/join.py" "$R" 3 "$R/marsh-to-foundry.mp4"
python3 "$D/join.py" "$R" 4 "$R/foundry-to-knife.mp4"
python3 "$D/join.py" "$R" 5 "$R/paper-to-mirror.mp4"
python3 "$D/join.py" "$R" 6 "$R/mirror-to-rail.mp4"
python3 "$D/join.py" "$R" 7 "$R/rail-to-lock.mp4"
python3 "$D/join.py" "$R" 8 "$R/lock-to-comb.mp4"
python3 "$D/join.py" "$R" 9 "$R/comb-to-city.mp4"
python3 "$D/rough.py" "$R" "$R/rough.mp4" "${gpu[@]}"
python3 "$D/check.py" "$R" "$R/rough.mp4"
```

## Review the rests

Run `python3 "$D/pacing.py" "$R" "$R/pace" --tracks 1 5` on the song prints, or use a fresh output directory and `--master "$R/rated.mp4"` without `--tracks` for all ten chapters of the verified 60 Hz master. Each row gives one-based bar, song-local seconds, level (stereo PCM RMS in dBFS), mean and peak of frame-to-frame absolute luma change (96×54, 8 bit). Exclude the first four pictures and the last three of each bar to avoid counting the cut itself. The report points to unexpectedly busy rests or still accents within each song. Check those moments in context: a moving reflection with the band stopped or a held frame over a wall of sound may be intentional. Not a loudness, sync or flash-safety test.

## Native-rate assembly

The first print has ten low-motion flags in `check.py --fps 60`, **all** inside the long wire shot in Gravity Knife (15:07.42–15:14.93 of the album). That scan exits nonzero on purpose. Inspect the pictures before signing off. `python3 "$D/wire.py" "$R/rated.mp4" "$R/knife-01.mp4"` checks that specific cut at native resolution. It reads all 451 exposures in each print and rejects repeated YUV frames, including between flags. For each flag, compare first and last luma and ask how many of the pixels changing by >12 codes in the camera negative brighten or darken the same way in the master. The first print had no repeated frames there and a minimum agreement of 99.85%. This measures change, not optical flow. It doesn't clear flags anywhere else.

The first 720p60 album print is recorded in `r04-master.json`: source digests, audio plans, exposure counts, forced chapter starts, final WAV and MP4 hashes. Use the movie hash to identify this file, **not** to grade a different graphics driver. For a rebuild, compare the pre-AAC WAV digest, the ten source plan and PCM lists, and the exact shot clock first. The original assembly used `master.py` from `210a55a83`, FFmpeg 9.0.2, x264 fast CRF 17. All 355 usable 200 ms windows in that print measured zero samples of lag. `inspect_cut.py` now streams the same 50 ms handles and windows so the full album doesn't require an in-memory decode.

Use `rough.py` to try a partial set of films. For a complete cut use:

```bash
python3 "$D/master.py" "$R" "$R/rated.mp4" --width 1280 --preset fast --crf 17
python3 "$D/check.py" "$R" "$R/rated.mp4" --fps 60
python3 "$D/strip.py" "$R" "$R/rated.mp4"
```

`strip.py` verifies the master and all ten source hashes against the receipt. It decodes twelve pictures on either side of each chapter cut from both the movie and the corresponding source films. At 256×144, a mean absolute RGB error over four code values on any of these 216 pictures stops the check. This catches displaced cuts where the images differ; identical black frames do not establish timing. Read each row of `.cuts.jpg` left to right: twelve pictures before, the last outgoing, the first incoming, then eleven pictures later. A fresh name is required for this sheet.

No placeholders. `master.py` requires the ten full song prints with verified hashes, plans, mixes, seeds and lengths. Their halves of the bridge meet directly. Decode pictures in YUV, scale only where necessary, encode once and use a single continuous 48 kHz source assembled from the ten unpadded masters. Audio from the song MP4s is never used. The ten chapter names live only in metadata. Each song's first picture is a forced IDR so a seek doesn't require decoding the previous song. Check the presentation timestamps of the key packets against the absolute exposure grid, not the fractional chapter times. The receipt records these ten indices as `chapter_pictures`. Use `--preset veryfast` for a quicker proof.

To compare encoder settings without re-rendering, cut 72 video frames from each of `relay`, `hounds`, `foundry`, `disco`, `transit`, `turns`, `fang` and `machine` starting at 92.2, 20.3, 112.1, 93.1, 78.2, 98.3, 135.75 and 175.13 seconds respectively (`-ss` before `-i`, `-frames:v 72 -pix_fmt yuv420p -f rawvideo`). Concatenate the eight uncompressed excerpts in this order. Read as raw 1280×720 yuv420p at 60 Hz, encode with libx264 and three threads, decode and compare with the originals. At `fast` CRF 17 versus `veryfast` CRF 18 the mean per-picture FFmpeg XPSNR Y was 40.86 vs 39.22 dB on these 576 pictures. For original luma codes 20–55, taking every third row and column from the top left, pooled luma RMSE was 1.440 vs 1.687 codes. These are short excerpts, not a full-album score.

Each new song starts on the nearest 60 Hz exposure to its **absolute** start. For the 97,524,035-frame performance this removes one partial picture each from the tails of 02 and 08. The album's final 35 samples run into one more exposure: hold only the last image across it. Expect 121,906 pictures, not the sum of ten local ceilings. The encode runs in a temporary directory beside the output. Only after clock, chapter and decoded audio alignment checks pass does it link the movie and write a `.master.json` receipt. The separate full decode reports possible holds and writes an index; review the flagged spans before sharing. `test_master.py` exercises the same path with ten short colour plates, two sizes and the real cut residues, checking every decoded picture against its expected song.

Use `--stills 1 73 192` with a directory instead of a shot movie to sample zero-based pictures. `rough.py --sheet` takes a JPEG path and shows three graphic treatments per track without replacements. `check.py` verifies timing and chapters, decodes the video looking for possible holds, and writes a forty-frame index for inspection. The thirteen optional movie names above require matching JSON sidecars. Rebuild stale plates, don't rename old ones. The rough uses every other picture from 60 fps inserts, the original continuous WAV rather than any AAC excerpt, and chapter metadata. Local clips use a local 60 fps grid. At album assembly only round **after** adding the album offset. `record.wav`, `record.ffmeta` and the excerpt WAVs are working files; don't run concurrent builds into the same directory.

For a CPU-only song proof (no Blender or hardware graphics needed), use `python3 "$D/snapshot.py" "$R" --tracks 5 --pin "$PIN"`, then `LP_NUM_THREADS=3 python3 "$D/knife.py" "$R" "$R/knife-01.mp4" --width 768 --ss 1 --crf 18 --software`. Requires Mesa with surfaceless EGL and llvmpipe. The renderer checks the name before drawing. Use `--software` in place of the device and guard for **any** shot, the Blender rig print, `exchange.py` and the whole-album `rough.py`. You still need Blender to build the mill rig. The guard is only for hardware. Use a fresh output name; a linked print is never a scratch file. `--ss 2` doubles both axes before the lens pass. Leave headroom for the supersampled textures and postprocessing.

`daily.py` finds each bar from its absolute source sample. Use `--bars LO HI` with zero-based numbers, HI exclusive. The last picture of Gravity Knife covers only 615 samples of the song; keep that picture but stop the WAV at 9,304,615. Only complete cuts get a hash sidecar. `inspect_cut.py` checks the source, movie hash, stream lengths and starts, compares decoded AAC with the original PCM by normalised correlation at three positions per section (skip quiet windows, search ±50 ms, flag offsets over one sample), decodes every frame and saves a contact sheet, per-section movement and level summaries, the longest near-still and a coarse count of large brightness reversals. Inspect those places in motion. The count is a review aid, not a safety rating.

`join.py` takes six seconds on each side by default, uses the picture tracks only, and joins the PCM samples before encoding sound once. Use for all nine joins from 01→02 through 09→10. The last left exposure may be partial. Take the difference of rounded absolute picture positions, not the difference of two rounded song lengths. Rebuild `teeth-01` when switching from r02 to r03: the 09→10 eight-bar WAV matches byte-for-byte, but song-wide band normalisation changes the controls.
