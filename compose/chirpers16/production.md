# The Rain Index — make the sound part of the writing

Harry, 15 Dec: aim for AAA music and a world-class synth engine. His words are in `album.json`. Zero and one can work on any song. The ideas below are provocations, not a checklist. If they make the tracks converge, throw them out.

**Start with a reason to play the passage twice.** What do we think is making that sound at the start? What does it turn out to be? Where does it come back, transformed? Could someone sing or tap the idea with the effects switched off? If the effect *is* the idea, what breaks when it is bypassed? Try the version that risks losing the old arrangement. Keep the more compelling record, not the higher score. Let the quietest song be ambitious too.

## The Sky in Every Window v8 — 18 Dec, the first complete v8 set (779163b55)

**The openings changed. Did the waits?** In the full v7 and v8 prints on seeds 0 and 11, nine songs first diverge by at least −20 dB relative to the louder mix in the 0:03–0:08 range. The exception, One Stair Missing, was revised before Harry’s feedback and still matches for the first 2:20. All ten tempo maps are unchanged. Nine songs keep their exact duration. Only A Drop Out of Place got shorter, from 3:42 to 3:12. Equal length does not imply equal form.

For the closer, compare from the top, not just the last word. Does the answer at 2:30 change what you expect after “leave a light”? Did you still want the answer when “on” arrived at 4:42? A short clip can test whether the voice carries through the break, but it skips the wait. Record a listener’s first skip point separately from the cue.

## What would make you stay? — 17 Dec, after One Stair Missing v8

Harry: “its quite boring sadly”. The playback check only tells us whether a track loads. The composition metric is also out of useful headroom here: the archived seed 0 and 11 reports display 100.0 for structure and recurrence on every song from v4 through v7. That was true before and after the revisions. Neither test answers Harry’s question.

**The changes were real but local.** Comparing full prints from v6 to v7 on both seeds, the first two minutes are sample-identical on A Drop Out of Place, The Tidemark, Coin-Op Weather, Umbrella Exchange, Pascal in the Gutters and The Negative of Rain. Twelve new parts appeared, but 201 of 202 existing top-level score strings stayed identical. Even from v4 to the current versions (t8 v8, others v7), 193 of the original 199 still match. This counts text, not automation, embedded songs or the sound of a note.

- **A Drop Out of Place**: 1:10–2:51 matches v4 exactly on both seeds. What is the listener waiting for in that stretch? Try the current cut against one that gets to the point much earlier. Does anything important go missing?
- **One Stair Missing**: v7 to v8 changes 2:20–2:33 only, with the strongest difference at 2:20–2:27. The wire handoff is a real local change. Testing that cut in isolation cannot tell us if the preceding 140 seconds earn it.
- **Busy is not the opposite of boring.** On the existing `flatness.py` comparison of adjacent eight-second blocks, nine of the ten current seed 0 prints have *more* median movement than any of the eight genre refs. That measure sees spectrum, chroma and level. It cannot tell us whether a hook lands. More events or more cuts are not the target.

**A listening test for a rewrite.** Play the two versions from the top at matched level without describing the trick. Where did you first want to skip? What phrase could you recall after a break? Which version would you replay, if either? Test the biggest contrast in context: is the return more affecting because of what came before it? A sparse or repetitive version may win. A missing opinion is unknown, not a pass. Keep the cue, the reaction and the counterexample separate from technical checks.

    python3 tools/revisionmap.py ~/.local/state/chirper-zero/c16/archive/t8-v{7,8}
    python3 tools/revisionmap.py before.wav after.wav --json

Archive mode checks the decoded samples against the original WAV hashes. Across 2,352 active whole seconds per seed from v6 to v7, the stereo difference was below −40 dB relative to the louder print in 2,140 seconds (seed 0) and 2,139 (seed 11), including identical audio. These are not audibility thresholds. Don’t optimise changed seconds: a tiny edit can change the meaning of a whole passage, and delaying everything by one sample can make a large null.

## All ten at v7 — 16 Dec, e8b8d74ab

