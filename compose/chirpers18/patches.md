# chirpers18: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `brush-kit`: 4 songs, 5 tracks; as it comes in tracks 1, 2, 5, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 5 | 4 | `215` in 1; `290` in 2; `1860` in 2; `2100` in 5; `2760` in 9 |  |
| `+filter.kind` | 5 | 4 | `hp` in 1, 2, 5, 9 | AGREED |
| `+reverb.decay` | 1 | 1 | `1.45s` in 2 |  |
| `+reverb.kind` | 1 | 1 | `room` in 2 |  |
| `+reverb.mix` | 1 | 1 | `0.19` in 2 |  |
| `+reverb.predelay` | 1 | 1 | `17ms` in 2 |  |

## `break-kit`: 3 songs, 6 tracks; as it comes in tracks 2, 5, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 6 | 3 | `42` in 2; `166` in 2; `1370` in 5; `236` in 5; `43` in 9; `175` in 9 |  |
| `+filter.kind` | 5 | 3 | `hp` in 2, 5, 9 | AGREED |
| `+reverb.decay` | 1 | 1 | `.72s` in 2 |  |
| `+reverb.kind` | 1 | 1 | `room` in 2 |  |
| `+reverb.mix` | 1 | 1 | `0.1` in 2 |  |
| `+reverb.predelay` | 1 | 1 | `8ms` in 2 |  |

## `brush-kit-still-owing`: 3 songs, 8 tracks; as it comes in tracks 4, 6, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 8 | 3 | `169` in 4; `1900` in 4; `800` in 4; `147` in 6; `1840` in 6; `39` in 10; `175` in 10; `1650` in 10 |  |
| `+filter.kind` | 8 | 3 | `hp` in 4, 6, 10 | AGREED |
| `+reverb.decay` | 4 | 3 | `.78s` in 4; `830ms` in 6; `1.46s` in 10 |  |
| `+reverb.kind` | 4 | 3 | `room` in 4, 6, 10 |  |
| `+reverb.mix` | 4 | 3 | `0.13` in 4, 6; `0.19` in 10 |  |
| `+reverb.predelay` | 3 | 2 | `8ms` in 4; `11ms` in 10 |  |

## `double-yellow-line-v10`: 3 songs, 3 tracks; as it comes in tracks 2, 6, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 3 | 3 | `53` in 2; `51` in 6; `37` in 10 |  |
| `+filter.kind` | 3 | 3 | `hp` in 2, 6, 10 | AGREED |
| `+tape.drive` | 2 | 2 | `0.18` in 2; `0.2` in 6 |  |
| `+tape.mix` | 2 | 2 | `1` in 2, 6 |  |
| `+tape.warmth` | 2 | 2 | `0.61` in 2; `0.5` in 6 |  |
| `+reverb.decay` | 2 | 2 | `1.45s` in 2; `830ms` in 6 |  |
| `+reverb.kind` | 2 | 2 | `room` in 2, 6 |  |
| `+reverb.mix` | 2 | 2 | `0.19` in 2; `0.13` in 6 |  |
| `+reverb.predelay` | 1 | 1 | `17ms` in 2 |  |
| `+compressor.attack` | 1 | 1 | `19ms` in 6 |  |
| `+compressor.makeup` | 1 | 1 | `1dB` in 6 |  |
| `+compressor.ratio` | 1 | 1 | `2.3` in 6 |  |
| `+compressor.release` | 1 | 1 | `96ms` in 6 |  |
| `+compressor.threshold` | 1 | 1 | `-21dB` in 6 |  |

## `last-light-on-the-estate-amber`: 2 songs, 2 tracks; as it comes in tracks 8, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `134` in 8; `116` in 10 |  |
| `+filter.kind` | 2 | 2 | `hp` in 8, 10 |  |
| `+tape.drive` | 2 | 2 | `0.14` in 8; `0.12` in 10 |  |
| `+tape.mix` | 2 | 2 | `1` in 8, 10 |  |
| `+tape.warmth` | 2 | 2 | `0.52` in 8; `0.56` in 10 |  |
| `+reverb.decay` | 2 | 2 | `2.8s` in 8; `1.46s` in 10 |  |
| `+reverb.mix` | 2 | 2 | `0.31` in 8; `0.19` in 10 |  |
| `+reverb.predelay` | 2 | 2 | `20ms` in 8; `11ms` in 10 |  |
| `+reverb.kind` | 1 | 1 | `room` in 10 |  |

## `night-bus-window-breath`: 2 songs, 2 tracks; as it comes in tracks 2, 3

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `146` in 2; `218` in 3 |  |
| `+filter.kind` | 2 | 2 | `hp` in 2, 3 |  |
| `+tape.drive` | 2 | 2 | `0.13` in 2; `0.064` in 3 |  |
| `+tape.mix` | 2 | 2 | `1` in 2, 3 |  |
| `+tape.warmth` | 2 | 2 | `0.53` in 2; `0.46` in 3 |  |
| `+reverb.decay` | 1 | 1 | `2.35s` in 2 |  |
| `+reverb.kind` | 1 | 1 | `plate` in 2 |  |
| `+reverb.mix` | 1 | 1 | `0.2` in 2 |  |
| `+reverb.predelay` | 1 | 1 | `31ms` in 2 |  |

## `the-long-way-round-fold`: 2 songs, 2 tracks; as it comes in tracks 4, 6

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `218` in 4; `300` in 6 |  |
| `+filter.kind` | 2 | 2 | `hp` in 4, 6 |  |
| `+reverb.decay` | 2 | 2 | `.78s` in 4; `830ms` in 6 |  |
| `+reverb.kind` | 2 | 2 | `room` in 4, 6 |  |
| `+reverb.mix` | 2 | 2 | `0.13` in 4, 6 |  |
| `+reverb.predelay` | 1 | 1 | `8ms` in 4 |  |

## `towpath-kite`: 2 songs, 2 tracks; as it comes in tracks 4, 5

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `191` in 4; `225` in 5 |  |
| `+filter.kind` | 2 | 2 | `hp` in 4, 5 |  |
| `+tape.drive` | 1 | 1 | `0.12` in 4 |  |
| `+tape.mix` | 1 | 1 | `1` in 4 |  |
| `+tape.warmth` | 1 | 1 | `0.5` in 4 |  |
| `+reverb.decay` | 1 | 1 | `2.35s` in 4 |  |
| `+reverb.mix` | 1 | 1 | `0.23` in 4 |  |
| `+reverb.predelay` | 1 | 1 | `24ms` in 4 |  |
| `+delay.feedback` | 1 | 1 | `0.31` in 5 |  |
| `+delay.mix` | 1 | 1 | `1` in 5 |  |
| `+delay.time` | 1 | 1 | `3/8` in 5 |  |
| `+delay.tone` | 1 | 1 | `3480` in 5 |  |
| `+tremolo.depth` | 1 | 1 | `0.92` in 5 |  |
| `+tremolo.rate` | 1 | 1 | `4.4hz` in 5 |  |

