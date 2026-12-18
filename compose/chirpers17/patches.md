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

## `m8`: 3 songs, 6 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `layers.0.pick` | 6 | 3 | `0.091` in 1; `0.144` in 1; `0.16` in 3; `0.086` in 3; `0.084` in 5; `0.194` in 5 |  |
| `layers.0.pickup` | 6 | 3 | `0.074` in 1, 5; `0.119` in 1; `0.114` in 3; `0.068` in 3; `0.117` in 5 |  |
| `layers.0.coil` | 6 | 3 | `0.27` in 1; `0.39` in 1; `0.42` in 3; `0.31` in 3; `0.35` in 5; `0.46` in 5 |  |
| `layers.0.stiff` | 6 | 3 | `0.342` in 1; `0.274` in 1; `0.261` in 3; `0.35` in 3; `0.38` in 5; `0.33` in 5 |  |
| `+filter.cutoff` | 6 | 3 | `56` in 3, 5; `49` in 1 |  |
| `+filter.kind` | 6 | 3 | `hp` in 1, 3, 5 | AGREED |
| `+pedal.drive` | 6 | 3 | `0.18` in 3, 5; `0.12` in 1 |  |
| `+pedal.level` | 6 | 3 | `1dB` in 3, 5; `2dB` in 1 |  |
| `+pedal.mix` | 6 | 3 | `0.64` in 1; `0.7` in 3, 5; `0.32` in 3, 5 |  |
| `+pedal.tone` | 6 | 3 | `0.62` in 3, 5; `0.61` in 1; `0.48` in 1 |  |
| `+amp.bass` | 6 | 3 | `0.53` in 1, 3, 5 | AGREED |
| `+amp.blocking` | 6 | 3 | `0.17` in 3, 5; `0.21` in 1 |  |
| `+amp.bloom` | 6 | 3 | `0.39` in 3, 5; `0.27` in 1 |  |
| `+amp.boost` | 6 | 3 | `4dB` in 3, 5; `3.5dB` in 1 |  |
| `+amp.damping` | 6 | 3 | `0.57` in 3, 5; `0.44` in 1 |  |
| `+amp.gain` | 6 | 3 | `0.74` in 1; `0.69` in 1; `0.67` in 3; `0.71` in 3; `0.65` in 5; `0.62` in 5 |  |
| `+amp.mid` | 6 | 3 | `0.52` in 3, 5; `0.58` in 1; `0.64` in 1 |  |
| `+amp.model` | 6 | 3 | `5150` in 1, 5; `nolly` in 1, 5; `gojira` in 3; `mark` in 3 |  |
| `+amp.nfb` | 6 | 3 | `0.44` in 3, 5; `0.38` in 1 |  |
| `+amp.presence` | 6 | 3 | `0.61` in 3, 5; `0.57` in 1 |  |
| `+amp.resonance` | 6 | 3 | `0.58` in 3, 5; `0.62` in 1 |  |
| `+amp.sag` | 6 | 3 | `0.16` in 3; `0.29` in 5; `0.17` in 1; `0.26` in 1 |  |
| `+amp.speaker` | 6 | 3 | `111` in 1, 3, 5; `96` in 3, 5; `94` in 1 |  |
| `+amp.tight` | 6 | 3 | `116` in 1; `99` in 1; `97` in 3; `101` in 3; `85` in 5; `76` in 5 |  |
| `+amp.treble` | 6 | 3 | `0.62` in 3, 5; `0.51` in 1 |  |
| `+amp.triode` | 6 | 3 | `True` in 1, 3, 5 | AGREED |
| `+amp.ts` | 6 | 3 | `0.28` in 3, 5; `0.24` in 1 |  |
| `+ir.blend` | 6 | 3 | `0.29` in 1; `0.45` in 3, 5; `0.31` in 3, 5 |  |
| `+ir.blend_file` | 6 | 3 | `jester/darth-genocider` in 1, 3; `jester/cookie-monster` in 1, 5; `jester/kitten-slayer` in 5 |  |
| `+ir.breakup` | 6 | 3 | `0.4` in 3, 5; `0.28` in 1 |  |
| `+ir.file` | 6 | 3 | `jester/darth-genocider` in 1, 5; `jester/kitten-slayer` in 1, 3; `jester/cookie-monster` in 3 |  |
| `+ir.length` | 6 | 3 | `95ms` in 1; `93ms` in 3; `105ms` in 5 |  |
| `+ir.level` | 6 | 3 | `1` in 1, 3, 5 | AGREED |
| `+ir.mix` | 6 | 3 | `1` in 1, 3, 5 | AGREED |
| `+ir.room` | 6 | 3 | `0.045` in 1; `0.071` in 3; `0.12` in 5 |  |
| `+width.bass_width` | 6 | 3 | `0` in 1, 3, 5 | AGREED |
| `+width.crossover` | 6 | 3 | `legacy` in 1, 3, 5 | AGREED |
| `+width.mono_below` | 6 | 3 | `120` in 1, 3, 5 | AGREED |
| `+width.slope` | 6 | 3 | `12.0` in 1, 3, 5 | AGREED |
| `+width.width` | 6 | 3 | `0` in 1, 3, 5 | AGREED |
| `+gate.attack` | 6 | 3 | `.23ms` in 3, 5; `.35ms` in 1 |  |
| `+gate.hold` | 6 | 3 | `13ms` in 1; `14ms` in 3; `19ms` in 5 |  |
| `+gate.release` | 6 | 3 | `31ms` in 1; `28ms` in 3; `41ms` in 5 |  |
| `+gate.threshold` | 6 | 3 | `-49dB` in 3, 5; `-52dB` in 1 |  |
| `layers.0.pick_hard` | 4 | 2 | `.69` in 3; `.84` in 5 |  |
| `+pedal.bass` | 2 | 1 | `0.32` in 1 |  |
| `+pedal.kind` | 2 | 2 | `rat` in 3, 5 |  |