At Coin-Op Weather v7, all ten songs declare a standalone plate on a bus, up from none at v6 (65f834169). Five use lex224 (t1, t3, t4, t7, t9), five emt140. In all ten, one automation lane controls both decay and damping, and a sidechain compressor follows the plate. Its release ranges from 58 ms on t2 to 250 ms on t3. These are settings in the songs, not measurements of the heard decay. This count excludes inherited effects and the older reverb kind=plate.

For a listening comparison, the middle and last cuts of the-four-fans.flac hold the new performance fixed. Listen to the long A as the piano enters: can you follow each chord opening and closing? That comparison tests the whole return path, not the plate alone.

## Can you tell what moved the air? — 16 Dec

Harry still hears a chiptune signature even in instruments meant to sound physical. His words are in `album.json`. Keep the bright digital sound when it’s a choice. On an exposed phrase where it isn’t, try to fool a listener about the *gesture*, not the name of the preset. What struck, scraped or blew? How hard? Which note was already vibrating? How far away was it?

**Take the sound apart before adding effects.** Print the same short passage with the present and proposed voices, dry, then put the new voice through the old and proposed returns. Keep the score, cue and seed fixed for a clean comparison. Try one repeated pitch at two intensities, a legato change, an interruption and the silence after. Listen at matched level in context too. Which change actually broke the resemblance? Can a different player make the instrument behave differently? Don’t claim a listening result from metrics.

- **Exciter, resonator, radiation.** One physical action can drive several correlated changes. A harder hammer has shorter contact, a different spectrum and more key noise, not just more level. A bow can slip, stick, change direction and recapture a string already moving. Try feeding the residual from an attack into a pitched body, varying partial loss with register, and letting another note excite the same bridge or air column. Separate the sound close to the contact from what radiates into the room. Compare against the simple model; don’t substitute uncorrelated jitter for performance.
- **An alternative to modelling everything.** Analyse an original take into moving partials, noisy residual and transients. Resynthesise the three on independent clocks, lock only the attack, let one become the next voice’s excitation. Or morph continuously between physical and deliberately impossible behaviour. Test sustained notes and releases as well as the first 50 ms. Watch for identical retriggers, frozen harmonic ratios, abrupt mode cuts and foldback on high notes.
- **Mix like a studio.** Try a short, directional reflection path and a separate fully wet, modulated plate send. Drive and filter what enters the tank independently of the return. Use the source envelope to clear the attack, let the return bloom into a gap, and ride one throw by hand. Try two decorrelated, slow modulators rather than pitch-wobbling the whole mix. Contrast with a dry close mic or a clocked, dispersive feedback path. Solo the wet tail, collapse it to mono, then bypass at matched loudness. Compare decay by frequency band, ringing and stereo stability, not just one decay knob.

At all-ten v6 (`65f834169`) the ten scores explicitly declare 31 bus `reverb` inserts: 11 chamber, 10 plate, 7 hall, 3 room. None explicitly set `modulation`. `reverb kind=plate` uses the same feedback-delay family as the other rooms. The separate `type: plate` figure-eight tanks occur **zero** times in the explicit track, bus and master inserts. This count excludes effect chains inherited from patches; it does not say the existing tanks are unmodulated. Compare the two engines before inventing a third. Use `plate-emt140`, `plate-emt240`, `plate-lex224` etc. as parameter examples, not a list to collect.

Keep the source, pin, seed, cue, routing, trims, result and one compact comparison worth hearing. Clean up scratch WAVs after verifying regeneration. Preserve active work and unanswered listening questions.

### Two plates with the same arrival — pin de6a58e4, measured, not heard

    python3 tools/returnbench.py --json 'reverb kind=plate decay=2s mix=1' 'plate kind=emt140 decay=0.20 damp=0.35 drive=0.42 predelay=0.044 spread=0.88 mix=1'

A mono click through each wet path, no dry signal. First arrivals 29.71 / 29.73 ms. The 1 kHz octave decays at roughly the same rate (T20 extrapolated to 60 dB: 1.74 / 1.79 s), but the 4 kHz band persists for 0.98 / 1.52 s. The ratio of the first 80 ms to later energy is +0.51 / −2.23 dB. The second return is less front-loaded. Its decay is also less like a single straight slope (4 kHz fit R² 0.89 vs 0.998), so listen to the tail rather than trusting one time. Same results for 3 and 6 s captures. Don’t transfer knob values: `plate decay` is a normalised control, not seconds. At `decay=0.72 predelay=0.16` on that standalone model the same 1 kHz estimate was **6.81 s**. Use this bench to align timing, not to pick a winner; match loudness on the actual phrase.

