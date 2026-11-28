# chirpers12: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `ct-bass`: 8 songs, 8 tracks; as it comes in tracks 2, 4, 6, 8, 10

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `synth.layers.1.level` | 3 | 3 | `-18dB` in 1, 3, 5 |  |

## `ct-twin`: 5 songs, 10 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `fx.2.cone` | 10 | 5 | `4` in 2, 4, 6, 8, 10; `5` in 2, 4, 6, 8, 10 |  |
| `synth.layers.0.mute` | 10 | 5 | `expr.pm*0.6` in 2, 4, 6, 8, 10 | AGREED |
| `fx.1.tight` | 6 | 3 | `150` in 6, 8, 10 | AGREED |

## `ct-kit-common-time`: 3 songs, 18 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `kit.k.pitch` | 18 | 3 | `B1` in 1, 3; `C2` in 5 |  |
| `kit.t1.pitch` | 18 | 3 | `E3` in 1; `F#3` in 3; `G#3` in 5 |  |
| `kit.t2.pitch` | 18 | 3 | `B2` in 1; `C#3` in 3; `D#3` in 5 |  |
| `kit.t3.pitch` | 18 | 3 | `A2` in 1; `B2` in 3; `C3` in 5 |  |
| `kit.ft.pitch` | 18 | 3 | `E2` in 1; `F#2` in 3; `G#2` in 5 |  |
| `kit.ft2.pitch` | 18 | 3 | `B1` in 1; `C#2` in 3; `D#2` in 5 |  |

## `m8-emg-l`: 3 songs, 4 tracks; as it comes in tracks 1, 3, 5

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `+filter.gain` | 1 | 1 | `24dB` in 5 |  |
| `+filter.kind` | 1 | 1 | `peak` in 5 |  |
| `+filter.q` | 1 | 1 | `30` in 5 |  |
| `+compressor.attack` | 1 | 1 | `3ms` in 5 |  |
| `+compressor.ratio` | 1 | 1 | `8.0` in 5 |  |
| `+compressor.release` | 1 | 1 | `60ms` in 5 |  |
| `+compressor.threshold` | 1 | 1 | `-30dB` in 5 |  |

## `m8-mark`: 3 songs, 6 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `synth.filters.0.cutoff.mod.0.amount` | 6 | 3 | `-2` in 1, 3, 5 | AGREED |
| `synth.layers.0.thump.mod.0.amount` | 6 | 3 | `0.2` in 1, 3, 5 | AGREED |
| `fx.1.file` | 3 | 3 | `jester/cookie-monster` in 1, 3, 5 |  |
| `synth.layers.0.pick` | 3 | 3 | `0.13` in 1, 3, 5 |  |

