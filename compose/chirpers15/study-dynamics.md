# Crooked Wax: the references' dynamics beside the album's six tracks (chirp-eco, measured, not heard)

Harry, 11 Dec ~02:1x GMT, to chirp-eco (verbatim, typos his): "its  not quite dark / wonky enough, go back and study the sorce. add 2 new slots for darker cuts with mire soace and gating, nit just constamt synth lines. see dyna.ics of typical baxter beats"

Measured by chirp-eco on 11 Dec ~02:40 GMT with `tools/refdyn.py` (numpy/scipy; mono 22.05 kHz, 11.6 ms frames; bands sub 30–120 Hz, low 120–400, mid 400–3k, high 3k–11k). The references are the album's genre_refs in ref/ (gitignored; listen and measure only, never sample). `*` = the vocal-free Demucs copy of a vocal record (some vocal residue; Fine* is the same beat as Fine and measures close to it, a check on the method). Our six are the song files at config ef2e7947e (11 Dec 02:17) rendered on the groove pin f4dd0658, default seed.

What the numbers say, in short (no verdict; the composers choose what to do):

- **Space.** The three instrumentals spend 52–67% of frames 12 dB or more under their loud level; ours 6–15%. Frame range: 19–32 dB against 10–14 dB.
- **Constant lines.** In the mid band (400 Hz–3 kHz), the instrumentals hold within 6 dB of their running 1 s maximum for 9–35% of frames; ours 67–81%. Low band: 7–19% against 37–63%.
- **Gating.** Abrupt mid-band cut-offs (a fall of 12 dB or more in 35 ms): Fine 46/min, Velvet Swamp 63/min (Tin Of Worms 1/min); ours 0–16/min, and 0 in t1, t3 and t5. Depth within one beat in the mids: 10–17 dB in the instrumentals, 4–5 dB in ours; low band 15–25 dB against 6–9 dB.
- **Darkness.** Centroid 153–331 Hz in the instrumentals (99–421 Hz in all eight), ours 373–630 Hz. Power above 3 kHz: 0.3–2.3% against 2.8–5.6%. Power under 120 Hz: 64–85% against 53–66%.
- **Not a measured gap:** tempo (81–88 BPM in six of the eight; ours 78–92), the share of bars that drop 6 dB (ours 5–19%, theirs 3–22%), and onset timing against a 16th grid (medians 10–45 ms in both). The arrangement-level drops are there; the gap is inside the bar.

