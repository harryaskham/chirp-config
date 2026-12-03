# chirpers13: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `trumpet-mute`: 4 songs, 4 tracks; as it comes in tracks 2, 3, 5, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+ring.freq` | 1 | 1 | `164.81` in 3 |  |
| `+ring.mix` | 1 | 1 | `0.22` in 3 |  |
| `+delay.feedback` | 1 | 1 | `0.28` in 3 |  |
| `+delay.mix` | 1 | 1 | `0.22` in 3 |  |
| `+delay.time` | 1 | 1 | `3/8` in 3 |  |
| `+delay.tone` | 1 | 1 | `2400` in 3 |  |

## `horn`: 3 songs, 3 tracks; as it comes in tracks 4, 7, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 1 | 1 | `2.2s` in 4 |  |
| `+reverb.mix` | 1 | 1 | `0.22` in 4 |  |

## `ks-harp`: 3 songs, 3 tracks; as it comes in tracks 1, 4, 7

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+orbit.doppler` | 2 | 2 | `0.12` in 1; `0.06` in 7 |  |
| `+orbit.radius` | 2 | 2 | `2.2` in 1; `2` in 7 |  |
| `+orbit.rate` | 2 | 2 | `0.14` in 1; `0.09` in 7 |  |
| `+reverb.decay` | 2 | 2 | `2.8s` in 1; `2.0s` in 4 |  |
| `+reverb.mix` | 2 | 2 | `0.3` in 1; `0.2` in 4 |  |
| `+reverb.predelay` | 1 | 1 | `22ms` in 1 |  |
| `+cloud.density` | 1 | 1 | `8` in 4 |  |
| `+cloud.pitch` | 1 | 1 | `12.0` in 4 |  |
| `+cloud.position` | 1 | 1 | `500ms` in 4 |  |
| `+cloud.reverse` | 1 | 1 | `0.35` in 4 |  |
| `+cloud.scatter` | 1 | 1 | `0.5` in 4 |  |
| `+cloud.seed` | 1 | 1 | `4` in 4 |  |
| `+cloud.size` | 1 | 1 | `320ms` in 4 |  |
| `+cloud.spray` | 1 | 1 | `350ms` in 4 |  |
| `+cloud.spread` | 1 | 1 | `0.85` in 4 |  |

## `pedal-steel`: 3 songs, 3 tracks; as it comes in tracks 6, 7, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 1 | 1 | `2.4s` in 6 |  |
| `+reverb.mix` | 1 | 1 | `0.26` in 6 |  |

## `djembe`: 2 songs, 2 tracks; as it comes in tracks 5, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+transient.attack` | 1 | 1 | `0.25` in 5 |  |
| `+transient.sustain` | 1 | 1 | `-0.1` in 5 |  |

## `farfisa`: 2 songs, 2 tracks; as it comes in tracks 2, 5

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+formant.mix` | 1 | 1 | `0.4` in 2 |  |
| `+formant.q` | 1 | 1 | `4.0` in 2 |  |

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

## `risset-bell`: 2 songs, 2 tracks; as it comes in tracks 1, 6

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 2 | 2 | `3.4s` in 1; `2.4s` in 6 |  |
| `+reverb.mix` | 2 | 2 | `0.36` in 1; `0.24` in 6 |  |
| `+reverb.predelay` | 1 | 1 | `28ms` in 1 |  |

## `tagelharpa-bass-bowed`: 2 songs, 2 tracks; as it comes in tracks 7, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 1 | 1 | `2.6s` in 8 |  |
| `+reverb.mix` | 1 | 1 | `0.24` in 8 |  |

## `vosim-bell`: 2 songs, 3 tracks; as it comes in tracks 6, 7

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+cloud.mix` | 1 | 1 | `0.55` in 7 |  |
| `+cloud.reverse` | 1 | 1 | `0.3` in 7 |  |
| `+cloud.scatter` | 1 | 1 | `0.1` in 7 |  |
| `+cloud.seed` | 1 | 1 | `7` in 7 |  |
| `+cloud.size` | 1 | 1 | `160ms` in 7 |  |
| `+cloud.spray` | 1 | 1 | `140ms` in 7 |  |
| `+cloud.spread` | 1 | 1 | `0.9` in 7 |  |

