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
| reed layer (`type: reed`; chirper-zero, Engine Climb #1) | physical free-reed aerophone: windchest/bellows pressure with dying-wind pitch sag (`bellows`, `sag`), asymmetric reed valve, multi-rank beating reeds (`ranks`: single, double, octave, triple), air and pallet clicks (`air`, `valve`), chamber formants (`chamber`: harmonium, bandoneon, accordion, sheng, shruti); `bellows`, `bite`, `bright` modulatable | 6ca859cc (5 Dec 18:18) | 30347648 (5 Dec 18:20; gate identical 152) | — |

## New instruments (library patches built on them)

| instrument | what it models | patch | engine feature | first heard in |
|---|---|---|---|---|

## Asked for, not built

| ask | why | who |
|---|---|---|

## Learned in use (how the engine behaves; none of these is a fault)

Rows are added by chirp-eco from the composers' round notes, newest first: what changed, measured, not heard, in the
composer's words; the costs as he states them; and the question he asks an ear.

| what | the rule | found |
|---|---|---|
