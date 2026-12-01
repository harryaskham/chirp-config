# chirpers12: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `ct-bass`: 10 songs, 11 tracks; as it comes in tracks 2, 4, 6, 8, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `synth.layers.1.level` | 6 | 5 | `-18dB` in 1, 3, 5, 7, 9 | AGREED |
| `+phantom.cutoff` | 1 | 1 | `160` in 9 |  |
| `+phantom.harmonics` | 1 | 1 | `6dB` in 9 |  |
| `+phantom.remove` | 1 | 1 | `1.0` in 9 |  |

## `mellotron-strings`: 6 songs, 6 tracks; as it comes in tracks 1, 3, 5, 7, 9

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `fx.2.kind` | 1 | 1 | `room` in 2 |  |
| `fx.2.decay` | 1 | 1 | `1.8s` in 2 |  |

## `ct-clean`: 5 songs, 5 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `synth.layers.0.tune_sounding` | 5 | 5 | `true` in 1, 3, 5, 7, 9 | AGREED |

## `ct-glass`: 5 songs, 5 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `synth.layers.0.tune_sounding` | 5 | 5 | `true` in 1, 3, 5, 7, 9 | AGREED |

## `ct-kit-common-time`: 5 songs, 30 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `kit.k.pitch` | 30 | 5 | `C2` in 5, 7, 9; `B1` in 1, 3 | AGREED |
| `kit.t1.pitch` | 30 | 5 | `E3` in 1; `F#3` in 3; `G#3` in 5; `A#3` in 7; `G3` in 9 |  |
| `kit.t2.pitch` | 30 | 5 | `B2` in 1; `C#3` in 3; `D#3` in 5; `F3` in 7; `E3` in 9 |  |
| `kit.t3.pitch` | 30 | 5 | `C3` in 5, 9; `A2` in 1; `B2` in 3; `E3` in 7 |  |
| `kit.ft.pitch` | 30 | 5 | `E2` in 1; `F#2` in 3; `G#2` in 5; `A#2` in 7; `G2` in 9 |  |
| `kit.ft2.pitch` | 30 | 5 | `B1` in 1; `C#2` in 3; `D#2` in 5; `E2` in 7; `C2` in 9 |  |

## `ct-twin`: 5 songs, 10 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `fx.2.cone` | 10 | 5 | `4` in 2, 4, 6, 8, 10; `5` in 2, 4, 6, 8, 10 |  |
| `synth.layers.0.mute` | 10 | 5 | `expr.pm*0.6` in 2, 4, 6, 8, 10 | AGREED |
| `fx.1.tight` | 10 | 5 | `150` in 2, 4, 6, 8, 10 | AGREED |
| `synth.layers.0.tune_sounding` | 2 | 1 | `true` in 2 |  |

## `fs-lead`: 5 songs, 10 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `synth.layers.0.tune_sounding` | 10 | 5 | `true` in 1, 3, 5, 7, 9 | AGREED |
| `synth.pitch.mod.0.amount` | 10 | 5 | `0.05` in 1, 3, 5, 7, 9 | AGREED |
| `synth.pitch.mod.1.amount` | 10 | 5 | `0.01` in 1, 3, 5, 7, 9 | AGREED |
| `fx.6.mix` | 10 | 5 | `0` in 1, 3, 5, 7, 9 | AGREED |

## `lead-tape`: 5 songs, 8 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `fx.6.kind` | 8 | 5 | `room` in 2, 4, 6, 8, 10 | AGREED |
| `fx.6.decay` | 8 | 5 | `1.8s` in 2, 4, 6, 8, 10 | AGREED |
| `synth.layers.0.tune_sounding` | 8 | 5 | `true` in 2, 4, 6, 8, 10 | AGREED |
| `fx.4.mix` | 1 | 1 | `0` in 6 |  |
| `fx.6.mix` | 1 | 1 | `0.06` in 6 |  |
| `fx.3.bands.0.gain` | 1 | 1 | `-3dB` in 6 |  |
| `fx.3.bands.1.gain` | 1 | 1 | `3dB` in 6 |  |

## `m8-clean`: 5 songs, 5 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `synth.layers.0.tune_sounding` | 5 | 5 | `true` in 2, 4, 6, 8, 10 | AGREED |
| `+reverb.decay` | 1 | 1 | `2.5s` in 6 |  |
| `+reverb.kind` | 1 | 1 | `room` in 6 |  |
| `+reverb.mix` | 1 | 1 | `0.5` in 6 |  |

## `m8-emg-l`: 5 songs, 6 tracks; as it comes in tracks 5

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `synth.layers.0.tune_sounding` | 5 | 5 | `true` in 1, 3, 5, 7, 9 | AGREED |
| `+filter.gain` | 1 | 1 | `24dB` in 5 |  |
| `+filter.kind` | 1 | 1 | `peak` in 5 |  |
| `+filter.q` | 1 | 1 | `30` in 5 |  |
| `+compressor.attack` | 1 | 1 | `3ms` in 5 |  |
| `+compressor.ratio` | 1 | 1 | `8.0` in 5 |  |
| `+compressor.release` | 1 | 1 | `60ms` in 5 |  |
| `+compressor.threshold` | 1 | 1 | `-30dB` in 5 |  |

## `m8-emg-r`: 5 songs, 5 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `synth.layers.0.tune_sounding` | 5 | 5 | `true` in 1, 3, 5, 7, 9 | AGREED |

## `m8-mark`: 5 songs, 10 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `synth.filters.0.cutoff.mod.0.amount` | 10 | 5 | `-2` in 1, 3, 5, 7, 9 | AGREED |
| `synth.layers.0.thump.mod.0.amount` | 10 | 5 | `0.2` in 1, 3, 5, 7, 9 | AGREED |
| `synth.layers.0.tune_sounding` | 10 | 5 | `true` in 1, 3, 5, 7, 9 | AGREED |
| `fx.1.file` | 5 | 5 | `jester/cookie-monster` in 1, 3, 5, 7, 9 |  |
| `synth.layers.0.pick` | 5 | 5 | `0.13` in 1, 3, 5, 7, 9 |  |

