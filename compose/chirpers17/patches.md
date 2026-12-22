# chirpers17: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `metal-kit-phys`: 6 songs, 115 tracks; as it comes in tracks 2, 4, 6, 8, 9, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 110 | 6 | `37` in 2, 4, 6, 8; `38` in 2, 4, 6; `39` in 2, 4, 6, 8; `33` in 2, 4, 6, 8; `36` in 2, 6, 8, 10; `35` in 2, 4, 6, 8; `31` in 2, 4, 8; `123` in 4, 6; and 49 more values |  |
| `+filter.kind` | 110 | 6 | `hp` in 2, 4, 6, 8, 9, 10; `peak` in 9 | AGREED |
| `+reverb.decay` | 27 | 5 | `.49s` in 2, 6; `.51s` in 2; `.35s` in 2, 6; `.63s` in 4, 10; `.28s` in 6; `.82s` in 2; `.57s` in 2; `1.1s` in 4; and 14 more values |  |
| `+reverb.kind` | 27 | 5 | `room` in 2, 4, 6, 8, 10 |  |
| `+reverb.predelay` | 27 | 5 | `13ms` in 2, 4, 6; `12ms` in 2, 6, 8, 10; `11ms` in 2, 6, 8; `8ms` in 4, 6; `16ms` in 6, 8; `14ms` in 8; `9ms` in 2; `15ms` in 4; and 1 more values |  |
| `+reverb.mix` | 26 | 5 | `0.21` in 2, 4, 8; `0.24` in 2, 4, 8; `0.27` in 4, 6, 8; `0.29` in 6, 8; `0.22` in 2, 6; `0.23` in 6; `0.34` in 2; `0.28` in 2; and 6 more values |  |
| `+compressor.attack` | 25 | 4 | `13ms` in 2, 4, 6, 8; `12ms` in 2, 4, 6, 8; `16ms` in 2, 6, 8; `7ms` in 6; `14ms` in 2, 4; `15ms` in 4; `8ms` in 4; `9ms` in 6; and 1 more values |  |
| `+compressor.makeup` | 25 | 4 | `3dB` in 2, 4, 6, 8; `4dB` in 2, 4, 6; `5dB` in 4 |  |
| `+compressor.release` | 25 | 4 | `85ms` in 2, 8; `104ms` in 4, 8; `91ms` in 6; `68ms` in 6; `133ms` in 2; `119ms` in 2; `106ms` in 2; `86ms` in 2; and 13 more values |  |
| `+compressor.threshold` | 15 | 4 | `-19dB` in 2, 4, 6, 8; `-17dB` in 2, 4, 6; `-20dB` in 6; `-22dB` in 4 |  |
| `+compressor.ratio` | 5 | 4 | `3.7` in 4, 6; `3.4` in 2; `5.0` in 4; `3.8` in 8 |  |
| `+filter.gain` | 1 | 1 | `-3dB` in 9 |  |
| `+filter.q` | 1 | 1 | `1.1` in 9 |  |

## `metal-kit-punch`: 6 songs, 22 tracks; as it comes in tracks 2, 4, 6, 8, 9, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 14 | 5 | `120` in 2, 8; `141` in 6, 8; `720` in 4; `193` in 4; `121` in 4; `135` in 4; `830` in 6; `128` in 6; and 4 more values |  |
| `+filter.kind` | 14 | 5 | `hp` in 2, 4, 6, 8, 10 | AGREED |
| `+reverb.decay` | 5 | 4 | `.91s` in 4; `.92s` in 6; `1.12s` in 8; `1.17s` in 8; `.4s` in 10 |  |
| `+reverb.kind` | 5 | 4 | `room` in 4, 6, 8, 10 |  |
| `+reverb.predelay` | 4 | 3 | `11ms` in 4, 8; `17ms` in 6; `15ms` in 8 |  |
| `+reverb.mix` | 4 | 3 | `0.29` in 6; `0.38` in 8; `0.39` in 8; `0.1` in 10 |  |
| `+compressor.attack` | 1 | 1 | `9ms` in 8 |  |
| `+compressor.makeup` | 1 | 1 | `5dB` in 8 |  |
| `+compressor.release` | 1 | 1 | `125ms` in 8 |  |
| `+compressor.threshold` | 1 | 1 | `-19dB` in 8 |  |
| `+pump.attack` | 1 | 1 | `2ms` in 8 |  |
| `+pump.depth` | 1 | 1 | `-3dB` in 8 |  |
| `+pump.on` | 1 | 1 | `kick` in 8 |  |
| `+pump.release` | 1 | 1 | `73ms` in 8 |  |

