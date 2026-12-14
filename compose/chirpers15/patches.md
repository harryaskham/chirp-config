# chirpers15: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `makonde-chipekwa`: 4 songs, 6 tracks; as it comes in tracks 1, 3, 5, 7

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 6 | 4 | `4600Hz` in 1; `1500Hz` in 1; `420Hz` in 3; `440Hz` in 5; `340Hz` in 7; `360Hz` in 7 |  |
| `+filter.kind` | 4 | 3 | `hp` in 3, 5, 7 | AGREED |
| `+broadcast.band` | 3 | 3 | `0.56` in 3, 5; `0.54` in 1 |  |
| `+broadcast.drive` | 3 | 3 | `0.54` in 3, 5; `0.52` in 1 |  |
| `+broadcast.kind` | 3 | 3 | `walkie` in 1, 5; `dubcast` in 3 |  |
| `+broadcast.mix` | 3 | 3 | `0.58` in 1; `0.64` in 3; `0.62` in 5 |  |
| `+broadcast.spread` | 3 | 3 | `0.56` in 1, 5; `0.54` in 3 |  |
| `+broadcast.squelch` | 3 | 3 | `0.28` in 1, 3, 5 |  |
| `+broadcast.tune` | 3 | 3 | `0.56` in 3, 5; `0.52` in 1 |  |
| `+lofibox.age` | 3 | 3 | `0.54` in 1, 7; `0.48` in 5 |  |
| `+lofibox.mix` | 3 | 3 | `0.62` in 1; `0.56` in 5; `0.66` in 7 |  |
| `+lofibox.noise` | 3 | 3 | `0.0` in 1, 5, 7 |  |
| `+lofibox.spread` | 3 | 3 | `0.56` in 1; `0.54` in 5; `0.48` in 7 |  |
| `+lofibox.tone` | 3 | 3 | `0.36` in 1; `0.4` in 5; `0.44` in 7 |  |
| `+lofibox.wobble` | 3 | 3 | `0.72` in 1; `0.54` in 5; `0.84` in 7 |  |
| `+lofibox.kind` | 2 | 2 | `warpedvinyl` in 1, 7 |  |

## `makonde-dimbila`: 4 songs, 7 tracks; as it comes in tracks 1, 3, 5, 7

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 7 | 4 | `360Hz` in 1, 7; `420Hz` in 3; `240Hz` in 5; `440Hz` in 5 |  |
| `+filter.kind` | 7 | 4 | `hp` in 1, 3, 5, 7 | AGREED |
| `+lofibox.age` | 6 | 4 | `0.52` in 3, 5; `0.54` in 1, 7 |  |
| `+lofibox.kind` | 6 | 4 | `warpedvinyl` in 1, 3, 5, 7 | AGREED |
| `+lofibox.mix` | 6 | 4 | `0.64` in 1; `0.62` in 3; `0.6` in 3; `0.56` in 5; `0.58` in 5; `0.66` in 7 |  |
| `+lofibox.noise` | 6 | 4 | `0.0` in 1, 3, 5, 7 | AGREED |
| `+lofibox.spread` | 6 | 4 | `0.54` in 1, 3, 5; `0.56` in 3, 5; `0.48` in 7 |  |
| `+lofibox.tone` | 6 | 4 | `0.3` in 3; `0.4` in 5; `0.36` in 1; `0.44` in 7 |  |
| `+lofibox.wobble` | 6 | 4 | `0.7` in 3, 5; `0.76` in 1; `0.74` in 3; `0.82` in 7 |  |
| `+broadcast.band` | 1 | 1 | `0.56` in 5 |  |
| `+broadcast.drive` | 1 | 1 | `0.52` in 5 |  |
| `+broadcast.kind` | 1 | 1 | `dubcast` in 5 |  |
| `+broadcast.mix` | 1 | 1 | `0.6` in 5 |  |
| `+broadcast.spread` | 1 | 1 | `0.56` in 5 |  |
| `+broadcast.squelch` | 1 | 1 | `0.28` in 5 |  |
| `+broadcast.tune` | 1 | 1 | `0.56` in 5 |  |
| `+djfx.depth` | 1 | 1 | `0.6` in 7 |  |
| `+djfx.drive` | 1 | 1 | `0.38` in 7 |  |
| `+djfx.kind` | 1 | 1 | `cassette404` in 7 |  |
| `+djfx.mix` | 1 | 1 | `0.58` in 7 |  |
| `+djfx.rate` | 1 | 1 | `0.44` in 7 |  |
| `+djfx.spread` | 1 | 1 | `0.44` in 7 |  |
| `+djfx.tone` | 1 | 1 | `0.44` in 7 |  |

