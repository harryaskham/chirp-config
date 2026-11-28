# chirpers12: what the songs did to the patches they share

Written by `tools/patchbank.py census` from each song's plan as committed; do not edit by hand.
A field is what a song set on top of the patch: an override (or its own patch's `extends`), or `+TYPE.PARAM`
for an effect a track adds after the patch. AGREED: one value on more than half of the patch's tracks, in three
songs or more: that is what `patchbank.py succeed` puts in the successor `NAME-2`. The rest each song chose.

## `ct-bass`: 5 songs, 5 tracks; as it comes in tracks 2, 4, 6

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `synth.layers.1.level` | 2 | 2 | `-18dB` in 1, 3 |  |

## `ct-twin`: 3 songs, 6 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `fx.2.cone` | 6 | 3 | `4` in 2, 4, 6; `5` in 2, 4, 6 |  |
| `synth.layers.0.mute` | 6 | 3 | `expr.pm*0.6` in 2, 4, 6 | AGREED |
| `fx.1.tight` | 2 | 1 | `150` in 6 |  |

## `ct-kit-common-time`: 2 songs, 12 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `kit.k.pitch` | 12 | 2 | `B1` in 1, 3 |  |
| `kit.t1.pitch` | 12 | 2 | `E3` in 1; `F#3` in 3 |  |
| `kit.t2.pitch` | 12 | 2 | `B2` in 1; `C#3` in 3 |  |
| `kit.t3.pitch` | 12 | 2 | `A2` in 1; `B2` in 3 |  |
| `kit.ft.pitch` | 12 | 2 | `E2` in 1; `F#2` in 3 |  |
| `kit.ft2.pitch` | 12 | 2 | `B1` in 1; `C#2` in 3 |  |

## `m8-mark`: 2 songs, 4 tracks; never as it comes

| field | tracks | songs | values (the songs) | |
|---|---|---|---|---|
| `synth.filters.0.cutoff.mod.0.amount` | 4 | 2 | `-2` in 1, 3 |  |
| `synth.layers.0.thump.mod.0.amount` | 4 | 2 | `0.2` in 1, 3 |  |
| `fx.1.file` | 2 | 2 | `jester/cookie-monster` in 1, 3 |  |
| `synth.layers.0.pick` | 2 | 2 | `0.13` in 1, 3 |  |