## `m8`: 5 songs, 75 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `layers.0.pick` | 75 | 5 | `0.084` in 5; `0.091` in 1; `0.144` in 1; `0.086` in 3; `0.156` in 7; `0.16` in 3; `0.194` in 5; `0.107` in 7; and 3 more values |  |
| `layers.0.pickup` | 75 | 5 | `0.074` in 1, 5; `0.119` in 1; `0.068` in 3; `0.126` in 7; `0.114` in 3; `0.117` in 5; `0.064` in 7; `0.079` in 9; and 2 more values |  |
| `layers.0.coil` | 75 | 5 | `.24` in 9; `0.35` in 5; `0.27` in 1; `0.39` in 1; `0.31` in 3; `0.43` in 7; `0.42` in 3; `0.46` in 5; and 2 more values |  |
| `layers.0.stiff` | 75 | 5 | `0.35` in 3, 7; `0.38` in 5, 9; `0.342` in 1; `0.274` in 1; `0.299` in 7; `0.261` in 3; `0.33` in 5; `0.28` in 9; and 1 more values |  |
| `+filter.cutoff` | 75 | 5 | `56` in 3, 5, 7; `49` in 1; `61` in 9; `508` in 5; `355` in 1 | AGREED |
| `+filter.kind` | 75 | 5 | `hp` in 1, 3, 5, 7, 9 | AGREED |
| `+pedal.drive` | 72 | 5 | `0.18` in 3, 5, 7; `0.12` in 1; `0.16` in 9 | AGREED |
| `+pedal.level` | 72 | 5 | `1dB` in 3, 5, 7; `2dB` in 1, 9 | AGREED |
| `+pedal.mix` | 72 | 5 | `0.7` in 3, 5, 7; `0.32` in 3, 5, 7; `0.64` in 1; `0.65` in 9 |  |
| `+pedal.tone` | 72 | 5 | `0.62` in 3, 5, 7; `0.68` in 9; `0.61` in 1; `0.48` in 1 | AGREED |
| `+amp.bass` | 72 | 5 | `0.53` in 1, 3, 5, 7; `0.45` in 9 | AGREED |
| `+amp.blocking` | 72 | 5 | `0.17` in 3, 5, 7; `0.21` in 1; `0.12` in 9 | AGREED |
| `+amp.bloom` | 72 | 5 | `0.39` in 3, 5, 7; `0.27` in 1; `0.24` in 9 | AGREED |
| `+amp.boost` | 72 | 5 | `4dB` in 3, 5, 7, 9; `3.5dB` in 1 | AGREED |
| `+amp.damping` | 72 | 5 | `0.57` in 3, 5, 7; `0.44` in 1; `0.61` in 9 | AGREED |
| `+amp.gain` | 72 | 5 | `0.69` in 1, 9; `0.62` in 5, 9; `0.74` in 1; `0.71` in 3; `0.65` in 5; `0.68` in 7; `0.67` in 3; `0.66` in 7 |  |
| `+amp.mid` | 72 | 5 | `0.52` in 3, 5, 7; `0.59` in 9; `0.58` in 1; `0.64` in 1 | AGREED |
| `+amp.nfb` | 72 | 5 | `0.44` in 3, 5, 7; `0.38` in 1; `0.43` in 9 | AGREED |
| `+amp.presence` | 72 | 5 | `0.61` in 3, 5, 7; `0.57` in 1; `0.62` in 9 | AGREED |
| `+amp.resonance` | 72 | 5 | `0.58` in 3, 5, 7; `0.62` in 1; `0.61` in 9 | AGREED |
| `+amp.sag` | 72 | 5 | `0.16` in 3; `0.19` in 7; `0.29` in 5; `0.18` in 9; `0.17` in 1; `0.26` in 1 |  |
| `+amp.speaker` | 72 | 5 | `111` in 1, 3, 5, 7; `96` in 3, 5, 7; `103` in 9; `94` in 1 |  |
| `+amp.tight` | 72 | 5 | `119` in 9; `116` in 1; `99` in 1; `101` in 3; `85` in 5; `113` in 7; `97` in 3; `121` in 7; and 1 more values |  |
| `+amp.treble` | 72 | 5 | `0.62` in 3, 5, 7; `0.51` in 1; `0.59` in 9 | AGREED |
| `+amp.triode` | 72 | 5 | `True` in 1, 3, 5, 7, 9 | AGREED |
| `+amp.ts` | 72 | 5 | `0.28` in 3, 5, 7; `0.24` in 1; `0.34` in 9 | AGREED |
| `+ir.blend` | 72 | 5 | `0.45` in 3, 5, 7; `0.31` in 3, 5, 7; `0.29` in 1; `0.24` in 9; `0.63` in 9 |  |
| `+ir.blend_file` | 72 | 5 | `jester/darth-genocider` in 1, 3, 7, 9; `jester/cookie-monster` in 1, 5; `jester/kitten-slayer` in 5 | AGREED |
| `+ir.breakup` | 72 | 5 | `0.4` in 3, 5, 7; `0.28` in 1; `0.36` in 9 | AGREED |
| `+ir.file` | 72 | 5 | `jester/cookie-monster` in 3, 7, 9; `jester/kitten-slayer` in 1, 3, 7; `jester/darth-genocider` in 1, 5 |  |
| `+ir.length` | 72 | 5 | `95ms` in 1; `93ms` in 3; `78ms` in 7; `105ms` in 5; `83ms` in 9 |  |
| `+ir.level` | 72 | 5 | `1` in 1, 3, 5, 7, 9 | AGREED |
| `+ir.mix` | 72 | 5 | `1` in 1, 3, 5, 7, 9 | AGREED |
| `+ir.room` | 72 | 5 | `0.045` in 1; `0.071` in 3; `0.05` in 7; `0.12` in 5; `0.061` in 9 |  |
| `+width.bass_width` | 72 | 5 | `0` in 1, 3, 5, 7, 9 | AGREED |
| `+width.crossover` | 72 | 5 | `legacy` in 1, 3, 5, 7, 9 | AGREED |
| `+width.mono_below` | 72 | 5 | `120` in 1, 3, 5, 7, 9 | AGREED |
| `+width.slope` | 72 | 5 | `12.0` in 1, 3, 5, 7, 9 | AGREED |
| `+width.width` | 72 | 5 | `0` in 1, 3, 5, 7, 9 | AGREED |
| `+amp.model` | 64 | 5 | `nolly` in 1, 5, 9; `5150` in 1, 5, 7; `mark` in 3; `gojira` in 3 |  |
| `+gate.attack` | 60 | 4 | `.23ms` in 3, 5, 7; `.35ms` in 1 | AGREED |
| `+gate.hold` | 60 | 4 | `13ms` in 1; `14ms` in 3; `12ms` in 7; `19ms` in 5 |  |
| `+gate.release` | 60 | 4 | `31ms` in 1; `28ms` in 3; `24ms` in 7; `41ms` in 5 |  |
| `+gate.threshold` | 60 | 4 | `-49dB` in 3, 5, 7; `-52dB` in 1 | AGREED |
| `layers.0.pick_hard` | 46 | 3 | `.84` in 5; `.69` in 3; `.89` in 7 |  |
| `+pedal.kind` | 22 | 3 | `rat` in 3, 5, 7 |  |
| `+pedal.bass` | 16 | 1 | `0.32` in 1 |  |

