# chirpers17: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `ct-bass-2`: 3 songs, 3 tracks; as it comes in tracks 2, 6, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 3 | 3 | `34` in 2; `38` in 6; `40` in 8 |  |
| `+filter.kind` | 3 | 3 | `hp` in 2, 6, 8 | AGREED |

## `m8`: 2 songs, 4 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `layers.0.pick` | 4 | 2 | `0.091` in 1; `0.144` in 1; `0.16` in 3; `0.086` in 3 |  |
| `layers.0.pickup` | 4 | 2 | `0.074` in 1; `0.119` in 1; `0.114` in 3; `0.068` in 3 |  |
| `layers.0.coil` | 4 | 2 | `0.27` in 1; `0.39` in 1; `0.42` in 3; `0.31` in 3 |  |
| `layers.0.stiff` | 4 | 2 | `0.342` in 1; `0.274` in 1; `0.261` in 3; `0.35` in 3 |  |
| `+filter.cutoff` | 4 | 2 | `49` in 1; `56` in 3 |  |
| `+filter.kind` | 4 | 2 | `hp` in 1, 3 |  |
| `+pedal.drive` | 4 | 2 | `0.12` in 1; `0.18` in 3 |  |
| `+pedal.level` | 4 | 2 | `2dB` in 1; `1dB` in 3 |  |
| `+pedal.mix` | 4 | 2 | `0.64` in 1; `0.7` in 3; `0.32` in 3 |  |
| `+pedal.tone` | 4 | 2 | `0.62` in 3; `0.61` in 1; `0.48` in 1 |  |
| `+amp.bass` | 4 | 2 | `0.53` in 1, 3 |  |
| `+amp.blocking` | 4 | 2 | `0.21` in 1; `0.17` in 3 |  |
| `+amp.bloom` | 4 | 2 | `0.27` in 1; `0.39` in 3 |  |
| `+amp.boost` | 4 | 2 | `3.5dB` in 1; `4dB` in 3 |  |
| `+amp.damping` | 4 | 2 | `0.44` in 1; `0.57` in 3 |  |
| `+amp.gain` | 4 | 2 | `0.74` in 1; `0.69` in 1; `0.67` in 3; `0.71` in 3 |  |
| `+amp.mid` | 4 | 2 | `0.52` in 3; `0.58` in 1; `0.64` in 1 |  |
| `+amp.model` | 4 | 2 | `5150` in 1; `nolly` in 1; `gojira` in 3; `mark` in 3 |  |
| `+amp.nfb` | 4 | 2 | `0.38` in 1; `0.44` in 3 |  |
| `+amp.presence` | 4 | 2 | `0.57` in 1; `0.61` in 3 |  |
| `+amp.resonance` | 4 | 2 | `0.62` in 1; `0.58` in 3 |  |
| `+amp.sag` | 4 | 2 | `0.16` in 3; `0.17` in 1; `0.26` in 1 |  |
| `+amp.speaker` | 4 | 2 | `111` in 1, 3; `94` in 1; `96` in 3 |  |
| `+amp.tight` | 4 | 2 | `116` in 1; `99` in 1; `97` in 3; `101` in 3 |  |
| `+amp.treble` | 4 | 2 | `0.51` in 1; `0.62` in 3 |  |
| `+amp.triode` | 4 | 2 | `True` in 1, 3 |  |
| `+amp.ts` | 4 | 2 | `0.24` in 1; `0.28` in 3 |  |
| `+ir.blend` | 4 | 2 | `0.29` in 1; `0.45` in 3; `0.31` in 3 |  |
| `+ir.blend_file` | 4 | 2 | `jester/darth-genocider` in 1, 3; `jester/cookie-monster` in 1 |  |
| `+ir.breakup` | 4 | 2 | `0.28` in 1; `0.4` in 3 |  |
| `+ir.file` | 4 | 2 | `jester/kitten-slayer` in 1, 3; `jester/darth-genocider` in 1; `jester/cookie-monster` in 3 |  |
| `+ir.length` | 4 | 2 | `95ms` in 1; `93ms` in 3 |  |
| `+ir.level` | 4 | 2 | `1` in 1, 3 |  |
| `+ir.mix` | 4 | 2 | `1` in 1, 3 |  |
| `+ir.room` | 4 | 2 | `0.045` in 1; `0.071` in 3 |  |
| `+width.bass_width` | 4 | 2 | `0` in 1, 3 |  |
| `+width.crossover` | 4 | 2 | `legacy` in 1, 3 |  |
| `+width.mono_below` | 4 | 2 | `120` in 1, 3 |  |
| `+width.slope` | 4 | 2 | `12.0` in 1, 3 |  |
| `+width.width` | 4 | 2 | `0` in 1, 3 |  |
| `+gate.attack` | 4 | 2 | `.35ms` in 1; `.23ms` in 3 |  |
| `+gate.hold` | 4 | 2 | `13ms` in 1; `14ms` in 3 |  |
| `+gate.release` | 4 | 2 | `31ms` in 1; `28ms` in 3 |  |
| `+gate.threshold` | 4 | 2 | `-52dB` in 1; `-49dB` in 3 |  |
| `+pedal.bass` | 2 | 1 | `0.32` in 1 |  |
| `layers.0.pick_hard` | 2 | 1 | `.69` in 3 |  |
| `+pedal.kind` | 1 | 1 | `rat` in 3 |  |

## `m8-bass`: 2 songs, 2 tracks; as it comes in tracks 1, 3

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `31` in 1; `34` in 3 |  |
| `+filter.kind` | 2 | 2 | `hp` in 1, 3 |  |
| `+pump.attack` | 2 | 2 | `1ms` in 1; `1.2ms` in 3 |  |
| `+pump.depth` | 2 | 2 | `-3.5dB` in 1; `-4dB` in 3 |  |
| `+pump.on` | 2 | 2 | `boot.k` in 1; `heel.k` in 3 |  |
| `+pump.release` | 2 | 2 | `86ms` in 1; `67ms` in 3 |  |

## `prog-kit`: 2 songs, 3 tracks; as it comes in tracks 1, 3

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 3 | 2 | `215` in 1; `430` in 1; `320` in 3 |  |
| `+filter.kind` | 3 | 2 | `peak` in 1, 3; `hp` in 1 |  |
| `+transient.attack` | 2 | 2 | `3.1` in 1; `3.0` in 3 |  |
| `+transient.sustain` | 2 | 2 | `-1.5` in 1; `-1.0` in 3 |  |
| `+filter.gain` | 2 | 2 | `-3dB` in 1, 3 |  |
| `+filter.q` | 2 | 2 | `1` in 1; `0.92` in 3 |  |

