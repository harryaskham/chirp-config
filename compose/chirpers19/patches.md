# chirpers19: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `909`: 3 songs, 9 tracks; as it comes in tracks 2, 4, 6

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 9 | 3 | `183` in 2; `1920` in 2; `3750` in 2; `2930` in 2; `177` in 4; `2350` in 4; `216` in 6; `1840` in 6; and 1 more values |  |
| `+filter.kind` | 9 | 3 | `hp` in 2, 4, 6 | AGREED |
| `+delay.feedback` | 1 | 1 | `0.17` in 2 |  |
| `+delay.mix` | 1 | 1 | `0.11` in 2 |  |

## `congas`: 2 songs, 2 tracks; as it comes in tracks 4, 6

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `132` in 4; `157` in 6 |  |
| `+filter.kind` | 2 | 2 | `hp` in 4, 6 |  |
| `+delay.feedback` | 1 | 1 | `0.29` in 6 |  |
| `+delay.mix` | 1 | 1 | `0.18` in 6 |  |
| `+delay.ping_pong` | 1 | 1 | `True` in 6 |  |
| `+delay.tone` | 1 | 1 | `2880` in 6 |  |