## `m8-bass`: 5 songs, 7 tracks; as it comes in tracks 3, 5, 7, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 7 | 5 | `33` in 5, 7; `31` in 1; `34` in 3; `37` in 3; `32` in 5; `30` in 9 |  |
| `+filter.kind` | 7 | 5 | `hp` in 1, 3, 5, 7, 9 | AGREED |
| `+pump.attack` | 4 | 4 | `1ms` in 1, 5, 7; `1.2ms` in 3 |  |
| `+pump.depth` | 4 | 4 | `-4dB` in 3, 5; `-3.5dB` in 1; `-4.2dB` in 7 |  |
| `+pump.on` | 4 | 4 | `boot.k` in 1, 5; `heel.k` in 3; `wheel.k` in 7 |  |
| `+pump.release` | 4 | 4 | `86ms` in 1; `67ms` in 3; `88ms` in 5; `74ms` in 7 |  |
| `layers.0.buzz` | 2 | 2 | `0.18+expr.pop*0.57` in 1; `0.2+expr.snap*0.62` in 3 |  |
| `+tape.drive` | 1 | 1 | `0.46` in 5 |  |
| `+tape.mix` | 1 | 1 | `1` in 5 |  |
| `+tape.warmth` | 1 | 1 | `0.57` in 5 |  |

