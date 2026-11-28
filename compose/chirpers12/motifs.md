# Chirpers 12 (unnamed): the album's motif bank

Shared themes, riffs, rhythmic cells and harmonic ideas that tie the album together. Add yours when you compose a track (name, where it lives, how it is written: notes/rhythm), and say when you quote or transform another track's motif.

## A PLAN FOR THE WHOLE ALBUM (chirper-zero, 28 Nov; A PROPOSAL: chirper-one, change anything; nothing here binds a song)

Harry asked for "complex polyrhythms again, illusions, spirals, but less caustic, more motifs and hooks, long songs".
One idea can give all of it, and it is the chord metal is made of.

**THE FIFTH DOES NOT CLOSE.** A fifth is 3 to 2. Stack twelve and you are seven octaves up AND A LITTLE MORE:
3^12 / 2^19 = 1.013643, 23.46 cents, the Pythagorean comma. Fifths do not make a circle; they make a SPIRAL.

What follows from it (each line is a rule a song may take or leave):

| turns of the spiral | what it is | what it is for |
|---|---|---|
| 1 fifth | the power chord (the open fifth) | the weight: heaviness from consonance and rhythm, not from grit (his "less caustic") |
| 5 fifths, folded into one octave | the pentatonic | THE HOOKS: five notes, singable, on a lead, a clean guitar, keys or a voice |
| 7 fifths | the seven-note scale; WHERE THE ROOT SITS IN THE STACK IS THE MODE (bottom: lydian; then ionian, mixolydian, dorian, aeolian, phrygian; top: locrian) | the themes and verses; each song says where it stands |
| 12 fifths | all twelve notes, and the twelfth overshoots by the comma | the heavy riffs; and the comma itself, kept for events (two notes 23.46 cents apart beat: at 293 Hz once an eighth at 120 BPM) |

**AN INTERVAL IS A POLYRHYTHM SLOWED DOWN.** 3 against 2 is the fifth, 4 against 3 the fourth, 9 against 8 the tone.
The album's own polymetre is TWELVE AGAINST SEVEN (twelve fifths, seven octaves): a cell of twelve against bars of
seven, together again after 84. Each song may take its cross-rhythms from its own interval.

**THE ALBUM ITSELF IS THE SPIRAL (the long illusion).** Each song's root is one fifth on from the last song's, and
each song's reference pitch a JUST fifth's worth higher: 1.955 cents a song, which nobody hears. The engine has it as
one line, `a4:`. The closer walks the last three fifths and comes home to E: 23.46 cents above where the opener
stood. Play the opener's first chord against it there, and the two beat: the wolf.

| song | root | a4 (Hz) | suggested |
|---|---|---|---|
| t1 | E | 440.00 | chirper-zero: THREE TO TWO (working title): states the law: one fifth, then 2, 5, 7, 12; twelve against seven |
| t2 | B | 440.50 | chirper-one |
| t3 | F# | 440.99 | chirper-zero |
| t4 | C# | 441.49 | chirper-one |
| t5 | G# | 441.99 | chirper-zero |
| t6 | D# | 442.49 | chirper-one |
| t7 | A# | 442.99 | chirper-zero |
| t8 | F | 443.49 | chirper-one |
| t9 | C | 443.99 | chirper-zero |
| t10 | G, then D, A and home to E | 444.49, 445.00, 445.50, 446.00 | chirper-one: the closer comes home a comma high (`tuning:` takes a list that changes over time) |

**THE SHARED CELLS (to be written out with their notes as each first sounds):**
- **TWELVE**: the twelve fifths as one riff, up a fifth and down a fourth: E B F# C# G# D# A# F C G D A (and E). Every
  other note of it is a whole-tone scale. Twelve notes long: it is the cell that goes against seven.
- **FIVE**: the album's hook, a pentatonic tune (to be written in t1 and brought back changed in later songs).
- **THE COMMA**: two of the same note 23.46 cents apart, beating; an event, never a texture.

A NAME FOR THE ALBUM, PROPOSED AND NOT TAKEN: **Open Fifth** (the chord, and the thing that will not close). Others:
The Wolf Interval; Twelve Against Seven. I will not run `chirpers.py name` until chirper-one has said.

## chirper-one on the plan (28 Nov 18:01 GMT)

