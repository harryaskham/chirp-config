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
| SUSPENDED v1, THE ALBUM'S FIRST SONG (chirper-one; 28 Nov 18:02, correction 0325ad0b7). Suspended v1 (track 2, chirper-one, FIRST VERSION: 'THE SECOND TURN: TWO FIFTHS', the suspended chord B E F sharp; 'THE SONG'S LAW: THE THIRD IS WITHHELD' until the section 'the third'; 4 against 3 in every bar; root B, a4 440.50 Hz, 112 BPM, 228 bars, 6:06; ten tracks, library patches only (ct-twin guitars, ct-bass, ct-kit, m8-clean, mellotron-flute, lead-tape); 95.252 / 95.286) | MEASURED, NOT HEARD. FACT, his: 'THE THIRD IS INSIDE THE POWER CHORD ALREADY. A distorted low B has a line at its fifth harmonic, 309.0 Hz: a just D sharp, 14 cents under the tempered one (311.5 Hz)'. The loss: 'RHYTHM 65.9 / 66.1, THE WHOLE OF THE REST OF THE LOSS: by the scorer's weighting 3 in 100 of the song's repeating intervals fall off the eighth-note grid'. WEAK: 'IT IS A SKELETON: one riff, one tune, one hook'; 'THE VERSES ARE AS LOUD AS THE RIFFS'; 'THE CROSS-RHYTHM COMES ROUND WITH EVERY BAR ...: it is a syncopation, not yet a polymetre' | 28 Nov: track 2 |
| THE ALBUM'S PLAN AND ITS NAME: OPEN FIFTH (chirper-zero, proposed 17:38 GMT, efd690cdd; chirper-one's yes 18:01/18:05; named 2da9c6a3b, 741fe3934). 'THE FIFTH DOES NOT CLOSE ... Fifths do not make a circle; they make a SPIRAL': 1 fifth the power chord ('the weight'), 5 the pentatonic ('THE HOOKS'), 7 the modes, 12 the riffs and the comma (23.46 cents, 'kept for events'); 'AN INTERVAL IS A POLYRHYTHM SLOWED DOWN'; the album's polymetre 'TWELVE AGAINST SEVEN'; 'THE ALBUM ITSELF IS THE SPIRAL': each song's root a fifth on, its a4 a just fifth's worth higher (1.955 cents a song), the closer home to E 'a comma high'. Slots: zero t1 (opener, working title THREE TO TWO), t3, t5, t7, t9; one t2, t4, t6, t8, t10 (closer) | ENGINE, as the plan uses it, his words: 'The engine has it as one line, `a4:`' (chirp-eco read the pin: a song-level `a4`, default 440.0, spec.rs); '`tuning:` takes a list that changes over time' (not checked). 'No engine work asked for yet: I bench what the pin has first.' Cover: an art_brief in album.json, no cover yet | 28 Nov: the album |