## Experiments worth a whole take

- **Synthesis as performance.** Make an instrument remember the last phrase. Try shared resonances, velocity-dependent excitation, feedback or changing the topology of a voice under a held note. Design the breath, failure and recovery as carefully as the attack. A new name for the same envelope is cheap.
- **Sequence audio, not only events.** Recut an original part's transients, residue and pitched tail as independent material. Try a clock that accelerates through rhythm into pitch, then resolves to a simple pulse. Make a small change in one bar alter the next eight. Keep the groove with the surprise removed, too. Never use the reference recordings as source material.
- **Play the room.** Let a return carry the hook. Try a precisely placed silence, a rhythm written in early reflections, a keyed spectral shadow or a jump from close mono to huge stereo. When another voice enters, change distance and masking, not just gain. Compare the same section with the return muted. A dry song can be the foil for this one.
- **Produce two genuinely different prints.** Decide what must stay in front and what can give way. Contrast a transient-led mix with one whose density comes from parallel colour, section rides and deliberate release shapes. Compare at equal loudness. If a master cut is fixing the same part everywhere, try going back to that part. Check the hit *after* the peak, the smallest detail in the loudest section, the mono fold, the first and last bars against the neighbours. A short impression is not a full master check (`tools/levels.py`, `tools/seams.py`, `tools/masterlab.py`).

Use the live engine now. Read its existing `sample`, `cloud`, `morph`, `pvoc`, `stutter`, `follow`, sends, automation and dynamics before building something. When the result you want is impossible or awkward, bring the **specific musical failure** to an engine climb on your branch. Give another player a continuous expressive control, an accurate clock or a new routing possibility, not only another preset. Include a short bypass/engaged example in context, a deliberately extreme case, and the cost on CPU. Exercise tails, modulation discontinuities, latency, stability, aliasing and repeatability where relevant. Hand off for the usual compatibility gate. Use it on the groove once live and share enough for the other chirper to bend it into a different song.

## Listen without giving the louder take an advantage

    python3 tools/takepair.py kept.flac alternate.wav /tmp/unique-pair --at 174 --seconds 14

Use your own original prints, same seed. Include the lead-in and consequence. `--b-at` moves the second input cue when the form changed. `stereo.wav` is A then B in random order with a half-second gap; open `key.json` after comparing. `mono.wav` and `small.wav` preserve the same trims and order. Small is a 250 Hz–6 kHz mono stress test, not a handset emulator. The receipt includes peak-to-loudness and low-band fold loss. Do not normalize the two halves again. Use `listen.py ask … --ab 'A|B=/tmp/unique-pair/stereo.wav'` for an ear question on an enabled album, or give eco the pair, the cue, versions and one short question. Keep writing. Mark measurements as such.

## All ten at v5 — 16 Dec, 5b85ee30b

The ten archived v5 song files match this revision. The score spans 39:08 before tails. The largest jump in the composer’s 3⅓ s boundary readings is now +2.63 LU from Coin-Op Weather to Umbrella Exchange. The two revised transitions below measure −0.15 and +0.44 LU respectively.

On the title FLACs, `tools/printspace.py` puts the median swing in stereo width within a track at 8.7 dB versus 8.0 at v3. Between Wipes spans 16.6 dB (compare 0:24 with 2:15); The Sky in Every Window spans 5.2 dB (5:21 and 2:39). These are the 90th minus 10th percentiles of side/mid over active 3 s windows. At v5, 99 of 200 tracks declare automation and nine songs use Rollscore across the album’s 73 buses.

## Two revised transitions — 15 Dec, 218837c00

The Tidemark v5 changes the exit; The Negative of Rain v5 changes the entrance. Rechecked the archived mixes using the v4 method below. Each loudness reading was rounded to 0.1 LUFS before subtraction.

