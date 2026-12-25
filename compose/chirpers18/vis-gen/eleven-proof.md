# Swifts at the Lights · first continuous proof

Private Studio 42, 2026-12-24. This is an evidence record, not a release
lock or a request to run a sync. The ten eleventh-consensus songs are fixed
to cd13166dd9af1e7040ffc4982f8449a4528c556f, seed 0. Do not substitute
later scores or masters. The later Crossing Keeper rig in passenger.md
is not in this cut.

| Song | Version | Score | Picture start | fps | Stereo frame start |
| --- | --- | --- | ---: | ---: | ---: |
| Inside Lane | 12d2 | 05849c683 | 0 | 24 | 0 |
| One Stop Short | 12d2 | 4c6d99b76 | 4500 | 28 | 9000000 |
| Night Bus Window | 11d1 | 9ed191ebd | 10020 | 25 | 18462857 |
| The Long Way Round | 11d2 | e01136a66 | 15120 | 28 | 28254857 |
| Towpath | 11d1 | 183df8e6c | 20880 | 33 | 38129143 |
| Double Yellow | 11d2 | 7c96b8d8a | 27360 | 31 | 47554598 |
| Under the Flyover | 11d1 | ed5806896 | 33600 | 34 | 57216533 |
| Loose Change | 11d2 | 5415664b3 | 40560 | 32 | 67042415 |
| Last Light on the Estate | 11d1 | c4e884315 | 46960 | 59/2 | 76642415 |
| Green Again | 11d2 | 5512e05f3 | 52720 | 27 | 86014618 |
| End, exclusive | | | 58480 | | 96254618 |

Picture PTS in 48 kHz ticks: song start plus rounded 48000*i/fps for
zero-based local exposure i. Last interval 96252840 + 1778. VFR, 1280×720.
One AVC configuration (level 3.2); no motion interpolation. All 58480
decoded YUV420 checksums and times matched their rolls. The final raw
image uses the opening frame; compression gives different decoded pixels.

- Silent parade-eleven.mp4, 2673165575 bytes, SHA-256
  6d6fbcc23e29204f2262ceec416436566686bb7375f808115c58c1d67f1e76d1.
- Signed little-endian 16-bit stereo, 48000 Hz. Only verified silent file
  padding removed: 02 3539, 06 1815, 10 26178 stereo frames. No fades,
  gain, extra silence or rate changes. 385018472 bytes SHA-256
  2be57134bec2ef91caae918482ee30213b6d81a43ef262ec4d72333543b73478.
- swifts-eleven.mp4 (Studio c18-swifts-eleven.mp4), 2750101944 bytes,
  SHA-256 b5da4775740187ed67c748844c424405c8bbf10c8509deb5082ab129206d3f77.
  One uninterrupted AAC encode. 94000 packets, skip 1024, final 666 of
  1024 samples, 358 discarded. First PTS 0 after edit; no extra decoded
  samples. Both streams end at 96254618. AVC packet order, PTS, DTS and
  durations preserved. Access checked including ranges above 2 GiB and EOF.

## Preserve the exceptions

- Towpath f1 luma was closer to f0 than itself (1.3572/1.3816/2.2517).
  834/835 individual probes picked zero. Joint f1–5 picked zero
  (2.8554/1.3342/3.6976). An independent replay reproduced every one of
  the first 240 compressed packet hashes. This is not 835/835.
- Three silent disk trials stopped (two pressure stops, one slow paced
  trial). The single real encode completed, then a memory-pressure stop
  interrupted subsequent QA. No original JSON report. Separate read-only
  packet and local decode checks were made on that same file, not a retry.
- Staged AAC vs original PCM: 8333/8354 defined ±2048 offset tests at zero,
  minimum .99578481. Fixed ±1 tests: 292/300 defined, all at zero.
  21 and 8 zero-energy reference tests respectively are undefined. All ten
  songs, nine 24000-frame join windows and whole album peak at zero in
  L/R/joint; minimum join .99982531, aggregate joint .99999153.
- Strict .95 assertion **failed** on two of those fixed results. Track 09
  local [9360203,9372202): L .486911 and joint .438854, both still above
  runners .439652/.395803. Reference integer squared energies [78,0],
  decoded [329,76]. Right undefined. Independent check: peak error two
  counts, RMS error −108.97 dBFS. Accepted near-silence exception for
  private review only. Do not mask this by changing the source or cut.
