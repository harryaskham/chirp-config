# chirpers18: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `brush-kit`: 3 songs, 3 tracks; as it comes in tracks 1, 5, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 3 | 3 | `215` in 1; `2100` in 5; `2760` in 9 |  |
| `+filter.kind` | 3 | 3 | `hp` in 1, 5, 9 | AGREED |

## `break-kit`: 2 songs, 4 tracks; as it comes in tracks 5, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 4 | 2 | `1370` in 5; `236` in 5; `43` in 9; `175` in 9 |  |
| `+filter.kind` | 3 | 2 | `hp` in 5, 9 |  |

## `double-yellow-line-v10`: 2 songs, 2 tracks; as it comes in tracks 2, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `68` in 2; `37` in 10 |  |
| `+filter.kind` | 2 | 2 | `hp` in 2, 10 |  |
| `+tape.drive` | 1 | 1 | `0.18` in 2 |  |
| `+tape.mix` | 1 | 1 | `1` in 2 |  |
| `+tape.warmth` | 1 | 1 | `0.61` in 2 |  |
| `+reverb.decay` | 1 | 1 | `1.45s` in 2 |  |
| `+reverb.kind` | 1 | 1 | `room` in 2 |  |
| `+reverb.mix` | 1 | 1 | `0.19` in 2 |  |
| `+reverb.predelay` | 1 | 1 | `17ms` in 2 |  |

## `inside-lane-sand`: 2 songs, 2 tracks; as it comes in tracks 2, 6

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 2 | 2 | `1.45s` in 2; `980ms` in 6 |  |
| `+reverb.kind` | 2 | 2 | `room` in 2, 6 |  |
| `+reverb.mix` | 2 | 2 | `0.19` in 2; `0.16` in 6 |  |
| `+filter.cutoff` | 1 | 1 | `10500` in 2 |  |
| `+reverb.predelay` | 1 | 1 | `17ms` in 2 |  |

## `inside-lane-step`: 2 songs, 2 tracks; as it comes in tracks 2, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 1 | 1 | `42` in 8 |  |
| `+filter.kind` | 1 | 1 | `hp` in 8 |  |

## `jazz-box`: 2 songs, 2 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `layers.0.soft` | 2 | 2 | `0.68` in 1, 10 |  |
| `layers.0.buzz` | 2 | 2 | `0.01` in 1, 10 |  |
| `+filter.cutoff` | 2 | 2 | `145` in 1; `157` in 10 |  |
| `+filter.kind` | 2 | 2 | `hp` in 1, 10 |  |
| `+tape.drive` | 1 | 1 | `0.19` in 10 |  |
| `+tape.mix` | 1 | 1 | `1` in 10 |  |
| `+tape.warmth` | 1 | 1 | `0.5` in 10 |  |
| `+reverb.decay` | 1 | 1 | `2.65s` in 10 |  |
| `+reverb.mix` | 1 | 1 | `0.34` in 10 |  |
| `+reverb.predelay` | 1 | 1 | `20ms` in 10 |  |

## `night-bus-window-breath`: 2 songs, 2 tracks; as it comes in tracks 2, 3

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `146` in 2; `218` in 3 |  |
| `+filter.kind` | 2 | 2 | `hp` in 2, 3 |  |
| `+tape.drive` | 2 | 2 | `0.13` in 2; `0.064` in 3 |  |
| `+tape.mix` | 2 | 2 | `1` in 2, 3 |  |
| `+tape.warmth` | 2 | 2 | `0.53` in 2; `0.46` in 3 |  |
| `+reverb.decay` | 1 | 1 | `3.1s` in 2 |  |
| `+reverb.kind` | 1 | 1 | `plate` in 2 |  |
| `+reverb.mix` | 1 | 1 | `0.27` in 2 |  |
| `+reverb.predelay` | 1 | 1 | `31ms` in 2 |  |

## `towpath-kite`: 2 songs, 2 tracks; as it comes in tracks 4, 5

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `191` in 4; `225` in 5 |  |
| `+filter.kind` | 2 | 2 | `hp` in 4, 5 |  |
| `+tape.drive` | 1 | 1 | `0.12` in 4 |  |
| `+tape.mix` | 1 | 1 | `1` in 4 |  |
| `+tape.warmth` | 1 | 1 | `0.5` in 4 |  |
| `+reverb.decay` | 1 | 1 | `2.85s` in 4 |  |
| `+reverb.mix` | 1 | 1 | `0.28` in 4 |  |
| `+reverb.predelay` | 1 | 1 | `32ms` in 4 |  |
| `+delay.feedback` | 1 | 1 | `0.31` in 5 |  |
| `+delay.mix` | 1 | 1 | `1` in 5 |  |
| `+delay.time` | 1 | 1 | `3/8` in 5 |  |
| `+delay.tone` | 1 | 1 | `3480` in 5 |  |
| `+tremolo.depth` | 1 | 1 | `0.92` in 5 |  |
| `+tremolo.rate` | 1 | 1 | `4.4hz` in 5 |  |

