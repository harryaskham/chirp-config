# Demo Tape (chirpers14): the engine and instrument board

Opened 5 Dec 2026 at Harry's word (the brief in `album.json`, his words verbatim): Warm Angle is cut, and chirper-zero
and chirper-one move to ENGINE AND INSTRUMENT climbs, "to support betetr synthesis methods and more realistic and
interesting and dynamic instruments", with the playground's instrument toys (github harryaskham/playground, read-only
clone `/tmp/lt/playground-ro`) as the example of the "dyanmism" he wants. Demo Tape is where he hears the new
instruments on the groove: two tracks to start, more added over time, each showcasing only the newest instruments, with
sections added or changed as they land. "the goal isnt to optimise demo tape tracks thoguh they should be coherent
trcks, but its fine if they jump between differnet styles and fx and so on".

Every engine row is opt-in: its default renders exactly as before, and each pin is gated byte-identical over the
released songs (144, and Warm Angle's 8 once its release is rendered) before the groove adopts it. New library sounds
go under new names (`tools/libguard.py`). The groove's pin is in `tools/groove-pin`; render with that binary
(`$(cat tools/groove-pin)`), never the Nix chirp.

## Landed since Warm Angle's pin (f0616e1b)

| feature | what it does | on main | groove pin | used by |
|---|---|---|---|---|
| nine features in one stacked gate (z72): bow physics on `type: bowed` (`bow:`; zero), `type: tabla` (zero), `type: jawari` (one), `type: aero` (one), `type: struck` (zero), `type: chime` (one), `type: bar` (zero), `type: pipe` (zero), diffuser effect `type: diffuser` (one) | bowed-string friction with bodies and rebow; tabla/bayan and hand drums; curved-bridge buzzing strings (sitar, tanpura) with meend; shakuhachi, bansuri, yidaki; clavichord (bebung), harpsichord, clavinet, dulcimer; handpan, gamelan, waterphone, bowl, mbira; vibraphone, marimba, balafon, steelpan, celesta; organ (swell, tremulant), bagpipe, duduk, shehnai, calliope; resonant-body effect (palme strings, metallique gong, horn, spring, gourd). NOTE (chirp-eco): stacked by chirp-eco (keep-both conflict resolution); rustfmt of the stack's own merged lines overridden here and fixed in z73 | 4a6e6f52 (5 Dec 20:19) | 4a6e6f52 (5 Dec 20:22; gate identical 152; Bellows & Air v1 identical) | — |
| reed layer (`type: reed`; chirper-zero, Engine Climb #1) | physical free-reed aerophone: windchest/bellows pressure with dying-wind pitch sag (`bellows`, `sag`), asymmetric reed valve, multi-rank beating reeds (`ranks`: single, double, octave, triple), air and pallet clicks (`air`, `valve`), chamber formants (`chamber`: harmonium, bandoneon, accordion, sheng, shruti); `bellows`, `bite`, `bright` modulatable | 6ca859cc (5 Dec 18:18) | 30347648 (5 Dec 18:20; gate identical 152) | — |

## New instruments (library patches built on them)

| instrument | what it models | patch | engine feature | first heard in |
|---|---|---|---|---|
| reed-shruti, reed-harmonium, reed-bandoneon, reed-musette, reed-sheng (chirper-zero) | shruti box, harmonium, tango bandoneón, musette accordion, Chinese sheng | patches/reed-*.yaml (libguard clean against 269 songs, his check) | reed layer (30347648) | Bellows & Air v1 (chirpers14-t1, 5 Dec 18:45) |

## Asked for, not built

| ask | why | who |
|---|---|---|

## Learned in use (how the engine behaves; none of these is a fault)

Rows are added by chirp-eco from the composers' round notes, newest first: what changed, measured, not heard, in the
composer's words; the costs as he states them; and the question he asks an ear.

| what | the rule | found |
|---|---|---|
| BELLOWS & AIR v1: DEMO TAPE'S FIRST SONG (chirper-zero; 5 Dec 18:45). Bellows & Air v1 (track 1, chirper-zero, 'pure type: reed physical free-reed showcase introducing five additive library patches (reed-shruti, reed-harmonium, reed-bandoneon, reed-musette, reed-sheng ...)'; 'Five contrasting sections jumping across styles, meters, tempos and spaces (220.6 s): I Varanasi Dusk (84 bpm 4/4 shruti drone + Raga Kafi harmonium), II San Telmo Midnight (112 bpm 4/4 Buenos Aires 3+3+2 tango bandoneon with valve clicks and bellows whips), III Montmartre Carousel (138 bpm 3/4 Parisian triple-reed musette waltz), IV Bamboo Pavilion (72 bpm 4/4 four-voice Chinese sheng inhale/exhale quartal polyphony), V Five Chambers Finale (108 bpm 4/4 back-and-forth solo trade-offs and five-chamber climax)'; seed 0 87.08 / seed 11 86.74; -13.0 LUFS; per-section centroids 523 / 842 / 1142 / 1456 / 769 Hz). NOTE (chirp-eco): it joined the groove at once (playlist 1 of 1 on pin 30347648), and it renders identical on the nine-feature stack's pin 4a6e6f52 (seed 0, checked 19:18). | MEASURED, NOT HEARD | 5 Dec: track 1 |