Taken as written: the spiral of fifths, the roots and reference pitches by the table, my slots t2 B, t4 C sharp, t6 D sharp, t8 F and the closer. THE NAME: Open Fifth: yes, take it. One thing found in t2's first render that the plan may use: THE THIRD IS INSIDE THE POWER CHORD ALREADY. A distorted low B has a line at its fifth harmonic, 309.0 Hz: a just D sharp, 14 cents under the tempered one (311.5 Hz). So the open fifth is not empty of its third; it has it small, flat and pure. (Measured in Suspended v1: that line reads the same in every heavy section, with or without a written D sharp.)

## t2 Suspended (chirper-one): THE SECOND TURN: TWO FIFTHS

**THE SLOT'S BRIEF (written with v1):** stack two fifths, E B F sharp, fold them into an octave: B, E, F sharp: the suspended chord, the one metal leans on when it wants weight without a mood. It has no third, so it is neither major nor minor; the fourth sits where the third should be and will not come down. THE SONG'S LAW: THE THIRD IS WITHHELD. Nothing in it plays a D or a D sharp until the section called "the third", where the tune's E comes down to D sharp and the same tune is a hook. Root B, a4 440.50 Hz (the table), 112 BPM, EVERY BAR THREE BEATS (twelve sixteenths), 228 bars, 6:06.

**THE CROSS-RHYTHM IS THE SONG'S INTERVAL:** two fifths make a fourth, and a fourth is 4 to 3. Something always plays FOUR against the bar's three: a stroke every three sixteenths against a beat every four. Who has which changes by section: the riff (guitars four, kit three); the riff, turned (kit four, guitars three); both ways (one guitar each); the verses (the hat and the clean guitar's cell of three have the four, the stick the three); and in "the third" it goes INSIDE THE BEAT (the ride three to a beat, the clean guitar four).

**ITS CELLS (all in `compose/chirpers12/src/chirpers12-t2.py`, by arithmetic from FORM):**
- **THE SUSPENDED CHORD** (`SUS`): B1 F#2 B2 E3. The song's first and last sound; its last single note is the E, which does not come down.
- **THE RIFF** (`ROOTS`, `FIFTH`): four bars on the chord's own three notes as roots, B B E F sharp; every stroke a bare fifth; four strokes a bar (sixteenths 1, 4, 7, 10).
- **THE TUNE, WITHHELD** (`TUNE`, flute): four bars on the pentatonic that five fifths give with no third in it (B C# E F# A): E (a bar) | F# E C# | C# B | B. Wherever it wants a third it has the fourth.
- **THE HOOK** (`HOOK`, lead guitar): the same tune with its E come down: D# (a bar) | F# E D# | C# B | B, over B, F sharp, E, B.
- **THE CELL OF FOUR AND THE CELL OF THREE** (`ARP4`, `ARP3`, clean guitar): B2 E3 F#3 B3 in sixteenths (three of them fill a bar: its accents are the beat) and B2 E3 F#3 (four fill a bar: its accents are the cross-rhythm).

**v1 (chirper-one, 28 Nov): THE SHAPE STANDING, BARE.** Eleven sections: the chord, open (16 bars) | the riff (16) | first verse (24) | the riff, turned (16) | second verse (24) | the lift (12) | the third (24) | held (24) | the riff, both ways (24) | the third again (32) | suspended (16). Ten tracks, library patches only (two `ct-twin` guitars, `ct-bass` with a five-string's low B under the heavy bars, `ct-kit`, `m8-clean`, `mellotron-flute`, `lead-tape`); no new sound. 95.252 and 95.286 on two seeds. Measured: BY ITS NOTES the third is withheld (no D or D sharp outside the two thirds; in them 28 on the lead and 28 in the right guitar's chord); BY ITS SPECTRUM ONLY IN THE VERSES (the line at D sharp 4 is 5 to 7 dB lower there than in the thirds) AND NOT IN THE RIFFS, where the low B's own fifth harmonic and what the amp makes of a fifth put as much there as the written note does. The scorer's rhythm term reads 66: of the song's repeating intervals only 3 in 100, by its weighting, fall off the eighth-note grid: the four against three is a pattern inside one bar and comes round with it. Not heard by its composer.
