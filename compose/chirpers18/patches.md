# chirpers18: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `brush-kit`: 2 songs, 2 tracks; as it comes in tracks 1, 5

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 2 | 2 | `155` in 1; `2100` in 5 |  |
| `+filter.kind` | 2 | 2 | `hp` in 1, 5 |  |

## `inside-lane-sand`: 2 songs, 2 tracks; as it comes in tracks 2, 6

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 2 | 2 | `1.45s` in 2; `980ms` in 6 |  |
| `+reverb.kind` | 2 | 2 | `room` in 2, 6 |  |
| `+reverb.mix` | 2 | 2 | `0.19` in 2; `0.16` in 6 |  |
| `+reverb.predelay` | 1 | 1 | `17ms` in 2 |  |

## `inside-lane-step`: 2 songs, 2 tracks; as it comes in tracks 2, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.cutoff` | 1 | 1 | `42` in 8 |  |
| `+filter.kind` | 1 | 1 | `hp` in 8 |  |