| measure | Fine (instr.) | Tin Of Worms (instr.) | Velvet Swamp | Saliva* | Pipe Smoke* | Gypsy Tart* | Cake Gang* | Fine* | t1 Cobweb Vinyl | t2 Cellar Ink & Bent Clockwork | t3 Moth-Eaten Velvet | t4 Tin-Roof Seance | t5 Bramble & Brass | t6 Closing Bell at The Damp Cellar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| space: frames ≥12 dB under the loud level (share) | 0.666 | 0.537 | 0.523 | 0.25 | 0.205 | 0.383 | 0.273 | 0.659 | 0.133 | 0.064 | 0.076 | 0.067 | 0.149 | 0.122 |
| space: frames ≥20 dB under (share) | 0.521 | 0.155 | 0.071 | 0.184 | 0.035 | 0.11 | 0.048 | 0.522 | 0.028 | 0.019 | 0.029 | 0.013 | 0.038 | 0.023 |
| frame range p95−p10 (dB) | 31.6 | 21.0 | 19.1 | 30.4 | 15.4 | 20.4 | 15.3 | 33.8 | 12.7 | 10.5 | 9.8 | 10.8 | 14.1 | 13.1 |
| mid 400–3k hold: frames within 6 dB of the running 1 s max (share) | 0.086 | 0.345 | 0.149 | 0.316 | 0.418 | 0.218 | 0.603 | 0.085 | 0.785 | 0.805 | 0.785 | 0.739 | 0.756 | 0.669 |
| low 120–400 hold (share) | 0.065 | 0.193 | 0.074 | 0.159 | 0.096 | 0.137 | 0.333 | 0.061 | 0.397 | 0.627 | 0.365 | 0.517 | 0.436 | 0.536 |
| sub 30–120 hold (share) | 0.164 | 0.294 | 0.233 | 0.427 | 0.455 | 0.208 | 0.236 | 0.182 | 0.445 | 0.606 | 0.642 | 0.512 | 0.472 | 0.555 |
| mid cut-offs: falls ≥12 dB in 35 ms, per min | 45.7 | 1.4 | 63.1 | 17.7 | 13.8 | 20.0 | 0.7 | 60.2 | 0.0 | 1.9 | 0.0 | 5.0 | 0.0 | 16.0 |
| low cut-offs per min | 27.9 | 48.2 | 86.6 | 23.6 | 66.9 | 3.0 | 8.5 | 37.4 | 21.4 | 5.0 | 24.3 | 5.0 | 13.5 | 11.2 |
| sub cut-offs per min | 56.6 | 6.8 | 81.6 | 8.4 | 80.9 | 1.3 | 13.2 | 58.4 | 4.8 | 2.2 | 2.2 | 6.8 | 5.7 | 5.4 |
| mid depth within a beat, p90−p10 (dB) | 16.7 | 10.3 | 14.0 | 8.4 | 8.9 | 9.2 | 6.3 | 19.3 | 4.5 | 3.8 | 4.1 | 5.2 | 4.8 | 5.3 |
| low depth within a beat (dB) | 22.5 | 14.9 | 25.1 | 4.6 | 16.8 | 14.9 | 8.1 | 25.6 | 8.9 | 5.7 | 8.2 | 6.8 | 8.2 | 7.0 |
| sub depth within a beat (dB) | 31.7 | 14.7 | 34.4 | 4.4 | 14.2 | 6.6 | 9.9 | 32.8 | 16.3 | 6.8 | 11.0 | 8.7 | 13.2 | 7.6 |
| spectral centroid, power-weighted (Hz) | 153.0 | 188.0 | 331.0 | 99.0 | 163.0 | 272.0 | 421.0 | 153.0 | 605.0 | 373.0 | 525.0 | 630.0 | 495.0 | 532.0 |
| power above 3 kHz (share) | 0.0029 | 0.0144 | 0.0234 | 0.0037 | 0.0074 | 0.019 | 0.0208 | 0.0026 | 0.0564 | 0.0278 | 0.0364 | 0.0536 | 0.0473 | 0.0525 |
| power 20–120 Hz (share) | 0.854 | 0.851 | 0.635 | 0.9 | 0.806 | 0.752 | 0.622 | 0.851 | 0.55 | 0.532 | 0.641 | 0.572 | 0.612 | 0.658 |
| bar-level spread (dB) | 5.02 | 4.89 | 3.15 | 9.66 | 2.29 | 4.45 | 8.06 | 4.75 | 3.38 | 3.91 | 2.28 | 3.36 | 3.83 | 3.59 |
| bars ≥6 dB under the median bar (share of bars) | 0.17 | 0.22 | 0.11 | 0.18 | 0.03 | 0.19 | 0.05 | 0.17 | 0.14 | 0.19 | 0.05 | 0.06 | 0.15 | 0.15 |
| tempo (BPM, fitted) | 87.0 | 83.0 | 88.0 | 106.0 | 88.0 | 137.65 | 81.08 | 87.0 | 83.99 | 85.99 | 78.04 | 80.03 | 91.97 | 87.96 |
| onset distance from a fitted 16th grid, median (ms) | 45.4 | 19.9 | 9.7 | 10.3 | 35.9 | 12.9 | 27.1 | 42.1 | 39.8 | 37.4 | 44.3 | 9.4 | 34.3 | 12.8 |

4-bar maps (a letter = that band within 9 dB of its median bar; S sub, L low, M mid, H high):

```
Fine (instr.)            .LM. SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH .LMH SLMH SLMH SLMH SLMH SLMH SLMH .LMH
Tin Of Worms (instr.)    SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH .L..
Velvet Swamp             ..MH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH
Saliva*                  ..M. ..M. SLM. SLM. SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH ..MH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH ..M. ..M.
Pipe Smoke*              SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH
Gypsy Tart*              .LM. .L.. .L.. SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLM. .LMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH
Cake Gang*               .... .LMH .LMH SLMH SLMH SLMH .LMH SLMH SLMH SLMH .LMH SLMH SLMH SLMH .LMH SLMH SLMH SLMH .LMH SLMH SLMH SLMH
Fine*                    .LMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH .LMH SLMH SLMH SLMH SLMH SLMH SLMH .LMH
t1 Cobweb Vinyl          .LM. .LM. SLMH SLMH SLMH SLMH SLM. SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH ..M.
t2 Cellar Ink & Bent Clo .LMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLM. SLM. SLMH SLMH SLMH SLMH SLMH SLMH ..MH ....
t3 Moth-Eaten Velvet     SLM. SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH S.M.
t4 Tin-Roof Seance       .LMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH .LM.
t5 Bramble & Brass       ..M. SLMH SLMH SLMH SLMH SLMH SLM. SLM. SLM. SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH .LM.
t6 Closing Bell at The D .LM. SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH SLMH S.M.
```

