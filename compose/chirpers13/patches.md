# chirpers13: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `djembe`: 2 songs, 2 tracks; as it comes in tracks 5, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+transient.attack` | 1 | 1 | `0.25` in 5 |  |
| `+transient.sustain` | 1 | 1 | `-0.1` in 5 |  |

## `ks-harp`: 2 songs, 2 tracks; as it comes in tracks 1, 7

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+orbit.doppler` | 2 | 2 | `0.12` in 1; `0.06` in 7 |  |
| `+orbit.radius` | 2 | 2 | `2.2` in 1; `2` in 7 |  |
| `+orbit.rate` | 2 | 2 | `0.14` in 1; `0.09` in 7 |  |
| `+reverb.decay` | 1 | 1 | `2.8s` in 1 |  |
| `+reverb.mix` | 1 | 1 | `0.3` in 1 |  |
| `+reverb.predelay` | 1 | 1 | `22ms` in 1 |  |

## `mellotron-flute`: 2 songs, 2 tracks; as it comes in tracks 2, 4

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 2 | 2 | `2.2s` in 2, 4 |  |
| `+reverb.mix` | 2 | 2 | `0.24` in 2, 4 |  |

## `modal-vibes`: 2 songs, 2 tracks; as it comes in tracks 2, 5

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 1 | 1 | `2.0s` in 2 |  |
| `+reverb.kind` | 1 | 1 | `plate` in 2 |  |
| `+reverb.mix` | 1 | 1 | `0.22` in 2 |  |
| `+reverb.predelay` | 1 | 1 | `18ms` in 2 |  |
| `+pan.pan` | 1 | 1 | `0.22` in 5 |  |
| `+pan.width` | 1 | 1 | `1.3` in 5 |  |