## `makonde-lipiko`: 4 songs, 4 tracks; as it comes in tracks 1, 3, 5, 7

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 4 | 4 | `130Hz` in 3, 5; `140Hz` in 1; `85Hz` in 7 |  |
| `+filter.kind` | 4 | 4 | `hp` in 1, 3, 5, 7 | AGREED |
| `+lofibox.age` | 3 | 3 | `0.54` in 1, 3, 5 | AGREED |
| `+lofibox.kind` | 3 | 3 | `warpedvinyl` in 1, 3, 5 | AGREED |
| `+lofibox.mix` | 3 | 3 | `0.42` in 1, 3, 5 | AGREED |
| `+lofibox.noise` | 3 | 3 | `0.0` in 1, 3, 5 | AGREED |
| `+lofibox.spread` | 3 | 3 | `0.4` in 1, 3, 5 | AGREED |
| `+lofibox.tone` | 3 | 3 | `0.34` in 3, 5; `0.36` in 1 |  |
| `+lofibox.wobble` | 3 | 3 | `0.52` in 1, 3, 5 | AGREED |

## `makonde-mkulungwa`: 4 songs, 5 tracks; as it comes in tracks 1, 3, 5, 7

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 5 | 4 | `440Hz` in 3, 5; `4800Hz` in 1; `380Hz` in 7; `120Hz` in 7 |  |
| `+lofibox.age` | 4 | 3 | `0.52` in 3, 5; `0.56` in 7 |  |
| `+lofibox.kind` | 4 | 3 | `warpedvinyl` in 5, 7; `genloss` in 3 |  |
| `+lofibox.mix` | 4 | 3 | `0.58` in 3; `0.6` in 5; `0.66` in 7; `0.42` in 7 |  |
| `+lofibox.noise` | 4 | 3 | `0.0` in 3, 5, 7 | AGREED |
| `+lofibox.spread` | 4 | 3 | `0.54` in 3; `0.58` in 5; `0.5` in 7; `0.4` in 7 |  |
| `+lofibox.tone` | 4 | 3 | `0.4` in 3, 5; `0.44` in 7; `0.32` in 7 |  |
| `+lofibox.wobble` | 4 | 3 | `0.68` in 3; `0.72` in 5; `0.82` in 7; `0.52` in 7 |  |
| `+filter.kind` | 4 | 3 | `hp` in 3, 5, 7 | AGREED |
| `+broadcast.band` | 2 | 2 | `0.54` in 1; `0.56` in 3 |  |
| `+broadcast.drive` | 2 | 2 | `0.54` in 1, 3 |  |
| `+broadcast.kind` | 2 | 2 | `mediumwave` in 1, 3 |  |
| `+broadcast.mix` | 2 | 2 | `0.62` in 1, 3 |  |
| `+broadcast.spread` | 2 | 2 | `0.56` in 1; `0.58` in 3 |  |
| `+broadcast.squelch` | 2 | 2 | `0.3` in 1, 3 |  |
| `+broadcast.tune` | 2 | 2 | `0.54` in 1; `0.56` in 3 |  |

## `makonde-njuga`: 4 songs, 4 tracks; as it comes in tracks 1, 3, 5, 7

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 4 | 4 | `360Hz` in 1, 7; `420Hz` in 3; `440Hz` in 5 |  |
| `+filter.kind` | 4 | 4 | `hp` in 1, 3, 5, 7 | AGREED |
| `+lofibox.age` | 4 | 4 | `0.54` in 3, 5, 7; `0.56` in 1 | AGREED |
| `+lofibox.kind` | 4 | 4 | `warpedvinyl` in 1, 3, 5; `genloss` in 7 | AGREED |
| `+lofibox.mix` | 4 | 4 | `0.62` in 3, 5; `0.64` in 1; `0.68` in 7 |  |
| `+lofibox.noise` | 4 | 4 | `0.0` in 1, 3, 5, 7 | AGREED |
| `+lofibox.spread` | 4 | 4 | `0.52` in 1, 3, 5; `0.46` in 7 | AGREED |
| `+lofibox.tone` | 4 | 4 | `0.4` in 3, 5; `0.42` in 1; `0.44` in 7 |  |
| `+lofibox.wobble` | 4 | 4 | `0.72` in 3, 5; `0.74` in 1; `0.8` in 7 |  |
| `+broadcast.band` | 3 | 3 | `0.56` in 3, 5; `0.54` in 1 |  |
| `+broadcast.drive` | 3 | 3 | `0.54` in 1, 3, 5 | AGREED |
| `+broadcast.mix` | 3 | 3 | `0.62` in 3, 5; `0.6` in 1 |  |
| `+broadcast.spread` | 3 | 3 | `0.58` in 3, 5; `0.56` in 1 |  |
| `+broadcast.squelch` | 3 | 3 | `0.28` in 1, 3, 5 | AGREED |
| `+broadcast.tune` | 3 | 3 | `0.56` in 3, 5; `0.54` in 1 |  |
| `+broadcast.kind` | 2 | 2 | `vinylradio` in 1, 3 |  |

