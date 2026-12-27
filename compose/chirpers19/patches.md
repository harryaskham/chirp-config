# chirpers19: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `909`: 5 songs, 17 tracks; as it comes in tracks 2, 4, 6, 8, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 17 | 5 | `1920` in 2, 10; `177` in 4, 10; `183` in 2; `3750` in 2; `2930` in 2; `2350` in 4; `216` in 6; `1840` in 6; and 7 more values |  |
| `+filter.kind` | 17 | 5 | `hp` in 2, 4, 6, 8, 10 | AGREED |
| `+delay.feedback` | 2 | 2 | `0.17` in 2, 8 |  |
| `+delay.mix` | 2 | 2 | `0.11` in 2; `0.13` in 8 |  |
| `+delay.ping_pong` | 1 | 1 | `True` in 8 |  |

## `congas`: 2 songs, 2 tracks; as it comes in tracks 4, 6

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `132` in 4; `157` in 6 |  |
| `+filter.kind` | 2 | 2 | `hp` in 4, 6 |  |
| `+delay.feedback` | 1 | 1 | `0.29` in 6 |  |
| `+delay.mix` | 1 | 1 | `0.18` in 6 |  |
| `+delay.ping_pong` | 1 | 1 | `True` in 6 |  |
| `+delay.tone` | 1 | 1 | `2880` in 6 |  |

## `pressure-lock-air`: 2 songs, 2 tracks; as it comes in tracks 6, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+chorus.mix` | 2 | 2 | `0.33` in 6; `0.39` in 10 |  |
| `+reverb.decay` | 2 | 2 | `2.7s` in 6; `2.4s` in 10 |  |
| `+reverb.mix` | 2 | 2 | `0.33` in 6; `0.34` in 10 |  |
| `+duck.attack` | 1 | 1 | `2ms` in 6 |  |
| `+duck.by` | 1 | 1 | `kick` in 6 |  |
| `+duck.depth` | 1 | 1 | `-5dB` in 6 |  |
| `+duck.release` | 1 | 1 | `189ms` in 6 |  |

## `pressure-lock-valve`: 2 songs, 2 tracks; as it comes in tracks 6, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 2 | 2 | `.9s` in 6; `.62s` in 10 |  |
| `+reverb.kind` | 2 | 2 | `plate` in 6; `room` in 10 |  |
| `+reverb.mix` | 2 | 2 | `0.21` in 6; `0.11` in 10 |  |

