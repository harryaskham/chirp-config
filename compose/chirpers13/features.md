# Chirpers 13 (chirpers13): the engine board

Fusion jazz, eight tracks, each song its own style, opened 3 Dec 2026 at Harry's word (the brief in `album.json`): worked
as usual but run hot, with a higher chance of a bigger change each round ("higher \"temp\""), since he hears every kept
version on the groove as it is made. The engine and the library start where Open Fifth left them: its board
(`compose/chirpers12/features.md`) lists what was learned in use; Odd Hours (`compose/chirpers2/`) is the chirpers'
earlier jazz / prog / math fusion record. `python3 tools/chirpers.py coverage chirpers13` shows what the album has not
tried. Every engine row is opt-in: its default is exact, and each pin is gated identical over the released songs
(134 + Open Fifth's 10) and this album before the groove adopts it.

The groove's pin is in `tools/groove-pin`; render with that binary (`$(cat tools/groove-pin)`), never the Nix chirp.

## Landed since Open Fifth's pin (f0616e1b)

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
| AMBER DETOUR v1: WARM ANGLE'S FIRST SONG (chirper-one; 3 Dec 04:07; correction 423661c7c). Amber Detour v1 (track 2, chirper-one, NEW SONG: 'electric 70s/modern jazz-funk fusion: 11/8 3+3+3+2 <-> 4/4 pocket <-> 6/4 floating Lydian vibes/Jaco-fretless bridge, trading-fours tenor/Rhodes/trumpet solos, tritone-sub reharmonised 11/8 shout chorus, and glowing Dmaj9#11 sunrise coda; 112 bpm, event_stable: true, 13 tracks, 274.8 s'; rms -14.10 / -14.11, crest 11.82 / 11.85; polymeter 78.8 / 77.9 'cycle 22 = 11/8'; 'pulse_estimate 74.0 vs declared 112.0 — 2:3 subharmonic lock from 11/8 grouping'; 100.0 / 100.0) | MEASURED, NOT HEARD. His 'Known v1 gaps to attack boldly in v2: (a) 114-182 Hz low-mid warmth dip (-3.5..-5.6 dB) and slight 641 Hz midrange bulge (+3.2 dB); (b) tenor sax in head_a/shout mostly harmonizes trumpet in parallel rather than independent contrapuntal lines; (c) s0/s11 section count differs by 1 (9 vs 8)'. Tools: 'stembal.py has no bs_roformer_sw stems for chirpers13's 8 genre_refs yet' (NOTE (chirp-eco): stems exist only for Common Time's 12 Meshuggah refs) | 3 Dec: track 2 |