## `m8-bass`: 3 songs, 3 tracks; as it comes in tracks 1, 3, 5

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 3 | 3 | `31` in 1; `34` in 3; `33` in 5 |  |
| `+filter.kind` | 3 | 3 | `hp` in 1, 3, 5 | AGREED |
| `+pump.attack` | 3 | 3 | `1ms` in 1, 5; `1.2ms` in 3 |  |
| `+pump.depth` | 3 | 3 | `-4dB` in 3, 5; `-3.5dB` in 1 |  |
| `+pump.on` | 3 | 3 | `boot.k` in 1, 5; `heel.k` in 3 |  |
| `+pump.release` | 3 | 3 | `86ms` in 1; `67ms` in 3; `88ms` in 5 |  |

## `prog-kit`: 3 songs, 4 tracks; as it comes in tracks 1, 3, 5

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 4 | 3 | `215` in 1; `430` in 1; `320` in 3; `300` in 5 |  |
| `+filter.kind` | 4 | 3 | `peak` in 1, 3, 5; `hp` in 1 | AGREED |
| `+transient.attack` | 3 | 3 | `3.0` in 3, 5; `3.1` in 1 |  |
| `+transient.sustain` | 3 | 3 | `-1.0` in 3, 5; `-1.5` in 1 |  |
| `+filter.gain` | 3 | 3 | `-3dB` in 1, 3; `-4dB` in 5 |  |
| `+filter.q` | 3 | 3 | `1` in 1; `0.92` in 3; `0.9` in 5 |  |

## `rock-kit`: 2 songs, 4 tracks; as it comes in tracks 1, 5

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 4 | 2 | `3370` in 1; `86` in 1; `101` in 5; `580` in 5 |  |
| `+filter.kind` | 4 | 2 | `hp` in 1, 5; `peak` in 1 |  |
| `+filter.gain` | 1 | 1 | `3dB` in 1 |  |
| `+filter.q` | 1 | 1 | `1` in 1 |  |
| `+transient.attack` | 1 | 1 | `3.0` in 5 |  |
| `+transient.sustain` | 1 | 1 | `1.0` in 5 |  |