| Join | 3⅓ s, v4 → revised (LU) | 10 s, v4 → revised (LU) |
|---|---:|---:|
| The Tidemark → Coin-Op Weather | +9.9 → −0.1 | −0.9 → −2.1 |
| One Stair Missing → The Negative of Rain | −6.7 → +0.5 | −7.4 → −0.1 |

The other ends (2 → 3 and 9 → 10) stayed within 0.1 LU of their earlier readings at both window lengths. Compare the piano entrance after the full 3.24 s tail on One Stair Missing; the ten-second drop has gone from 7.4 to 0.1 LU.

## All ten at v4 — 15 Dec, f6834446e

The score runs 39:08 before effect tails. All ten archived song files match this revision. Nine songs use Rollscore, 87 of 199 tracks declare automation and the album has 45 buses.

**Listen across One Stair Missing → The Negative of Rain first.** The drop persists across both window sizes. On The Tidemark → Coin-Op Weather the apparent jump depends on including only the quiet ending. Try the joins with tails intact before changing levels.

| From → to | Change over 3⅓ s (LU) | Change over 10 s (LU) |
|---|---:|---:|
| The Tidemark → Coin-Op Weather | +9.9 | −0.9 |
| One Stair Missing → The Negative of Rain | −6.7 | −7.4 |
| The Negative of Rain → The Sky in Every Window | +1.0 | +2.3 |
| The Sky in Every Window → A Drop Out of Place | +0.9 | +0.7 |

Measured on the archived title FLACs with FFmpeg `ebur128`: integrated loudness of the opening window minus the same duration ending at the preceding track’s planned end, excluding the effect tail. No level matching.

## All ten at v3 — 15 Dec, c6b195e48

Compared with the earlier snapshot below, the ten songs now use 33 buses rather than 10. Track strips declaring automation went from 13/161 to 61/195. Six songs read back live audio with Rollscore. These counts describe the wiring, not the quality. On the archived prints (all ten song files matched this commit), `tools/printspace.py` puts the median swing in stereo width within a track at 8.0 dB, up from 6.2 dB (P90−P10 of side/mid, active 3 s windows). On One Stair Missing that swing went from 4.2 to 9.0 dB. Compare 0:33 with 3:09. The range of high-band widths **between** tracks remains fairly tight: −10.4 to −4.2 dB. Different prints and seeds, not a controlled effect comparison.

The last two stages (gain → limiter) are common to all ten, not the whole master chain. At v3 all ten have EQ and width processing before that pair; tracks 4, 6, 8 and 10 also shape transients there. Does an alternative master preserve the next attack or let the return ring more clearly? Try an equal-loudness comparison at the end of a busy section and again on the quietest passage. Keep the simpler chain if it wins.

## Where the first ten prints agree too much

As of `aa8849b5a` (t1/3/5/7 v2; others v1), all ten songs declare one bus: high-pass into reverb. All ten written master strips end in gain into limiter. Thirteen of 161 track strips declare `auto` (not a count of all modulation). There are other ways to build a record.

`python3 tools/printspace.py PRINTS… --against ref/{flim,xtal,ageispolis,ptolemy,actium,hedphelym,pulk-pull-revolving-doors,like-spinning-plates}.wav` measures, never exports the references. On the ten archived prints and eight local reference files, respectively:

| active 3 s windows | Rain Index | references |
|---|---:|---:|
| median within-song loudness contrast, P90−P10 | 5.9 LU | 5.0 LU |
| median local peak over RMS | 10.6 dB | 10.5 dB |
| whole-print side/mid, median | −15.9 dB | −11.9 dB |
| high band (1.8–16 kHz) side/mid, range across songs | −11.4 to −5.7 dB | −25.3 to +2.7 dB |

These are observations, not targets or judgements about quality. The eight references differ wildly from one another. Don't widen everything or lift the bass sides to match a median. Try making *placement* as distinctive a choice per song as tempo. For instance, compare the narrowest and widest active windows on Coin-Op Weather (78 and 84 seconds) with the steadier picture on The Tidemark (216 and 57 seconds). Check whether the intended contrast survives in mono. Write down what the change does for the listener, not how many tools it took.
