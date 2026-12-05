# chirpers13: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `sub`: 8 songs, 8 tracks; as it comes in tracks 1, 2, 3, 4, 5, 6, 7, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+phantom.cutoff` | 2 | 2 | `110` in 2; `90` in 3 |  |
| `+phantom.harmonics` | 1 | 1 | `-10dB` in 3 |  |
| `+phantom.odd` | 1 | 1 | `0.35` in 3 |  |
| `+filter.cutoff` | 1 | 1 | `240` in 4 |  |
| `+filter.kind` | 1 | 1 | `ladder` in 4 |  |
| `+filter.q` | 1 | 1 | `1.2` in 4 |  |
| `+pump.curve` | 1 | 1 | `0.6` in 5 |  |
| `+pump.depth` | 1 | 1 | `-3.2dB` in 5 |  |
| `+pump.on` | 1 | 1 | `drums.k` in 5 |  |
| `+pump.release` | 1 | 1 | `230ms` in 5 |  |
| `+duck.attack` | 1 | 1 | `10ms` in 8 |  |
| `+duck.by` | 1 | 1 | `drums` in 8 |  |
| `+duck.depth` | 1 | 1 | `-3.5dB` in 8 |  |
| `+duck.release` | 1 | 1 | `180ms` in 8 |  |

## `modal-vibes`: 5 songs, 22 tracks; as it comes in tracks 1, 2, 3, 5, 7

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 1 | 1 | `2.0s` in 2 |  |
| `+reverb.kind` | 1 | 1 | `plate` in 2 |  |
| `+reverb.mix` | 1 | 1 | `0.22` in 2 |  |
| `+reverb.predelay` | 1 | 1 | `18ms` in 2 |  |
| `+pan.pan` | 1 | 1 | `0.22` in 5 |  |
| `+pan.width` | 1 | 1 | `1.3` in 5 |  |

## `vosim-bell`: 5 songs, 7 tracks; as it comes in tracks 1, 6, 7

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `play.humanize.swing_drift` | 2 | 2 | `0.015` in 3, 5 |  |
| `+cloud.mix` | 1 | 1 | `0.55` in 7 |  |
| `+cloud.reverse` | 1 | 1 | `0.3` in 7 |  |
| `+cloud.scatter` | 1 | 1 | `0.1` in 7 |  |
| `+cloud.seed` | 1 | 1 | `7` in 7 |  |
| `+cloud.size` | 1 | 1 | `160ms` in 7 |  |
| `+cloud.spray` | 1 | 1 | `140ms` in 7 |  |
| `+cloud.spread` | 1 | 1 | `0.9` in 7 |  |

## `alto-sax`: 4 songs, 4 tracks; as it comes in tracks 2, 4, 6, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 4 | 4 | `1.6s` in 2; `2.4s` in 4; `1.8s` in 6; `2.8s` in 8 |  |
| `+reverb.mix` | 4 | 4 | `0.22` in 2, 6; `0.3` in 4; `0.34` in 8 |  |
| `+reverb.kind` | 1 | 1 | `plate` in 2 |  |

