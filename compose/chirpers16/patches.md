# chirpers16: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `909`: 9 songs, 22 tracks; as it comes in tracks 1, 2, 3, 4, 5, 6, 7, 8, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 9 | 5 | `8000` in 2; `225` in 2; `9500` in 2; `370` in 2; `1640Hz` in 4; `14200` in 5; `8600` in 6; `11700` in 6; and 1 more values |  |
| `+filter.kind` | 3 | 2 | `hp` in 2; `peak` in 4 |  |
| `+filter.gain` | 1 | 1 | `-4.6dB` in 4 |  |
| `+filter.q` | 1 | 1 | `1.75` in 4 |  |
| `+crush.bits` | 1 | 1 | `9.0` in 6 |  |
| `+crush.mix` | 1 | 1 | `0.45` in 6 |  |
| `+crush.rate` | 1 | 1 | `14000` in 6 |  |

## `juno-pad`: 4 songs, 4 tracks; as it comes in tracks 3, 4, 6, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 4 | 4 | `145` in 3; `220` in 4; `250` in 6; `165` in 8 |  |
| `+filter.kind` | 4 | 4 | `hp` in 3, 4, 6, 8 | AGREED |

## `808`: 3 songs, 3 tracks; as it comes in tracks 1, 7, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `33` in 7; `710` in 9 |  |
| `+pump.attack` | 1 | 1 | `1ms` in 1 |  |
| `+pump.depth` | 1 | 1 | `-4dB` in 1 |  |
| `+pump.on` | 1 | 1 | `kick.k` in 1 |  |
| `+pump.release` | 1 | 1 | `110ms` in 1 |  |
| `+filter.kind` | 1 | 1 | `hp` in 7 |  |

## `pad-glass`: 3 songs, 3 tracks; as it comes in tracks 1, 2, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 3 | 3 | `320` in 1; `370` in 2; `190` in 9 |  |
| `+filter.kind` | 3 | 3 | `hp` in 1, 2, 9 | AGREED |

## `selkup-tyldy`: 3 songs, 3 tracks; as it comes in tracks 1, 3, 5

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+glitchbox.activity` | 2 | 2 | `0.65` in 1; `0.83` in 5 |  |
| `+glitchbox.kind` | 2 | 2 | `tensor` in 1, 5 |  |
| `+glitchbox.mix` | 2 | 2 | `0.46` in 1; `0.41` in 5 |  |
| `+glitchbox.pitch` | 2 | 2 | `0.65` in 1; `0.71` in 5 |  |
| `+glitchbox.size` | 2 | 2 | `0.26` in 1; `0.15` in 5 |  |
| `+glitchbox.tone` | 2 | 2 | `0.65` in 1; `0.66` in 5 |  |
| `+glitchbox.spread` | 1 | 1 | `0.74` in 1 |  |
| `+filter.cutoff` | 1 | 1 | `600` in 3 |  |
| `+filter.kind` | 1 | 1 | `hp` in 3 |  |

## `acid-reese`: 2 songs, 2 tracks; as it comes in tracks 2, 5

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `95` in 2; `68` in 5 |  |
| `+filter.kind` | 2 | 2 | `hp` in 2, 5 |  |

## `chamorro-belembao`: 2 songs, 2 tracks; as it comes in tracks 1, 2

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `165` in 1; `340` in 2 |  |
| `+filter.kind` | 2 | 2 | `hp` in 1, 2 |  |

## `chamorro-piao`: 2 songs, 2 tracks; as it comes in tracks 2, 3

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `5200` in 2; `180` in 3 |  |
| `+filter.kind` | 1 | 1 | `hp` in 3 |  |

## `makonde-dimbila`: 2 songs, 2 tracks; as it comes in tracks 1, 3

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+echobox.feedback` | 1 | 1 | `0.32` in 1 |  |
| `+echobox.kind` | 1 | 1 | `sde3000` in 1 |  |
| `+echobox.mix` | 1 | 1 | `0.27` in 1 |  |
| `+echobox.mod_depth` | 1 | 1 | `0.14` in 1 |  |
| `+echobox.spread` | 1 | 1 | `0.78` in 1 |  |
| `+echobox.time` | 1 | 1 | `0.34` in 1 |  |
| `+echobox.tone` | 1 | 1 | `0.6` in 1 |  |
| `+glitchbox.activity` | 1 | 1 | `0.75` in 3 |  |
| `+glitchbox.kind` | 1 | 1 | `tensor` in 3 |  |
| `+glitchbox.mix` | 1 | 1 | `0.49` in 3 |  |
| `+glitchbox.pitch` | 1 | 1 | `0.58` in 3 |  |
| `+glitchbox.size` | 1 | 1 | `0.24` in 3 |  |
| `+glitchbox.spread` | 1 | 1 | `0.64` in 3 |  |
| `+glitchbox.tone` | 1 | 1 | `0.63` in 3 |  |
| `+filter.cutoff` | 1 | 1 | `4800` in 3 |  |

## `nias-druri`: 2 songs, 2 tracks; as it comes in tracks 4, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `4700` in 4; `126` in 9 |  |
| `+filter.kind` | 2 | 2 | `hp` in 4, 9 |  |

## `nias-faritia`: 2 songs, 2 tracks; as it comes in tracks 4, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `6950` in 4; `270` in 9 |  |
| `+filter.kind` | 1 | 1 | `hp` in 9 |  |

## `piano-felt`: 2 songs, 2 tracks; as it comes in tracks 8, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `155` in 8; `190` in 9 |  |
| `+filter.kind` | 2 | 2 | `hp` in 8, 9 |  |
| `+granular.feedback` | 1 | 1 | `0.18` in 9 |  |
| `+granular.mix` | 1 | 1 | `0.84` in 9 |  |
| `+granular.size` | 1 | 1 | `0.66` in 9 |  |
| `+granular.spread` | 1 | 1 | `0.84` in 9 |  |

## `tiv-indyer`: 2 songs, 2 tracks; as it comes in tracks 7, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `115` in 7; `120` in 8 |  |
| `+filter.kind` | 2 | 2 | `hp` in 7, 8 |  |

## `yami-sira`: 2 songs, 2 tracks; as it comes in tracks 4, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `5600` in 4; `170` in 9 |  |
| `+filter.kind` | 1 | 1 | `hp` in 9 |  |
| `+delay.feedback` | 1 | 1 | `0.28` in 9 |  |
| `+delay.mix` | 1 | 1 | `0.2` in 9 |  |
| `+delay.ping_pong` | 1 | 1 | `True` in 9 |  |
| `+delay.tone` | 1 | 1 | `2450` in 9 |  |

## `yami-vakong`: 2 songs, 2 tracks; as it comes in tracks 4, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `160` in 4; `255` in 9 |  |
| `+filter.kind` | 2 | 2 | `hp` in 4, 9 |  |