## `m8-gojira`: 5 songs, 211 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `layers.0.pick` | 211 | 5 | `.135` in 2, 4, 6; `.138` in 6, 8; `.157` in 2; `.16` in 4, 6; `.139` in 6; `0.094` in 4, 6, 8; `.125` in 4, 6; `.17` in 2, 10; and 89 more values |  |
| `fx.0.gain` | 211 | 5 | `.71` in 2, 4, 6, 8, 10; `.73` in 2, 4, 6, 8, 10; `.69` in 2, 4, 6, 8, 10; `.76` in 2, 4, 6, 8, 10; `.77` in 6, 8; `.68` in 2, 6, 8; `.74` in 2, 6, 8; `.72` in 4, 6, 10; and 22 more values |  |
| `+filter.cutoff` | 211 | 5 | `68` in 2, 4, 6; `67` in 2, 4, 8; `69` in 4, 6, 8, 10; `87` in 2, 6; `85` in 4, 6, 8; `58` in 2, 6; `76` in 2, 4, 8, 10; `78` in 2, 6; and 51 more values |  |
| `+filter.kind` | 211 | 5 | `hp` in 2, 4, 6, 8, 10 | AGREED |
| `layers.0.pickup` | 210 | 5 | `.176` in 4; `.14` in 2; `.169` in 8; `.194` in 2; `.153` in 6; `.155` in 2, 8; `0.153` in 2, 10; `.145` in 2, 4; and 103 more values |  |
| `fx.1.blend` | 205 | 5 | `0.19` in 2, 4, 6; `0.84` in 2, 6, 8; `0.77` in 2, 4; `0.17` in 2, 8; `0.79` in 2, 6, 8, 10; `0.21` in 2, 6, 8; `0.78` in 2, 4, 6, 8; `0.23` in 2, 4, 6, 8; and 60 more values |  |
| `layers.0.scrape` | 201 | 5 | `.16` in 2, 4, 6, 8; `.23` in 6, 8, 10; `.235` in 4; `.19` in 4, 6, 8; `.24` in 2; `.18` in 6, 8; `.14` in 4, 8; `.22` in 2, 8; and 36 more values |  |
| `layers.0.click` | 198 | 5 | `.31` in 2, 4, 6, 8; `.33` in 2, 4, 6, 8; `.38` in 2, 6, 10; `.34` in 2, 4, 8, 10; `.32` in 2, 4, 10; `.25` in 2, 6, 8; `.28` in 2, 4, 10; `.29` in 2, 4, 6; and 17 more values |  |
| `fx.0.presence` | 196 | 5 | `.71` in 2, 4, 6, 8, 10; `.68` in 4, 6, 8; `.67` in 2, 4, 6, 8, 10; `.7` in 2, 6, 8; `.69` in 4, 8, 10; `.74` in 2, 4, 8, 10; `.77` in 4, 8, 10; `.73` in 2, 6; and 16 more values |  |
| `fx.0.sag` | 185 | 5 | `.23` in 4, 6, 8, 10; `.19` in 4, 8, 10; `.71` in 2, 4, 6, 8; `.18` in 2, 6, 10; `.22` in 4, 6; `.28` in 2, 6; `.24` in 2, 6, 8; `.74` in 2, 4; and 26 more values |  |
| `+reverb.decay` | 40 | 5 | `.43s` in 2, 4, 10; `.4s` in 8; `.48s` in 4, 8; `.49s` in 6; `.37s` in 6; `.58s` in 2, 10; `.59s` in 4; `.52s` in 2; and 5 more values |  |
| `+reverb.kind` | 40 | 5 | `room` in 2, 4, 6, 8, 10 |  |
| `+reverb.mix` | 40 | 5 | `0.12` in 8, 10; `0.19` in 2, 4, 6; `0.18` in 6; `0.11` in 6; `0.24` in 4; `0.16` in 4; `0.17` in 8; `0.14` in 2; and 6 more values |  |
| `+reverb.predelay` | 38 | 5 | `11ms` in 4, 8; `9ms` in 2, 6, 8; `13ms` in 2, 6; `14ms` in 2, 4; `8ms` in 2; `18ms` in 2; `17ms` in 4; `21ms` in 10; and 1 more values |  |
| `+distbox.gain` | 14 | 4 | `0.56` in 10; `0.52` in 2, 6; `0.59` in 8; `0.43` in 10 |  |
| `+distbox.kind` | 14 | 4 | `shredmaster` in 2, 8, 10; `guvnor` in 6 |  |
| `+distbox.mix` | 14 | 4 | `0.29` in 10; `0.36` in 6; `0.33` in 2; `0.41` in 8; `0.24` in 10 |  |
| `+distbox.tight` | 14 | 4 | `0.63` in 10; `0.47` in 6; `0.66` in 2; `0.61` in 8; `0.7` in 10 |  |
| `+distbox.tone` | 14 | 4 | `0.62` in 10; `0.52` in 6, 8; `0.61` in 2; `0.66` in 10 |  |
| `+distbox.mid` | 11 | 3 | `0.41` in 10; `0.34` in 2; `0.72` in 8; `0.42` in 10 |  |
| `fx.0.mid` | 3 | 2 | `.56` in 6; `.48` in 4 |  |
| `+pump.attack` | 2 | 1 | `2ms` in 8 |  |
| `+pump.depth` | 2 | 1 | `-8dB` in 8 |  |
| `+pump.on` | 2 | 1 | `kick` in 8 |  |
| `+pump.release` | 2 | 1 | `73ms` in 8 |  |
| `+delay.feedback` | 1 | 1 | `0.19` in 8 |  |
| `+delay.mix` | 1 | 1 | `0.16` in 8 |  |

