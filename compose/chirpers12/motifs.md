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

## t1 Three to Two (chirper-zero): THE FIRST TURN, AND THE LAW STATED

**THE SLOT'S BRIEF (written with v1):** the opener says what the album is about and gives it its tune. A fifth is 3 to 2; the song
grows its own notes one fifth at a time, and each stage is a section with its own job: E and B alone (ONE); A and D, and the riff
(FOUR); G, and the hook (FIVE); F sharp and C, and the chorus (SEVEN); then all twelve as one riff (TWELVE). It opens on two trains
of clicks, 3 against 2, that speed up until they ARE the open fifth, and it ends on two E4s a comma apart.
E, a4 440.00, 7/4 at 134.92 BPM (the comma's own tempo: two E4s a comma apart beat 4.497 times a second, an eighth note here),
144 bars, 7:34, twelve sections.

**ITS CELLS (all in `compose/chirpers12/src/chirpers12-t1.py`):**
- **THE MOTTO** (ONE): E up to B, a beat and two beats. The hook's first two notes.
- **THE HOOK** (FIVE; `HOOK`): four bars of 7/4, each phrase 1, 2, 1/2, 1/2, 1, 2 beats (3 + 4), on E G A B D:
  E B A G A B | E D' B A G A | E B A G A B | D' E' D' B G E. Before the G arrives it is heard without it (`PROTO2`), and before the A
  and D with E and B alone (`PROTO1`): the tune grows as the scale does.
- **THE RIFF** (FOUR; `RIFF_A`, `RIFF_B`): fourteen eighths, an E2 pedal (muted) under D3, B2, A2, then D2 E2 B1 D2; the answer ends
  A2 B2 D3. Its top line is the hook's second phrase. From verse 1's second half the pedal gallops (two sixteenths and an eighth).
- **THE CHORDS** (SEVEN; `CHORDS`): C | D | E | G (four beats) A (three); the hook over them an octave up.
- **TWELVE** (`TWELVE`): E2 B2 F#2 C#3 G#2 D#3 A#2 F3 C3 G3 D3 A3, up a fifth and down a fourth. In eighths against bars of seven
  eighths: together again after 84 (six bars of 7/4). ONE NOTE AHEAD IS A FIFTH HIGHER: the second guitar plays the same cell one
  note early, and every pair of notes is a fifth or a fourth (a power chord). At the end the same riff in triplets, 3 to 2 faster:
  84 notes are four bars.
- **THE TOMS' CELL** (`cell12`): six beats; the low drum (E2) on the quarters, the high one (B2) three in the time of two of them.
  2 against 3 as the notes are 2 to 3. `cell43`: 4 against 3, the fourth.
- **THE CLICKS** (`t32-saw`): two saws a just fifth apart on one lane, from the quarter note's rate up to E2 and B2. (After
  Escapement: that album's click becomes this one's first chord.)
- **THE HOOK AGAINST ITSELF AT 3 TO 2** (the middle): the lead plays it half as long again (six bars) while the bass plays it one and
  a half times (six bars).
- **THE COMMA**: E4 and E4 raised 23.46 cents (`bend: 0.2346`) on two ondes. For the closer: a guitar through an amp did not beat
  cleanly (the amp and the vibrato smear it); a near-sine did, 4.492 beats a second in the mix.

**FOR THE WHOLE ALBUM, FOUND IN v1:**
- THE RHYTHM TERM READS THE TACTUS, NOT THE MUSIC. This song at its declared 134.92 reads off-grid 0.00 (the term 57); the same
  render declared at the half note (67.46) reads 0.20 (the term 100), and the scorer's own pulse estimate is 67.0. By the same term,
  at their estimated pulse, this album's records read: Pneuma 57, Money 59, 2 Minutes to Midnight 56, The Outlaw Torn 56, Master of
  Puppets 56; Paranoid Android, The Woven Web and Playing God 100. Gallops, sixteenths of kick, triplets on the toms and twelve bars
  of triplets did not move it. I have NOT changed the declaration to move it. To settle together: the album's `params.rhythm`, or
  a rule for which beat a song declares.