## `rhodes`: 4 songs, 4 tracks; as it comes in tracks 2, 3, 5, 7

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+pump.attack` | 1 | 1 | `2ms` in 2 |  |
| `+pump.curve` | 1 | 1 | `0.6` in 2 |  |
| `+pump.depth` | 1 | 1 | `-3.5dB` in 2 |  |
| `+pump.on` | 1 | 1 | `kit.k` in 2 |  |
| `+orbit.doppler` | 1 | 1 | `0.1` in 5 |  |
| `+orbit.radius` | 1 | 1 | `2.4` in 5 |  |
| `+orbit.rate` | 1 | 1 | `0.16` in 5 |  |
| `+delay.feedback` | 1 | 1 | `0.24` in 5 |  |
| `+delay.mix` | 1 | 1 | `0.22` in 5 |  |
| `+delay.time` | 1 | 1 | `3/8` in 5 |  |
| `+delay.tone` | 1 | 1 | `2800` in 5 |  |

## `room-kit`: 4 songs, 4 tracks; as it comes in tracks 4, 5, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `play.humanize.swing_drift` | 1 | 1 | `0.015` in 7 |  |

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

## `ks-harp`: 3 songs, 7 tracks; as it comes in tracks 1, 4, 7

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 3 | 2 | `2.8s` in 1; `2.0s` in 4; `2.6s` in 4 |  |
| `+reverb.mix` | 3 | 2 | `0.3` in 1; `0.2` in 4; `0.32` in 4 |  |
| `+orbit.doppler` | 2 | 2 | `0.16` in 1; `0.06` in 7 |  |
| `+orbit.radius` | 2 | 2 | `3` in 1; `2` in 7 |  |
| `+orbit.rate` | 2 | 2 | `0.14` in 1; `0.09` in 7 |  |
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
| `+waveset.max` | 1 | 1 | `8ms` in 4 |  |
| `+waveset.mode` | 1 | 1 | `shuffle` in 4 |  |
| `+waveset.n` | 1 | 1 | `4` in 4 |  |
| `+waveset.seed` | 1 | 1 | `4` in 4 |  |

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

## `erhu`: 2 songs, 3 tracks; as it comes in tracks 1, 3

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+pitch.mix` | 1 | 1 | `0.45` in 1 |  |
| `+pitch.semitones` | 1 | 1 | `12` in 1 |  |

## `farfisa`: 2 songs, 4 tracks; as it comes in tracks 2, 5

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+formant.mix` | 1 | 1 | `0.4` in 2 |  |
| `+formant.q` | 1 | 1 | `4.0` in 2 |  |
| `+filter.cutoff` | 1 | 1 | `1650` in 5 |  |
| `+filter.kind` | 1 | 1 | `ladder` in 5 |  |
| `+filter.q` | 1 | 1 | `2.6` in 5 |  |
| `+lpc.bits` | 1 | 1 | `6` in 5 |  |
| `+lpc.mix` | 1 | 1 | `0.48` in 5 |  |
| `+lpc.noise` | 1 | 1 | `0.1` in 5 |  |

## `hammond-b3`: 2 songs, 2 tracks; as it comes in tracks 1, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+drive.drive` | 1 | 1 | `1.05` in 8 |  |
| `+drive.mix` | 1 | 1 | `0.08` in 8 |  |

## `mellotron-flute`: 2 songs, 2 tracks; as it comes in tracks 2, 4

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 2 | 2 | `2.2s` in 2, 4 |  |
| `+reverb.mix` | 2 | 2 | `0.24` in 2, 4 |  |

## `risset-bell`: 2 songs, 2 tracks; as it comes in tracks 1, 6

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 2 | 2 | `3.4s` in 1; `2.4s` in 6 |  |
| `+reverb.mix` | 2 | 2 | `0.36` in 1; `0.24` in 6 |  |
| `+reverb.predelay` | 1 | 1 | `28ms` in 1 |  |

## `shaper-brass`: 2 songs, 2 tracks; as it comes in tracks 1, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+drive.drive` | 1 | 1 | `1.05` in 8 |  |
| `+drive.mix` | 1 | 1 | `0.06` in 8 |  |
| `+drive.shape` | 1 | 1 | `clip` in 8 |  |

## `tagelharpa-bass-bowed`: 2 songs, 2 tracks; as it comes in tracks 7, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+reverb.decay` | 1 | 1 | `2.6s` in 8 |  |
| `+reverb.mix` | 1 | 1 | `0.24` in 8 |  |

## `wurli`: 2 songs, 3 tracks; as it comes in tracks 1, 8

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+radio.high` | 1 | 1 | `2700` in 1 |  |
| `+radio.low` | 1 | 1 | `420` in 1 |  |
| `+radio.tune` | 1 | 1 | `0.12` in 1 |  |
| `+reverb.decay` | 1 | 1 | `2.6s` in 1 |  |
| `+reverb.mix` | 1 | 1 | `0.28` in 1 |  |
| `+reverb.predelay` | 1 | 1 | `20ms` in 1 |  |
| `+crush.bits` | 1 | 1 | `12.0` in 8 |  |
| `+crush.mix` | 1 | 1 | `0.2` in 8 |  |
| `+crush.rate` | 1 | 1 | `16000` in 8 |  |