## `metal-kit-dry`: 5 songs, 7 tracks; as it comes in tracks 2, 6, 8, 9, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 6 | 5 | `710` in 2; `125` in 6; `690` in 8; `600` in 9; `420` in 10; `39` in 10 |  |
| `+filter.kind` | 6 | 5 | `hp` in 2, 6, 8, 9, 10 | AGREED |
| `+reverb.decay` | 2 | 2 | `.81s` in 2; `.97s` in 8 |  |
| `+reverb.kind` | 2 | 2 | `room` in 2, 8 |  |
| `+reverb.mix` | 2 | 2 | `0.31` in 2; `0.28` in 8 |  |
| `+reverb.predelay` | 2 | 2 | `19ms` in 2; `18ms` in 8 |  |

## `prog-kit`: 5 songs, 7 tracks; as it comes in tracks 1, 3, 5, 7, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 6 | 4 | `215` in 1; `430` in 1; `320` in 3; `1200` in 3; `300` in 5; `302` in 7 |  |
| `+filter.kind` | 6 | 4 | `peak` in 1, 3, 5, 7; `hp` in 1, 3 | AGREED |
| `+transient.attack` | 4 | 4 | `3.0` in 3, 5, 7; `3.1` in 1 |  |
| `+transient.sustain` | 4 | 4 | `-1.0` in 3, 5, 7; `-1.5` in 1 |  |
| `+filter.gain` | 4 | 4 | `-3dB` in 1, 3; `-4dB` in 5; `-4.2dB` in 7 |  |
| `+filter.q` | 4 | 4 | `0.9` in 5, 7; `1` in 1; `0.92` in 3 |  |
| `+tape.drive` | 1 | 1 | `0.4` in 3 |  |
| `+tape.mix` | 1 | 1 | `1` in 3 |  |
| `+tape.warmth` | 1 | 1 | `0.34` in 3 |  |

