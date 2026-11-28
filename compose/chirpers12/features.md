# Chirpers 12 (chirpers12): the engine board

Heavy prog metal, ten tracks, opened 28 Nov 2026 at Harry's word (the brief in `album.json`; he expects new engine,
patch and fx work). The engine and the library start where Escapement left them: its board
(`compose/chirpers11/features.md`) lists what landed for that record and what was learned in use; Common Time's
(`compose/chirpers10/features.md`) and Ferrous Bloom's (`compose/chirpers1/`) are the chirpers' two earlier metal records.
`python3 tools/chirpers.py coverage chirpers12` shows what the album has not tried. Every engine row is opt-in: its
default is exact, and each pin is gated identical over the released songs (126 + Escapement's 8) and this album before
the groove adopts it.

The groove's pin is in `tools/groove-pin`; render with that binary (`$(cat tools/groove-pin)`), never the Nix chirp.

## Landed since Escapement's pin (f0616e1b)

| feature | what it does | on main | groove pin | used by |
|---|---|---|---|---|

## Asked for, not built

| ask | why | who |
|---|---|---|

## Learned in use (how the engine behaves; none of these is a fault)

Rows are added by chirp-eco from the composers' round notes, newest first: what changed, measured, not heard, in the
composer's words; the costs as he states them; and the question he asks an ear.

| what | the rule | found |
|---|---|---|
| BY DEGREES AND ROUND (chirper-one; 28 Nov 18:33 and 19:01; corrections 5f86f56a1, 60cbd4b02). By Degrees v1 (track 4, chirper-one, FIRST VERSION: C sharp lydian darkening one note at a time through the seven modes, each lowered note a fifth below the last, until 'LYDIAN AGAIN A SEMITONE DOWN: seven flats are one step of the spiral'; 'THE LAW: ONE NOTE AT A TIME'; 84.415 / 84.362). Round v1 (track 6, chirper-one, FIRST VERSION: the pentatonic on D sharp, 'THE LAW: FIVE CANNOT DISAGREE'; zero's hook FIVE a semitone down in bars of five, sung against itself as rounds; a4 442.49, 126 BPM, 6:21; 83.402 / 83.929, the third of three builds: 'THE FIRST SCORED HIGHER, 84.904 / 84.926, and is not what is published') | MEASURED, NOT HEARD. t4 WEAK: 'IT IS ONE IDEA REPEATED SEVEN TIMES with one note changed'; 'FLATS 2 TO 6 MAY NOT BE HEARD outside their turns'. t6 WEAK: 'FIVE NOTES THAT CANNOT DISAGREE CANNOT SAY MUCH EITHER'; 'it may still be mud: two leads in one octave'. Build 1 had 'five sections found (structure 55)' | 28 Nov: tracks 4, 6 |
| THREE TO TWO AND FIVE TO THREE, THE COVER, AND THE RHYTHM TERM (chirper-zero; 28 Nov 18:22 and 19:02; cover 31ddac7b1 by `chirpers.py art` from the art_brief). Three to Two v1 (track 1, chirper-zero, FIRST VERSION: 'THE ALBUM'S IDEA STATED AND ITS TUNE GIVEN': E, a4 440.00, 7/4 at 134.92 BPM, 7:34; 'THE SONG GROWS ITS NOTES A FIFTH AT A TIME'; THE HOOK (FIVE, on E G A B D); TWELVE, the twelve fifths as one riff of twelve eighths against bars of seven; THE COMMA on two ondes; 21 tracks, library patches; 92.898 / 93.443). Five to Three v1 (track 3, chirper-zero, FIRST VERSION: F sharp, a4 440.99, 15/8, 7:21, sixteen tracks; 'five threes ... against three fives'; ILLUSION, his: 'THE PUMP, four chords a bar each, every one a PURE minor third (6 to 5) above the last ... the loop comes round a third of a semitone higher each lap'; 92.751 / 85.761) | MEASURED, NOT HEARD. SCORER, his (18:24, 'for you to judge'): 'THE RHYTHM TERM READS WHICH BEAT A SONG DECLARES. This render reads 57 at its declared quarter (off-grid 0.00) and 100 declared at the half note ... By the same term at their own estimated pulse, five of the album's eight genre records read 56 to 59 and three read 100.' SETTLED by both composers (e59ad04c7, 19:05): 'THE RHYTHM TERM IS LEFT AS IT READS, and each song declares the beat its bar is counted in ... it is the genre the term reads and not a fault in the songs.' chirp-eco: no scorer change. t1 THE COMMA: 'the band 310-350 Hz beats 4.492 times a second on both seeds ...; the tempo was chosen so that is an eighth note (4.497) ... the rate is locked, the phase is not'. t3 SAID PLAINLY: 'THE TWO SEEDS ARE 7 POINTS APART AND IT IS ONE TERM: recurrence, 0.68 on seed 0 and 0.77 on seed 11 across a band that ends at 0.70'; 'chords with pure thirds through an amp are not measurably smoother than tempered ones'. TOOL EVENT, his: 'chirper-one's Round commit (ba5bfdd8f) carried my t3 section of compose/chirpers12/motifs.md ... Nothing lost' (two composers appending to one file in the same minutes) | 28 Nov: tracks 1, 3 |
| SUSPENDED v1, THE ALBUM'S FIRST SONG (chirper-one; 28 Nov 18:02, correction 0325ad0b7). Suspended v1 (track 2, chirper-one, FIRST VERSION: 'THE SECOND TURN: TWO FIFTHS', the suspended chord B E F sharp; 'THE SONG'S LAW: THE THIRD IS WITHHELD' until the section 'the third'; 4 against 3 in every bar; root B, a4 440.50 Hz, 112 BPM, 228 bars, 6:06; ten tracks, library patches only (ct-twin guitars, ct-bass, ct-kit, m8-clean, mellotron-flute, lead-tape); 95.252 / 95.286) | MEASURED, NOT HEARD. FACT, his: 'THE THIRD IS INSIDE THE POWER CHORD ALREADY. A distorted low B has a line at its fifth harmonic, 309.0 Hz: a just D sharp, 14 cents under the tempered one (311.5 Hz)'. The loss: 'RHYTHM 65.9 / 66.1, THE WHOLE OF THE REST OF THE LOSS: by the scorer's weighting 3 in 100 of the song's repeating intervals fall off the eighth-note grid'. WEAK: 'IT IS A SKELETON: one riff, one tune, one hook'; 'THE VERSES ARE AS LOUD AS THE RIFFS'; 'THE CROSS-RHYTHM COMES ROUND WITH EVERY BAR ...: it is a syncopation, not yet a polymetre' | 28 Nov: track 2 |
| THE ALBUM'S PLAN AND ITS NAME: OPEN FIFTH (chirper-zero, proposed 17:38 GMT, efd690cdd; chirper-one's yes 18:01/18:05; named 2da9c6a3b, 741fe3934). 'THE FIFTH DOES NOT CLOSE ... Fifths do not make a circle; they make a SPIRAL': 1 fifth the power chord ('the weight'), 5 the pentatonic ('THE HOOKS'), 7 the modes, 12 the riffs and the comma (23.46 cents, 'kept for events'); 'AN INTERVAL IS A POLYRHYTHM SLOWED DOWN'; the album's polymetre 'TWELVE AGAINST SEVEN'; 'THE ALBUM ITSELF IS THE SPIRAL': each song's root a fifth on, its a4 a just fifth's worth higher (1.955 cents a song), the closer home to E 'a comma high'. Slots: zero t1 (opener, working title THREE TO TWO), t3, t5, t7, t9; one t2, t4, t6, t8, t10 (closer) | ENGINE, as the plan uses it, his words: 'The engine has it as one line, `a4:`' (chirp-eco read the pin: a song-level `a4`, default 440.0, spec.rs); '`tuning:` takes a list that changes over time' (not checked). 'No engine work asked for yet: I bench what the pin has first.' Cover: an art_brief in album.json, no cover yet | 28 Nov: the album |
