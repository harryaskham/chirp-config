# The Rain Index: sound bank

## 07 · Pascal in the Gutters · v1

**Triangle kit.** Five new Tiv-inspired synth patches on pin 13ba4c40, not samples.
The layer names are preset labels. Extend the patches and put extra filters and
sends on the track to preserve the patch gain.

| Patch | Gain (dB) | Use in this song |
|---|---:|---|
| tiv-gbande | −4.7 | Right-hand skin; the other half of the slit-log pattern |
| tiv-indyer | −4.2 | Left-hand log; starts the triangle |
| tiv-gbenda | −8.2 | Dry scrape, one every eleven sixteenths in the pipe sections |
| tiv-korough | −0.5 | Sustained horn, the long version of the borrowed climb |
| tiv-ichegher | −4.9 | Seed rattle filling selected empty cells |

Calibrated on A3 for two beats at 120 bpm, RMS from 20 to 980 ms, target −19 dBFS.
The song rolls the rattle off at 5.4 kHz. Keep it behind the log.

**Pipe.** Three sines at ratios 1, 2.02 and 4.15, relative levels 0, −9 and −20 dB.
A 2 ms attack, 136 ms decay, 0.23 sustain and 87 ms release make the C3 a hard
downbeat. Gate G3 and D4 shorter, and give them less velocity. See the generator.

## 08 · One Stair Missing · v2

**One strike, five heads.** See `tine`, `head` and `remember` in the generator.
Render a two-beat E4 inside the song, without the room. Read the same print
on five tracks. Play it straight on rail. Keep about 17 ms on clack. Skip
73 ms on wake and 117 ms on choir, then crawl across the ring at 0.092 and
0.057 speed. On swell, let pitch and gate set how far back the reverse head
starts, up to the end of the tape. These are new readings of one strike,
not recordings of the last note as played.

**Distance.** Send the three ring parts to a sixteenth-note ping-pong delay
through tape. Let the dry thumb push that return down 12 dB. Bring the dry
voice forward as the chord folds up. For a solo on pin 901887e0 include the
inner track as well: `--solo wake --solo iron`. To hear what the bar loses,
use `--mute clack --mute wake --mute choir --mute swell` on the full song.