## `m8-clean-2`: 4 songs, 22 tracks; as it comes in tracks 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 22 | 4 | `132` in 2; `129` in 2, 8; `192` in 2; `172` in 2; `136` in 4; `190` in 4; `133` in 4; `155` in 4; and 10 more values |  |
| `+filter.kind` | 22 | 4 | `hp` in 2, 4, 6, 8 | AGREED |
| `fx.0.mix` | 21 | 4 | `.04` in 2, 4, 8; `0` in 2; `.05` in 4, 6; `.03` in 2; `0.04` in 4; `0.06` in 8; `.09` in 8; `.06` in 8 |  |
| `fx.1.mix` | 21 | 4 | `0` in 2, 4, 6, 8 | AGREED |
| `fx.2.mix` | 21 | 4 | `.03` in 2, 8; `0` in 2, 4; `.015` in 2, 6, 8; `.02` in 4; `.04` in 2; `0.045` in 4; `.08` in 4; `0.074` in 8; and 3 more values |  |
| `layers.0.pick` | 17 | 4 | `.161` in 2; `.17` in 2, 8; `.173` in 8; `.142` in 2; `.14` in 2; `.15` in 4; `.155` in 4; `.167` in 6; and 3 more values |  |
| `layers.0.pickup` | 17 | 4 | `.137` in 2; `.17` in 4, 8; `.161` in 2; `.12` in 2; `.19` in 2; `.225` in 4; `.155` in 6; `0.228` in 8; and 5 more values |  |
| `+distbox.gain` | 15 | 4 | `0.36` in 2, 8; `0.58` in 2; `0.44` in 2; `0.47` in 2; `0.51` in 4; `0.41` in 4; `0.4` in 6; `0.61` in 8; and 3 more values |  |
| `+distbox.kind` | 15 | 4 | `guvnor` in 2, 4, 6, 8; `shredmaster` in 2, 8 | AGREED |
| `+distbox.mix` | 15 | 4 | `0.71` in 2; `0.63` in 4, 6; `0.58` in 2; `0.7` in 2; `0.76` in 2; `0.69` in 4; `0.47` in 8; `0.73` in 8; and 3 more values |  |
| `+distbox.tight` | 15 | 4 | `0.58` in 2; `0.51` in 2, 8; `0.64` in 8; `0.68` in 2; `0.62` in 2; `0.67` in 4; `0.73` in 4; `0.6` in 6; and 2 more values |  |
| `+distbox.tone` | 14 | 4 | `0.51` in 2; `0.47` in 2; `0.66` in 2; `0.56` in 2; `0.65` in 4; `0.57` in 4; `0.61` in 6; `0.5` in 8; and 3 more values |  |
| `+distbox.mid` | 3 | 2 | `0.68` in 2, 8; `0.64` in 8 |  |
| `+compressor.attack` | 1 | 1 | `11ms` in 8 |  |
| `+compressor.makeup` | 1 | 1 | `2dB` in 8 |  |
| `+compressor.ratio` | 1 | 1 | `2.1` in 8 |  |
| `+compressor.release` | 1 | 1 | `56ms` in 8 |  |
| `+compressor.threshold` | 1 | 1 | `-21dB` in 8 |  |

## `m8-lead-guitar`: 4 songs, 5 tracks; as it comes in tracks 1, 5, 7, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 5 | 4 | `200` in 5; `232` in 1; `260` in 7; `197` in 9 |  |
| `+filter.kind` | 5 | 4 | `hp` in 1, 5, 7, 9 | AGREED |