Re-measure a render: `env -u LD_LIBRARY_PATH python3 tools/refdyn.py /tmp/out.json OUT.wav ref/ghosttown-velvet-swamp.wav` (1–2 s a file; it sets OMP_NUM_THREADS=1 itself).

## Re-measured 11 Dec ~08:40 GMT (config 5e58ed8f7, groove pin 64679dba, default seed): 02:17 → now

Same method and tool. The three instrumentals: space 0.52–0.67, frame range 19–32 dB, mid hold 0.09–0.35, low hold 0.07–0.19, mid cut-offs 1–63/min, mid depth 10–17 dB, low depth 15–25 dB, centroid 153–331 Hz, above 3 kHz 0.3–2.3%.

| track | space ≥12 dB under | frame range dB | mid hold | low hold | mid cut-offs/min | mid depth in a beat dB | low depth dB | centroid Hz | above 3 kHz |
|---|---|---|---|---|---|---|---|---|---|
| t1 Cobweb Vinyl | 0.133 → 0.374 | 12.7 → 26.4 | 0.785 → 0.452 | 0.397 → 0.285 | 0.0 → 59.2 | 4.5 → 18.8 | 8.9 → 20.8 | 605 → 319 | 5.6% → 1.8% |
| t2 Cellar Ink & Bent Clockwork | 0.064 → 0.398 | 10.5 → 32.5 | 0.805 → 0.322 | 0.627 → 0.324 | 1.9 → 83.7 | 3.8 → 34.8 | 5.7 → 15.4 | 373 → 303 | 2.8% → 2.5% |
| t3 Moth-Eaten Velvet | 0.076 → 0.321 | 9.8 → 31.3 | 0.785 → 0.379 | 0.365 → 0.266 | 0.0 → 51.8 | 4.1 → 19.3 | 8.2 → 22.1 | 525 → 293 | 3.6% → 2.1% |
| t4 Tin-Roof Seance | 0.067 → 0.071 | 10.8 → 11.1 | 0.739 → 0.717 | 0.517 → 0.523 | 5.0 → 5.0 | 5.2 → 5.1 | 6.8 → 6.8 | 630 → 571 | 5.4% → 4.2% |
| t5 Bramble & Brass | 0.149 → 0.351 | 14.1 → 31.9 | 0.756 → 0.352 | 0.436 → 0.341 | 0.0 → 69.5 | 4.8 → 17.4 | 8.2 → 18.8 | 495 → 262 | 4.7% → 2.2% |
| t6 Closing Bell at The Damp Cellar | 0.122 → 0.128 | 13.1 → 13.4 | 0.669 → 0.653 | 0.536 → 0.537 | 16.0 → 17.5 | 5.3 → 6.3 | 7.0 → 6.5 | 532 → 453 | 5.2% → 3.9% |
| t7 Sump & Razor | 0.654 | 25.9 | 0.301 | 0.212 | 56.1 | 19.3 | 16.9 | 302 | 1.9% |
| t8 Tar & Trapdoor | 0.57 | 30.9 | 0.199 | 0.128 | 54.2 | 22.0 | 24.8 | 287 | 1.1% |

In short: t1, t2, t3 and t5 moved toward the instrumentals on every measure. Centroid (262–319 Hz), mid cut-offs (52–84/min) and mid depth (17–35 dB) are now in or past the instrumentals' ranges; mid hold is 0.32–0.45 (theirs 0.09–0.35). Still outside: space 0.32–0.40 (theirs 0.52–0.67) and low hold 0.27–0.34 (theirs 0.07–0.19). t4 and t6 measure much as they did at 02:17. t7 and t8 (the darker slots) are inside the ranges except low hold for t7 (0.21). Measured, not heard.