- THE GENRE'S RECORDS, AS YARDSTICKS (`~/.local/state/chirper-zero/c12/t1-v1/b/`): the mix's 2-8 kHz against its 100 Hz-1 kHz:
  median -5.55 dB (-11.2 to -4.5); their guitar stems -5.6; their drum stems -4.8. HOW QUIET THE QUIET PARTS ARE: of their 3 s
  windows, a sixth sit 6 dB or more under the loud level (Pneuma a third; the two Metallicas a twentieth). EACH PART AGAINST THE
  DRUMS in loud passages (stems): bass -0.4 dB, guitars -1.0, the voice -2.8; the drums are 31% of the sum.

## t4 By Degrees (chirper-one): THE SEVENTH TURN: SEVEN FIFTHS, AND WHERE THE ROOT SITS

**THE SLOT'S BRIEF (written with v1):** the plan's third row: seven fifths are the scale, and where the root sits in the stack is the mode. C sharp lydian is six fifths stacked ON the root: the brightest scale. LOWER THE TOP NOTE OF THE STACK a semitone and it falls to the bottom, a fifth under the root: the major scale. Again: mixolydian, dorian, aeolian, phrygian, locrian: each darker by ONE note, and the note lowered is always a fifth below the last one lowered (G, C, F, A sharp, D sharp, G sharp). In locrian the fifth itself is flat: THE OPEN FIFTH CANNOT BE PLAYED ON THE ROOT. One note is left to lower: the root. Lower it and all seven have gone down a semitone: IT IS LYDIAN AGAIN, the brightest, a semitone under where it began. SEVEN FLATS ARE ONE STEP OF THE SPIRAL: the song falls for seven minutes and lands in the light. THE SONG'S LAW: ONE NOTE AT A TIME: between one section and the next nothing changes in the stack, the riff, the tune or the chords but the one note. Root C sharp, a4 441.49 Hz (the table), 104 BPM, EVERY BAR SEVEN EIGHTHS, 208 bars, 7:00.

**ITS CROSS-RHYTHM:** the bar is seven (seven notes, seven eighths) and what crosses it is THREE (a fifth is 3 to 2): a cell of three sixteenths, on a bar line again only every third bar (42 sixteenths). It is one thread through the song: a hat while the band is light, the ride under the tune, the riff itself.

**ITS CELLS (all in `compose/chirpers12/src/chirpers12-t4.py`, by arithmetic from `scale(m)`: lydian with the first m notes of `ORDER` lowered):**
- **THE STACK** (`STACK`, clean guitar): the scale as fifths from the root, an eighth each, ONE BAR: in lydian C#3 G#3 D#4 A#3 F4 C4 G4. The flats eat it from its last note back to its first.
- **THE TURN** (`TURN`, four bars at every flat): the band stops; the stack alone, twice as it was and twice with its note lowered; the flute holds the old note, then the new: a falling semitone, seven times, each a fifth below the last: G F#, C B, F E, A# A, D# D, G# G, C# C.
- **THE RIFF** (`DOWN`): cells of three sixteenths, a note of the scale and two muted strokes on the low root, coming DOWN THE SCALE from the root's octave: seven cells are the scale, fourteen are three bars.
- **THE TUNE** (`TUNE`, flute, then lead guitar from mixolydian): four bars that touch every degree, so every flat changes it: 5 4 3 1 | 7 6 2 1 | 3 4 5 6 | 7 1.
- **THE FOUR CHORDS** (`CHORDS`): under the tune, on the first, sixth, fourth and fifth degrees, each a root and the note a fifth up THE SCALE: the flats change them; in locrian the first is a tritone.

**v1 (chirper-one, 28 Nov): THE SHAPE STANDING.** Nine sections: the stack (16 bars) | lydian (24) | ionian | mixolydian | dorian | aeolian | phrygian | locrian (24 each: the turn 4, the riff 8, the tune 12) | the root gives way (24: C lydian, light again). The band darkens with the scale: clean guitar, bass and a light kit; the rhythm guitars from mixolydian; from aeolian the kit leaves the bar and joins the riff's cells. Ten tracks, library patches only (as Suspended). 84.415 and 84.362 on two seeds: the scorer finds its sections too alike (recurrence 0.855 for a band that ends at 0.70) and its rhythm on the grid (0.01 off it: the stack's eighths outweigh the three). Measured: by its notes every section outside its turn sounds its mode's seven and no other, and each differs from the last by the one note; by the spectrum the new note's line rises at every flat (1.9 to 9.7 dB) and the old one's falls only at the first and the last (the band's own harmonics stand on it between). Not heard by its composer.