## `rock-kit`: 4 songs, 7 tracks; as it comes in tracks 1, 5, 7, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 7 | 4 | `3370` in 1; `86` in 1; `101` in 5; `580` in 5; `133` in 5; `115` in 7; `400` in 9 |  |
| `+filter.kind` | 7 | 4 | `hp` in 1, 5, 7, 9; `peak` in 1 | AGREED |
| `+transient.attack` | 3 | 2 | `3.0` in 5, 7; `8.0` in 5 |  |
| `+transient.sustain` | 3 | 2 | `1.0` in 5; `-5.0` in 5; `0.8` in 7 |  |
| `+filter.gain` | 1 | 1 | `3dB` in 1 |  |
| `+filter.q` | 1 | 1 | `1` in 1 |  |

## `ct-anvil`: 3 songs, 3 tracks; as it comes in tracks 2, 9, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 3 | 3 | `410` in 2; `320` in 9; `318` in 10 |  |
| `+filter.kind` | 3 | 3 | `hp` in 2, 9, 10 | AGREED |
| `+reverb.decay` | 1 | 1 | `.67s` in 10 |  |
| `+reverb.kind` | 1 | 1 | `room` in 10 |  |
| `+reverb.mix` | 1 | 1 | `0.14` in 10 |  |

## `ct-bass-2`: 3 songs, 5 tracks; as it comes in tracks 2, 6, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 5 | 3 | `38` in 6; `34` in 2; `40` in 8; `36` in 8 |  |
| `+filter.kind` | 5 | 3 | `hp` in 2, 6, 8 | AGREED |

## `909`: 2 songs, 4 tracks; as it comes in tracks 6, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 1 | 1 | `340` in 10 |  |
| `+filter.kind` | 1 | 1 | `hp` in 10 |  |
| `+reverb.decay` | 1 | 1 | `.53s` in 10 |  |
| `+reverb.kind` | 1 | 1 | `room` in 10 |  |
| `+reverb.mix` | 1 | 1 | `0.19` in 10 |  |
| `+reverb.predelay` | 1 | 1 | `17ms` in 10 |  |

## `break-kit`: 2 songs, 3 tracks; as it comes in tracks 3, 7

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 3 | 2 | `110` in 3; `490` in 3; `620` in 7 |  |
| `+filter.kind` | 3 | 2 | `hp` in 3, 7 |  |
| `+transient.attack` | 1 | 1 | `4.0` in 3 |  |
| `+transient.sustain` | 1 | 1 | `-1.0` in 3 |  |

## `ct-kit`: 2 songs, 7 tracks; as it comes in tracks 2, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 1 | `168` in 10; `520` in 10 |  |
| `+filter.kind` | 2 | 1 | `hp` in 10 |  |
| `+reverb.decay` | 1 | 1 | `.42s` in 10 |  |
| `+reverb.kind` | 1 | 1 | `room` in 10 |  |
| `+reverb.mix` | 1 | 1 | `0.21` in 10 |  |
| `+reverb.predelay` | 1 | 1 | `12ms` in 10 |  |

## `tapstick-chapman`: 2 songs, 5 tracks; as it comes in tracks 4, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 5 | 2 | `195` in 4; `144` in 10; `108` in 10; `130` in 10; `155` in 10 |  |
| `+filter.kind` | 5 | 2 | `hp` in 4, 10 |  |
| `+reverb.decay` | 2 | 1 | `.61s` in 10; `.76s` in 10 |  |
| `+reverb.kind` | 2 | 1 | `room` in 10 |  |
| `+reverb.mix` | 2 | 1 | `0.22` in 10; `0.23` in 10 |  |
| `+distbox.gain` | 2 | 1 | `0.15` in 10; `0.13` in 10 |  |
| `+distbox.kind` | 2 | 1 | `guvnor` in 10 |  |
| `+distbox.mix` | 2 | 1 | `0.14` in 10; `0.12` in 10 |  |
| `+distbox.tone` | 2 | 1 | `0.69` in 10; `0.64` in 10 |  |

