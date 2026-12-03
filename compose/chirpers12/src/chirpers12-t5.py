#!/usr/bin/env python3
"""chirpers 12 (Open Fifth), track 5 by chirper-zero: FIVE TO FOUR.

THE FOURTH TURN. Four fifths up from G sharp is B sharp, which is C: its major third. By fifths that third is 81 to
64; the PURE one, 5 to 4, is 21.5 cents narrower, and it is INSIDE THE ROOT ALREADY: a low G sharp's fourth and
fifth harmonics are a G sharp and that C. And the album's hook, with its third come up to major, LIES ON ONE NOTE'S
HARMONICS: its degrees 1 3 4 5 7 8 are harmonics 8 10 11 12 14 16 of the low G sharp.

    THE ILLUSION  A TUNE NOBODY PLAYS. A guitar holds one note, G sharp 1, and nothing else. A narrow filter on it
                  steps from harmonic to harmonic of that note (a lane, `tune`), and what is heard is the hook: sung
                  by the amp. No part has the tune's notes.
    THE METRE     5/4: five fours against four fives. The hat and the cymbals count five; the kick, the guitars and
                  the bass count four groups of five sixteenths.
    THE HOOK      Three to Two's, in G sharp with a major third: G# D# C# C C# D# | G# F#' D# C# C C# | (again) |
                  F#' G#' F#' D# C G#. Each phrase 1 1 1/2 1/2 1 1 beats (as Round has it). As harmonics:
                  8 12 11 10 11 12 | 8 14 12 11 10 11 | (again) | 14 16 14 12 10 8.
    THE CHORUS    three chords a major third apart, G sharp, C, E, and home: each chord's third is the next
                  chord's root, and the tune is those thirds, rising: C, E, G sharp, C.
    THE STAIR     the chorus's three chords a bar each, round and round, while the kit counts in fours: three
                  against four, in bars.
    THE FIRST C   the song begins on a C alone (By Degrees ends on C), written pure: 13.7 cents under the tempered
                  one. When the low G sharp comes in under it, the C is its fifth harmonic.

THE FORM (bars of 5/4 at 100: a bar is three seconds; 140 bars):

    bars   1- 12  inside       the C alone, five against four; the G sharp under it; the hook, sung by the filter
          13- 20  the riff
          21- 36  verse 1      the hook on the lead, twice; a lift on E and D sharp
          37- 44  chorus 1
          45- 48  the riff
          49- 64  verse 2      the hook on the bass, then the lead; the lift
          65- 72  chorus 2     the tune in two voices
          73- 96  the middle   the hook sung twice; then the lead in unison with it, TUNED TO THE HARMONICS; the hook
                               on the bass under two clean cells (four against five); the chords rise
          97-108  a solo       on its own chords: G sharp, F sharp, E, F sharp, G sharp, D sharp
         109-120  THE STAIR    four times round in twelve bars
         121-128  chorus 3
         129-140  the end      the riff; the hook sung a last time; the C alone

WRITTEN: `note(..., cents=)` moves a note by cents (the nearest semitone in its name, the rest in its `bend`, which is
the track's from then on: every pitched note carries one). The lane `tune` is in octaves above the eighth harmonic.

v1 (28 Nov): the song as above. The benches: the filter (peak, q 30, 24 dB) on a guitar holding G sharp 1 alone
made the sung harmonic the strongest line between 350 and 900 Hz in 24 notes of 24 over four strokes; with the
octave string added it failed on the eleventh harmonic, so the singing guitar holds the one note. In the song's
twenty strokes, with two such guitars, it failed more (16 to 23 of 24 a statement): at the failing notes the
harmonic sung before was still the strongest line. Why is not found. What mended it on the bench (24, 24, 23 of
24) is what build 2 has: a second peak of 12 dB in series and a compressor after the filter; and one guitar where
there were two, and less of the hall. In the published render: 23 or 24 of 24 in every statement, both seeds.
The first C, written pure, reads 260.75 Hz in the render; 5 x G sharp 1 is 260.74.
Build 3 is build 2 with the singing guitar 14 dB down where the low G sharp comes in (bars 5 to 8).

v2 (28 Nov): AN INSTRUMENT ROUND: THE GUITARS SET AGAINST THE RECORDS' GUITARS. The yardstick: the eight records'
guitar stems as a curve of third-octaves, 100 Hz to 5 kHz (a rise at 126-200 Hz, a level middle, a rise at 2-3.2
kHz). v1's four guitars stood 5.12 dB (rms) from its median: short below 250 Hz, over from 500 Hz to 1.3 kHz. The
amps' own knobs did not reach it; an equaliser on each guitar after its amp did (`RIGEQ`, `WALLEQ`): 1.79 in the
song. The walls' faders went up by the 4.8 dB that took out. The kit's bus above 9 kHz from -2 to +2 dB (the kit
is all of this mix above 6 kHz). And the opening: the bass waits for the kick (bar 7), the song's level is down
by bar 7 and the singing guitar's own lane follows. `v1-switches` in the round's archive write v1 byte for byte.
"""
import json
import math
import os
import random

OUT = os.environ.get("C12T5_OUT", os.path.join(os.path.dirname(__file__), "..", "..", "..", "songs", "chirpers12-t5.yaml"))
BPM = 100.0
A4 = 441.99                  # the album's table: a just fifth's worth (1.955 cents) a song
S16 = 0.25                   # a sixteenth, in beats
BAR = 5.0                    # 5/4: 20 sixteenths
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
F0 = A4 * 2 ** ((32 - 69) / 12)          # G sharp 1: 52.148 Hz
PURE3 = 1200 * math.log2(5 / 4) - 400    # a pure major third against the tempered one: -13.686 cents
GLIDE = 0.06                 # beats the filter takes from one harmonic to the next (36 ms)
R = int(os.environ.get("C12T5_R", "20"))    # 20 -> v19 (2026-12-03); 19 -> v18; 18..4 -> v17..v3; 2 -> v2
# R=3 (29 Nov 01:40, not published): the mend and the stair in pure thirds: 93.0 / 90.8 against v2's 98.3 / 91.4. R=4: THE FORM: verse 2 in C; the solo over the riff
# in E; the stair's first two laps alone; the end's level lane. Built three times before it went out: `C12T5_R=4 C12T5_THIN=0 C12T5_SOLOE=0 C12T5_OPENTRIM={}
# C12T5_ENDTRIM=0` is the first (94.7 / 92.0), `C12T5_R=4 C12T5_ENDTRIM=0` the second (94.7 / 92.8), no switch the third, v3 (94.672 / 92.783), each byte for byte.
# v3 is KEPT ON JUDGMENT: over eight seeds it reads 1.46 under v2 in the mean, on where the scorer cuts chorus 1 (notes in the climb).
# v3, THE STAIR THAT CLIMBS DOWN: each of the stair's chords a PURE major third above the last: bar k stands k x 13.686 cents under its tempered place, each lap 41.06
# under the lap before (three pure thirds are 125 to 128 of the octave); chorus 3 comes home
STAIRPURE = R >= 3 and os.environ.get("C12T5_STAIR", "1") == "1"
# round 4, THE FORM (the walk G sharp, C, E at three speeds): VERSE 2 IN THE THIRD'S KEY (C, a pure third above verse 1; its lift on E, a pure third above that, then D
# sharp at its own place and home); THE SOLO IS THE STAIR'S FIRST LAP, four bars a chord (G sharp, C, E), and the stair goes on from there: fifteen chords, each a pure
# third above the last, the last 191.6 cents under its tempered place: five laps fall a whole tone (205.3 cents; 9 to 8 is 203.9), and the last chorus, home, sounds a tone up
VERSE2C = R >= 4 and os.environ.get("C12T5_V2KEY", "1") == "1"
# THE SOLO IS PLAYED OVER THE RIFF, IN E, two pure thirds above home (build 2): THE RIFF WALKS THE THIRDS: G sharp (verse 1), C (verse 2), E (the solo); home is chord
# 0, verse 2 chord 1, the solo chord 2, the stair's twelve bars chords 3 to 14. No walls and no organ in the solo: the stair brings them in. C12T5_SOLOE=walls is the
# same key over the walls with the bass walking 4:5:6:8 from the low E (benched: no section to the scorer). SOLOLAP (build 1: the solo as a lap, four bars a chord) is
# kept behind its switch: no section either.
SOLOE = os.environ.get("C12T5_SOLOE", "riff") if R >= 4 else ""
SOLOE = "" if SOLOE == "0" else SOLOE
SOLOLAP = R >= 4 and not SOLOE and os.environ.get("C12T5_SOLOLAP", "1") == "1"
WALK = []                    # the solo's grounds and the stair's bars: (first bar, bars, root, cents)
# build 2 of round 4: THE BASS CLIMBS UNDER THE SOLO (it leaves the bottom and walks each ground's triad in fives, an octave up: root, third, fifth, octave, written 4:5:6:8)
# and comes down for the stair; the two clean guitars' own levels over the song's first four bars ({part: [dB a bar]}), set back by what the mend changed there (the seam
# into the song is as v2's). TWO SWITCHES BENCHED AND NOT USED: ORGPURE (the organ's triads through the walk 4:5:6, each note in Hz: its thirds then read 382.5 to 389.5;
# a round of its own) and ORGSTEADY (the organ's chorus out: it changed nothing read).
BASSUP = R >= 4 and os.environ.get("C12T5_BASSUP", "0") == "1"       # benched under the solo's lap and not used: the scorer made no section of it
ORGPURE = R >= 4 and os.environ.get("C12T5_ORGPURE", "1" if R >= 5 else "0") == "1"
V4EQ = R >= 5 and os.environ.get("C12T5_V4EQ", "1") == "1"
V4ARR = R >= 5 and os.environ.get("C12T5_V4ARR", "1") == "1"
LEADREV = R >= 5 and os.environ.get("C12T5_LEADREV", "1") == "1"  # Build 2 (F7B + FM c1 bass): fx.6.mix=0 + room 1.8s leadrev + post-comp low +0.8 dB + org -17
V5SOLO = R >= 6 and os.environ.get("C12T5_V5SOLO", "1") == "1"    # v5: solo bars 1-4 pure-E glass opening (ft-org 4:5:6 + cl/cr 5:4 + toms54) -> bar 101 heavy riff slam
V5C3 = R >= 6 and os.environ.get("C12T5_V5C3", "1") == "1"        # v5: chorus 3 bars 5-8 soaring 5:4 lead2 counter-line (FOURS) + 7.9k/547 Hz spectrum margin lift
V6CLR = R >= 7 and os.environ.get("C12T5_V6CLR", "1") == "1"        # v6: post-compressor low 547 Hz + mel/org/cl/cr/lead/drums 547 Hz + 8.5 kHz cymbal air -> all 38 bands <= 4.1 dB
V6CRAFT = R >= 7 and os.environ.get("C12T5_V6CRAFT", "1") == "1"    # v6: staggered 5:4 riff1 bars 13-14 + middle pure-third organ build (93-96) + pure-E solo twin-lead & ft-org climax (105-108)
V7CLR = R >= 8 and os.environ.get("C12T5_V7CLR", "1") == "1"        # v7: gtrs 290/540/2400 + post-comp low 182/+2.4 & 547/-5.5 + drums/snare/lead/mel/cl/cr/org(q=2.6) 547 + cym 8.5k -> all 38 bands <= 3.2 dB & F8 <= 1.55
V7CRAFT = R >= 8 and os.environ.get("C12T5_V7CRAFT", "1") == "1"    # v7: verse1 bars 21-24 bare 5:4 hook pocket + end bars 129-130 pure-third ft-org/toms54/lead climax fanfare
V8CLR = R >= 9 and os.environ.get("C12T5_V8CLR", "1") == "1"        # v8: hall 547 notch + Q=6.0 ft-org + gtrs 182/547/635/750 + low 182/547 -> all 38 bands <= 2.6 dB!
V8CRAFT = R >= 9 and os.environ.get("C12T5_V8CRAFT", "1") == "1"    # v8: verse2 bars 49-52 bare pure-C bass-hook pocket + chorus1 bars 41-44 5:4 glass sparkle
V9CLR = R >= 10 and os.environ.get("C12T5_V9CLR", "1") == "1"        # v9: hall/gtrs/low/drums 547/750/97 + cym 7.6k/8.5k -> all 38 bands <= 2.3 dB
V9CRAFT = R >= 10 and os.environ.get("C12T5_V9CRAFT", "1") == "1"    # v9: progressive 2/4-bar groove_v/groove_c/cells/riff phrasing (barvariety >= 72, sl & c1 untouched)
V10CLR = R >= 11 and os.environ.get("C12T5_V10CLR", "1") == "1"        # v10: F8 <= 1.45 gtrs recovery + post-comp low 38/71/83/97/182/547 + drums/hall/cym clarity -> all 38 bands <= 1.7 dB (sl & ft-org untouched)
V10CRAFT = R >= 11 and os.environ.get("C12T5_V10CRAFT", "1") == "1"    # v10: shatter 56 s / 32 s / 32 s flat runs (verse1 bars 29-30 5:4 suspension, deeper v1a/v2a/v2lift/c2a, 4-lap stair crescendo, 4+4 cathedral chorus3)
V11CLR = R >= 12 and os.environ.get("C12T5_V11CLR", "1") == "1"        # v11: center c1 drums (~0.32) + kick 38 + post-comp low + narrow drums/gtrs/hall/lead clarity -> all 38 bands <= 1.50 dB (F8 <= 1.35, sl & ft-org untouched)
V11CRAFT = R >= 12 and os.environ.get("C12T5_V11CRAFT", "1") == "1"    # v11: prog2 5/4 riff answer + 12+8 mel/walls harmonic breathing (barvariety >= 84 both seeds, flatness <= 20%, bar 1 eased toward t4 v15 coda)
V12CLR = R >= 13 and os.environ.get("C12T5_V12CLR", "1") == "1"        # v12: surgical 250/547/4213/97/641/877/1404 clarity -> all 38 bands <= 1.15 dB (F8 <= 1.25, sl & ft-org untouched)
V12CRAFT = R >= 13 and os.environ.get("C12T5_V12CRAFT", "1") == "1"    # v12: bare pure-C verse 2 bars 57-58 chamber suspension, drum-free chorus 2a cathedral duet, unveiled stair lap 1
V13CLR = R >= 14 and os.environ.get("C12T5_V13CLR", "1") == "1"        # v13: gtrs F8 <= 1.00 + light master polish pulling all 38 bands <= 0.85 dB (sl, ft-org, lead/lead2, leadrev, hall untouched)
V13CRAFT = R >= 14 and os.environ.get("C12T5_V13CRAFT", "1") == "1"    # v13: zero extra DYN splits; deeper 5/4 bare chambers across riff2, verse 1b/1c/2b/2lift, middle bass-hook, solo a, chorus 3 & t4 v16 bar 1 seam
V14CLR = R >= 15 and os.environ.get("C12T5_V14CLR", "1") == "1"        # v14: gtrs F8 <= 0.72 + master EQ polish pulling all 38 bands <= 0.55 dB (sl, ft-org, lead/lead2, leadrev, hall untouched)
V14CRAFT = R >= 15 and os.environ.get("C12T5_V14CRAFT", "1") == "1"    # v14: zero extra DYN splits; 4-gear riff 1, whole-bar v1a/v2a openings, 2+2 v1b cells, bare bar-57 v2c, 4+2+2 chorus 2, 3+3 stair laps 3-4, 2+2+4 chorus 3, t4 v18 seam
V15CLR = R >= 16 and os.environ.get("C12T5_V15CLR", "1") == "1"        # v15: F8 <= 0.46 + all 38 exact bands <= 0.36 dB on both seeds (sl, ft-org, lead/lead2, leadrev, hall untouched)
V15CRAFT = R >= 16 and os.environ.get("C12T5_V15CRAFT", "1") == "1"    # v15: zero extra DYN splits; verse 1b 2+2 mel+cells, pure-C ride+ft-org verse 2b, pure-C ft-org verse 2c, pure-E ft-org solo climax, 5/4 hi-hat double-taps + toms54 finale, whole-bar quiet-chamber mel beds & t4 v19 bar 1 seam
V16CLR = R >= 17 and os.environ.get("C12T5_V16CLR", "1") == "1"        # v16: F8 <= 0.38 (0.33-0.34) + all 38 exact bands <= 0.24 dB on both seeds (preserving glue & existing q)
V16CRAFT = R >= 17 and os.environ.get("C12T5_V16CRAFT", "1") == "1"    # v16: zero extra DYN splits; deeper 5/4 graduations across riff1, verse1, riff2, verse2, middle, solo b gallop, stair 3+3 dry-to-erupt, chorus3b & end fanfare double-taps
V17CLR = R >= 18 and os.environ.get("C12T5_V17CLR", "1") == "1"        # v17: preserve F8 0.33, c1 raw & master glue; Law 51/53 sub-100 Hz & 38-band master EQ <= 0.22 dB on both seeds (preserving existing q)
V17CRAFT = R >= 18 and os.environ.get("C12T5_V17CRAFT", "1") == "1"    # v17: zero extra DYN splits; 5/4 (5:4, 12+8, pure 4:5:6 thirds) chamber graduations, beat-19 floor-tom pickups, 12+8 cl/cr fifth shimmers + t4/t6 v21 seams
V18CLR = R >= 19 and os.environ.get("C12T5_V18CLR", "1") == "1"        # v18: preserve F8 0.33, c1 raw, master glue & all 38 q; sub-100 Hz & 38-band master EQ <= 0.22 dB on both seeds
V18CRAFT = R >= 19 and os.environ.get("C12T5_V18CRAFT", "1") == "1"    # v18: zero extra DYN splits; 5/4 (5:4, 12+8, pure 4:5:6 thirds) craft across riff1/v1/riff2/v2/middle/solo/stair/c3/end + bar-4 groove_v snare displacement + smooth bar 139-140 coda seam
V19CLR = R >= 20 and os.environ.get("C12T5_V19CLR", "1") == "1"        # v19: preserve F8 0.33, c1 raw, master glue & all 38 q/cutoffs; exact 38-band max <= 0.22 dB on both seeds
V19CRAFT = R >= 20 and os.environ.get("C12T5_V19CRAFT", "1") == "1"    # v19: zero extra DYN splits; riff 1 bar 17 12+8 suspended break, verse 1a sustained 12+8 open-fifth bass pedals + beat-19 pickup (Law 60), chorus 3 bar 121 cathedral breath, climax snare ghosts, t4 v23 & t6 v23 seams
FTORG = {"ft-org": {"extends": "hammond-b3", "synth": {"layers": [{"type": "additive", "partials": [[0.5, 0.5], [1, 1], [2, 0.55], [4, 0.25]], "damp": 0}]}, "fx": ["drive drive=0.25", "tremolo rate=6.3hz depth=0.14"]}}
ORGSTEADY = R >= 4 and os.environ.get("C12T5_ORGSTEADY", "0") == "1"
OPENTRIM = json.loads(os.environ.get("C12T5_OPENTRIM", '{"cl": [-0.7, 0.0, 0.6, -0.1], "cr": [0.0, 0.0, -0.1, -2.0]}')) if R >= 4 else {}
FIFTH = 1200 * math.log2(3 / 2) - 700    # a pure fifth against the tempered one: +1.955 cents
STAIRC = []                  # the stair's bars: (bar, cents)
# two candidates benched raw on 29 Nov and not built: the scorer made no section of either
STAIRTHIN = R >= 3 and os.environ.get("C12T5_THIN", "1" if R >= 4 else "0") == "1"       # the stair's first two laps alone: organ, bass and lead; the kit ride and kick
SOLOTHIN = int(os.environ.get("C12T5_SOLOTHIN", "0")) if R >= 3 else 0  # the solo's first bars over keys, bass and kit alone (bars)
SOLOKEYS = os.environ.get("C12T5_SOLOKEYS", "org")
T = {}
SECT = {}
LANE = []                    # the lane `tune`: (beats, octaves above the eighth harmonic)
SUNG = []                    # every statement the filter sings: (name, [(beat, beats, harmonic)])
RND = {g: random.Random(f"c12t5-{g}") for g in ("gl", "gr", "wl", "wr")}
PM = 0.6


def nm(n):
    return f"{NAMES[n % 12]}{n // 12 - 1}"


def note(track, at, ln, midi, vel, cents=0.0, **expr):
    """a note or a chord (`midi`: a number or a list), `cents` above the written key"""
    semis = round(cents / 100); bend = round(cents / 100 - semis, 5)
    ms = midi if isinstance(midi, (list, tuple)) else [midi]
    n = {"at": round(at, 5), "len": round(ln, 5), "pitch": ",".join(nm(x + semis) for x in ms), "vel": round(min(1.0, max(0.05, vel)), 3), "bend": bend}
    if expr: n["expr"] = expr
    T.setdefault(track, []).append(n)


def drum(track, piece, at, vel):
    T.setdefault(track, []).append({"at": round(at, 5), "pitch": piece, "vel": round(min(1.0, max(0.05, vel)), 3)})


def bar(b):
    return b * BAR


FOURS = (0, 4, 8, 12, 16)    # five fours: the beats
FIVES = (0, 5, 10, 15)       # four fives
GS = 44                      # G#2
# THE HOOK: semitones above the root, and the same notes as harmonics of G sharp 1
RH = [4, 4, 2, 2, 4, 4]
PH_A = [0, 7, 5, 4, 5, 7]
PH_B = [0, 10, 7, 5, 4, 5]
PH_C = [10, 12, 10, 7, 4, 0]
HOOK = [PH_A, PH_B, PH_A, PH_C]
PH_A2 = [4, 10, 9, 7, 9, 10]   # the first phrase a third above, in the scale (mixolydian)
HARM = {0: 8, 4: 10, 5: 11, 7: 12, 10: 14, 12: 16}
# THE RIFF: four groups of five sixteenths; (semitones above G#2, muted?, sixteenths)
RIFF_A = [(0, 0, 1), (0, 1, 1), (0, 1, 1), (4, 0, 1), (0, 1, 1), (0, 0, 1), (0, 1, 1), (0, 1, 1), (7, 0, 1), (0, 1, 1),
          (0, 0, 1), (0, 1, 1), (0, 1, 1), (10, 0, 1), (0, 1, 1), (7, 0, 1), (5, 0, 1), (4, 0, 1), (0, 0, 2)]
RIFF_B = [(0, 0, 1), (0, 1, 1), (0, 1, 1), (10, 0, 1), (0, 1, 1), (0, 0, 1), (0, 1, 1), (0, 1, 1), (7, 0, 1), (0, 1, 1),
          (0, 0, 1), (0, 1, 1), (0, 1, 1), (4, 0, 1), (0, 1, 1), (4, 0, 1), (5, 0, 1), (7, 0, 1), (-2, 0, 1), (0, 0, 1)]
# THE CHORUS: (root's MIDI note, sixteenths, the keys' triad): G sharp, C, E, and home by D sharp
TRI = {44: (56, 60, 63), 48: (55, 60, 64), 52: (56, 59, 64), 39: (55, 58, 63), 42: (54, 58, 61), 40: (56, 59, 64)}
CHORDS = [[(44, 20)], [(48, 20)], [(52, 20)], [(44, 12), (39, 8)]]
SOLO_CH = [44, 44, 42, 42, 40, 40, 42, 42, 44, 44, 39, 39]
# the two clean cells: four sixteenths (five to a bar) and five sixteenths (four to a bar)
CELL4 = [56, 60, 63, 60]                 # G#3 C4 D#4 C4
CELL5 = [80, 75, 72, 75, 78]             # G#5 D#5 C5 D#5 F#5


def tune(track, at, phrases, vel, base=68, gate=0.96, harmonic=False, cents=0.0):
    """the hook in played notes; `harmonic`: every note tuned to its harmonic of G sharp 1; `cents`: the whole phrase moved (v3: the stair)"""
    t = at
    for ph in phrases:
        for s, d in zip(ph, RH):
            c = ((1200 * math.log2(HARM[s] / 8) - 100 * s) if harmonic else 0.0) + cents       # HARM has the hook's notes; PH_A2 is not sung
            note(track, t, d * S16 * gate, base + s, vel * (1.0 if d >= 4 else 0.9), c); t += d * S16
    return t


def sing(name, b, phrases, vel=0.82):
    """THE TUNE NOBODY PLAYS: the two singing guitars hold G sharp 1, a bar a stroke; the lane walks the filter"""
    seq = []
    for i, ph in enumerate(phrases):
        for g in SINGERS: note(g, bar(b + i), BAR * 0.99, 32, vel)
        t = bar(b + i)
        for s, d in zip(ph, RH):
            v = round(math.log2(HARM[s] / 8), 5); LANE.append((t, v)); LANE.append((t + d * S16 - GLIDE, v)); seq.append((round(t, 5), d * S16, HARM[s])); t += d * S16
    SUNG.append((name, seq))


def hold(b, n, h, vel=0.7):
    """the singing guitars on one harmonic"""
    for i in range(n):
        for g in SINGERS: note(g, bar(b + i), BAR * 0.99, 32, vel)
    v = round(math.log2(h / 8), 5); LANE.append((bar(b), v)); LANE.append((bar(b + n) - GLIDE, v))


def riff(b, cells, gtrs=("gl", "gr"), bass=True, vel=0.8, tr=0, cents=0.0, prog2=False, gallop=False):
    for i, cell in enumerate(cells):
        t = bar(b + i); opens = []; p = 0
        for s, mute, ln in cell:
            sh = (-4, -2, 5, -5)[i % 4] if (prog2 and p >= 10) else 0
            for g in gtrs:
                j = RND[g].gauss(0, 0.003) if g != "gl" else 0.0
                v = vel * (0.78 if mute else 1.0) * (1 + RND[g].uniform(-0.04, 0.04))
                if mute: note(g, t + j, S16 * ln * 0.9, GS + tr + sh, v, cents, pm=PM)
                else:
                    g_oct = 12 if (V9CRAFT and i % 4 == 3 and p + ln == 20) else 0
                    note(g, t + j, S16 * ln * 0.97, GS + tr + s + sh + g_oct, v, cents)
            if not mute: opens.append((p, s + sh))
            elif gallop and bass and p in (2, 7, 12): note("bass", bar(b + i) + p * S16, S16 * 0.85, 32 + tr + sh, vel * 0.72, cents)
            p += ln; t += S16 * ln
        assert p == 20, p
        if bass:                                                            # the bass: the open notes, each held to the next
            for k, (p0, s) in enumerate(opens):
                p1 = opens[k + 1][0] if k + 1 < len(opens) else 20
                b_sh, b_dc = ((7, FIFTH) if (V9CRAFT and i % 2 == 1 and k == len(opens) - 1) else ((12, 0.0) if (V9CRAFT and i % 4 == 3 and k == len(opens) - 2) else (0, 0.0)))
                note("bass", bar(b + i) + p0 * S16, (p1 - p0) * S16 * 0.93, 32 + tr + s + b_sh, vel * 0.95, cents + b_dc)


def cells(b, n, vel=0.5, four="cl", five="cr", tr=0, cents=0.0):
    """the two clean cells: four sixteenths against five; together on every bar line"""
    for i in range(n):
        c5 = (CELL5[::-1] if (V9CRAFT and i % 2 == 1) else CELL5)
        for e in range(20):
            if four:
                p4 = CELL4[e % 4] + tr + (12 if (V9CRAFT and i % 2 == 1 and e == 0) else (7 if (V9CRAFT and i % 4 == 3 and e in (8, 12, 16)) else 0))
                c4d = FIFTH if (V9CRAFT and i % 4 == 3 and e in (8, 12, 16)) else 0.0
                note(four, bar(b + i) + e * S16, S16 * 1.8, p4, vel + (0.1 if e % 4 == 0 else 0), cents + c4d)
            if five: note(five, bar(b + i) + e * S16, S16 * 1.6, c5[e % 5] + tr, vel * 0.85 + (0.1 if e % 5 == 0 else 0), cents)


def groove_v(b, n, vel=1.0, crash=True, ride=False, roll=False):
    """the verse: the hat counts five fours (the beats), the kick four fives; the snare on the second and fourth beats"""
    for i in range(n):
        t = bar(b + i)
        if crash and i % 4 == 0: drum("cym", "c", t, 0.85 * vel)
        for e in range(0, 20, 2):
            alt_r = V9CRAFT and (i % 2 == 1) and (e in (2, 6, 10, 14, 18))
            if ride and not alt_r: drum("ride", "rb" if e in FOURS else "rd", t + e * S16, (0.55 if e in FOURS else 0.4) * vel)
            elif (not ride) and alt_r: drum("ride", "rd", t + e * S16, 0.44 * vel)
            else: drum("hat", "h", t + e * S16, (0.64 if e in FOURS else 0.4) * vel)
        for e in FIVES: drum("kick", "k", t + e * S16, (0.92 if e == 0 else 0.82) * vel)
        for e in ((4, 11) if (V18CRAFT and i % 4 == 3) else (4, 12)): drum("snare", "s", t + e * S16, 0.9 * vel)
        drum("snare", "g", t + 18 * S16, 0.4 * vel)
        if V9CRAFT:
            if i % 2 == 1:
                drum("kick", "k", t + 14 * S16, 0.72 * vel)
                drum("ride" if not ride else "hat", "rb" if not ride else "h", t + 16 * S16, 0.56 * vel)
                drum("cym", "x", t + 8 * S16, 0.54 * vel); drum("kick", "k", t + 18 * S16, 0.68 * vel)
                drum("toms", "t2", t + 17 * S16, 0.54 * vel); drum("toms", "t3", t + 19 * S16, 0.58 * vel)
            if i % 4 == 3:
                drum("cym", "x", t + 10 * S16, 0.62 * vel); drum("snare", "s", t + 14 * S16, 0.68 * vel); drum("toms", "ft", t + 16 * S16, 0.66 * vel)
        if roll:
            for e in range(20):
                if e not in FIVES and e not in (4, 12): drum("kick", "k", t + e * S16, 0.58 * vel)


def groove_c(b, n, vel=1.0, roll=False, prog=False):
    """the chorus: the crash-ride counts five fours, the kick four fives, one snare a bar on the fourth beat"""
    for i in range(n):
        t = bar(b + i)
        if i % 4 == 0: drum("cym", "c", t, 0.95 * vel)
        for e in FOURS: drum("cym", "x", t + e * S16, (0.7 if e == 0 else 0.55) * vel)
        for e in FIVES: drum("kick", "k", t + e * S16, (0.95 if e == 0 else 0.84) * vel)
        drum("snare", "s", t + 12 * S16, 0.98 * vel)
        drum("kick", "k", t + 18 * S16, 0.72 * vel)
        if roll:
            for e in range(20):
                if e not in FIVES and e not in (12, 18): drum("kick", "k", t + e * S16, 0.58 * vel)
        if prog and V9CRAFT:
            if i % 2 == 1:
                drum("toms", "t1", t + 14 * S16, 0.58 * vel); drum("snare", "g", t + 16 * S16, 0.62 * vel)
            if i % 4 == 3:
                drum("cym", "c", t + 10 * S16, 0.72 * vel); drum("toms", "ft", t + 17 * S16, 0.64 * vel)


def fill(b, vel=0.85, groups=1):
    """sixteenths down the toms over the last group (or two) of five sixteenths"""
    t = bar(b) + (20 - 5 * groups) * S16
    seq = (["s", "s", "t1", "s", "t1"] if groups == 2 else []) + ["t1", "t2", "t3", "ft", "ft2"]
    for i, p in enumerate(seq): drum("snare" if p == "s" else "toms", p, t + i * S16, vel * (0.75 + 0.25 * i / len(seq)))


def toms54(b, n, vel=0.6, prog=False):
    """5 against 4 on two drums a major third apart: the low one (G#2) counts four fives, the high one (C3) five fours"""
    for i in range(n):
        t = bar(b + i)
        if prog and V9CRAFT and i % 2 == 1:
            for k_, e in enumerate(FIVES): drum("toms", "ft2" if k_ % 2 == 1 else "ft", t + e * S16, (0.9 if e == 0 else 0.8) * vel)
            for p_, e in zip(("t2", "t1", "t2", "t3"), FOURS[1:]): drum("toms", p_, t + e * S16, 0.68 * vel)
            drum("snare", "g", t + 14 * S16, 0.48 * vel)
        else:
            for e in FIVES: drum("toms", "ft", t + e * S16, (0.9 if e == 0 else 0.8) * vel)
            for e in FOURS[1:]: drum("toms", "t3", t + e * S16, 0.66 * vel)


def hzs(f):
    return f"{f:.4f}".rstrip("0").rstrip(".") + "hz"


def stroke(b, e0, n, root, vel, walls=True, chug=True, bass=True, keys="org", cents=0.0, pure=False, wlen=None, gallop=False):
    """a chord for n sixteenths from sixteenth e0 of bar b: the walls hold it; the guitars and the bass count fives"""
    t = bar(b) + e0 * S16
    if walls:
        _wn = wlen if wlen is not None else n
        for w in ("wl", "wr"): note(w, t + RND[w].gauss(0, 0.003), _wn * S16 * 0.985, [root, root + 7, root + 12], vel * (1 + RND[w].uniform(-0.03, 0.03)), cents)
    if keys and pure:                                                       # the triad 4:5:6 on the chord's root, each note in Hz
        for m in TRI[root]:
            dc = {0: 0.0, 4: PURE3, 7: FIFTH}[(m - root) % 12]
            T.setdefault(keys, []).append({"at": round(t, 5), "len": round(n * S16 * 0.99, 5), "pitch": hzs(A4 * 2 ** ((m - 69) / 12 + (cents + dc) / 1200)), "vel": round(0.6 * vel, 3), "bend": 0.0})
    elif keys: note(keys, t, n * S16 * 0.99, list(TRI[root]), 0.6 * vel, cents)
    for e in range(e0, e0 + n, 5):
        g5 = min(5, e0 + n - e)
        if chug:
            for g in ("gl", "gr"):
                j = RND[g].gauss(0, 0.003) if g != "gl" else 0.0
                if gallop and g5 >= 4:
                    note(g, bar(b) + e * S16 + j, 2 * S16 * 0.94, [root, root + 7], vel * 0.95, cents)
                    note(g, bar(b) + (e + 2) * S16 + j, S16 * 0.90, [root, root + 7], vel * 0.84, cents)
                else:
                    note(g, bar(b) + e * S16 + j, min(3, g5) * S16 * 0.95, [root, root + 7], vel * 0.95, cents)
                for m in (3, 4):
                    if m < g5: note(g, bar(b) + (e + m) * S16 + j, S16 * 0.88, root, vel * 0.7, cents, pm=PM)
        if bass:
            if gallop and g5 >= 4:
                note("bass", bar(b) + e * S16, 3 * S16 * 0.93, root - 12, 0.9 * vel, cents)
                note("bass", bar(b) + (e + 3) * S16, (g5 - 3) * S16 * 0.90, root - 12, 0.78 * vel, cents)
            else: note("bass", bar(b) + e * S16, g5 * S16 * 0.93, root - 12, 0.9 * vel, cents)


def chords(b, n, vel=0.86, drums=True, roll=False, prog=False, breath=False, **kw):
    for i in range(n):
        e0 = 0
        for root, six in CHORDS[i % 4]:
            _wl = 12 if (breath and six == 20 and i % 2 == 1) else None
            stroke(b + i, e0, six, root, vel, wlen=_wl, **kw); e0 += six
    if drums: groove_c(b, n, roll=roll, prog=prog)


C3_FOURS = [[75, 80, 84, 80, 87], [79, 84, 88, 84, 88], [76, 80, 83, 88, 83], [80, 84, 87, 82, 87]]


def melody(b, ending, vel=0.86, second=False, counter54=False):
    """the chorus's tune, four bars: each chord's third, rising a major third a bar; `second`: a voice above it on lead2"""
    M = [[(72, 12, 75), (75, 4, 80), (72, 4, 75)], [(76, 12, 79), (79, 4, 84), (76, 4, 79)], [(80, 12, 83), (83, 4, 88), (80, 4, 83)], ending]
    for i, ph in enumerate(M):
        t = bar(b + i); assert sum(d for _, d, _ in ph) == 20
        for p, d, h in ph:
            note("lead", t, d * S16 * 0.97, p, vel)
            if second and not counter54: note("lead2", t, d * S16 * 0.97, h, vel * 0.9)
            t += d * S16
        if second and counter54:
            for k, q in enumerate(FOURS):
                note("lead2", bar(b + i) + q * S16, 4 * S16 * 0.95, C3_FOURS[i][k], vel * 0.88)


END1 = [(84, 8, 87), (82, 4, 85), (79, 4, 82), (82, 4, 87)]
END2 = [(84, 12, 87), (87, 8, 82)]


def lift(b, vel=0.8, cents=(0.0, 0.0)):
    """four bars before a chorus: E, then D sharp, held; the kit counts fives and builds"""
    for i, root in enumerate((40, 40, 39, 39)):
        stroke(b + i, 0, 20, root, vel + 0.02 * i, chug=(i >= 2), keys="mel", cents=cents[i // 2], wlen=(12 if (V11CRAFT and i < 2) else None), gallop=(V15CRAFT and i >= 2))
        if i % 2 == 0: drum("cym", "c", bar(b + i), 0.8)
        for e in FIVES: drum("kick", "k", bar(b + i) + e * S16, 0.75 + 0.04 * i)
        for e in FOURS: drum("hat", "h", bar(b + i) + e * S16, 0.55)
        if i >= 2:
            for e in range(0, 20, 2): drum("snare", "s" if e % 4 == 0 else "g", bar(b + i) + e * S16, 0.45 + 0.02 * e + 0.1 * (i - 2))
    fill(b + 3, groups=2)


def verse(b, voices, tr=0, cents=0.0, liftc=(0.0, 0.0)):
    """sixteen bars: the riff with the hook over its first eight; four bars of the cells; the lift. `tr`, `cents`: the verse's key above G sharp (round 4: verse 2)"""
    if (V7CRAFT and tr == 0) or (V8CRAFT and tr > 0):
        if V19CRAFT and tr == 0:
            riff(b, [RIFF_A, RIFF_B], gtrs=(), bass=True, vel=0.42, tr=tr, cents=cents)
            riff(b + 2, [RIFF_A, RIFF_B], gtrs=(), bass=True, vel=0.76, tr=tr, cents=cents)
        else:
            riff(b, [RIFF_A, RIFF_B] * 2, gtrs=(), bass=(voices[0] != "bass"), vel=0.76, tr=tr, cents=cents)
        None if V15CRAFT else cells(b + 3, 1, vel=0.44, tr=tr, cents=cents) if (V14CRAFT and tr > 0) else cells(b + 2, 2, vel=0.46 if (V10CRAFT and tr == 0) else 0.44, tr=tr, cents=cents) if V12CRAFT else cells(b, 4, vel=0.46 if (V10CRAFT and tr == 0) else 0.44, tr=tr, cents=cents)
        if not ((V10CRAFT and tr == 0) or (V12CRAFT and tr > 0)): toms54(b, 4, vel=0.46, prog=True)
        drum("cym", "c", bar(b), 0.72)
        for _i in range(4):
            if V12CRAFT and _i < 2: continue
            if (V10CRAFT and tr == 0) or (V12CRAFT and tr > 0): drum("kick", "k", bar(b + _i), 0.62)
            else:
                for _e in FIVES: drum("kick", "k", bar(b + _i) + _e * S16, 0.66 if _e == 0 else 0.54)
            for _q in FOURS:
                if not (V16CRAFT and tr > 0 and _i == 2 and _q > 0): drum("ride", "rb" if _q == 0 else "rd", bar(b + _i) + _q * S16, (0.40 if (V10CRAFT and tr == 0) else 0.44) if _q == 0 else (0.26 if (V10CRAFT and tr == 0) else 0.32))
            if V9CRAFT and _i % 2 == 1 and not ((V10CRAFT and tr == 0) or (V12CRAFT and tr > 0)):
                drum("snare", "g", bar(b + _i) + 12 * S16, 0.56); drum("kick", "k", bar(b + _i) + 18 * S16, 0.60); drum("hat", "h", bar(b + _i) + 6 * S16, 0.44)
        if V10CRAFT and tr == 0:
            if V14CRAFT:
                for _io, _rto in enumerate((44, 40, 44, 39)): stroke(b + _io, 0, 20, _rto, 0.72 if V19CRAFT else 0.36, walls=False, chug=False, bass=False, pure=ORGPURE)
            for _i, _ch in enumerate(([56, 60, 63], [52, 56, 59], [49, 53, 56], [51, 56, 58])):
                if V16CRAFT and _i < 2: continue
                if V11CRAFT and not V15CRAFT and not (V14CRAFT and _i < 2):
                    note("mel", bar(b + _i), 12 * S16 * 0.97, _ch, 0.46)
                    note("mel", bar(b + _i) + 12 * S16, 8 * S16 * 0.97, [_p + 12 for _p in _ch], 0.44)
                else:
                    note("mel", bar(b + _i), BAR * 0.99, _ch, 0.46)
            riff(b + 4, [RIFF_A, RIFF_B] * 2, vel=0.84, tr=tr, cents=cents, prog2=V11CRAFT, gallop=V15CRAFT); groove_v(b + 4, 4)
            if V16CRAFT:
                for _ib in (6, 7):
                    for _ef in FIVES: drum("hat", "h", bar(b + _ib) + (_ef + 1) * S16, 0.44)
            if V17CRAFT:
                note("cl", bar(b + 6) + 12 * S16, 8 * S16 * 0.95, [68, 75], 0.40); note("cr", bar(b + 7) + 12 * S16, 8 * S16 * 0.95, [63, 70], 0.40)
            if V18CRAFT:
                stroke(b + 4, 12, 8, 40, 0.62 if V19CRAFT else 0.42, walls=False, chug=False, bass=False, pure=ORGPURE)
                stroke(b + 5, 12, 8, 42, 0.64 if V19CRAFT else 0.44, walls=False, chug=False, bass=False, pure=ORGPURE)
                for _ef1b in FIVES: drum("hat", "h", bar(b + 5) + (_ef1b + 1) * S16, 0.42)
            if V19CRAFT:
                for _ig1b in (5, 7): drum("snare", "g", bar(b + _ig1b) + 14 * S16, 0.42)
                for _ef1x in FIVES: drum("hat", "h", bar(b + 4) + (_ef1x + 1) * S16, 0.46)
                for _iv1q in (4, 5, 6, 7):
                    for _qf1 in FOURS: drum("hat", "h", bar(b + _iv1q) + (_qf1 + 1) * S16, 0.52)
                for _ef1p in FIVES: drum("hat", "h", bar(b + 5) + (_ef1p + 2) * S16, 0.48)
            cells(b + 6, 2, vel=0.38, five="cr", tr=tr, cents=cents) if V14CRAFT else cells(b + 4, 4, vel=0.38, five="cr", tr=tr, cents=cents)
            for _i, _ch in enumerate(([56, 60, 63], [54, 58, 61], [52, 56, 59], [51, 56, 58])):
                if V15CRAFT and _i < 2: continue
                if V11CRAFT:
                    note("mel", bar(b + 4 + _i), 12 * S16 * 0.97, _ch, 0.42, cents)
                    note("mel", bar(b + 4 + _i) + 12 * S16, 8 * S16 * 0.97, [_p + 12 for _p in _ch], 0.44, cents)
                else:
                    note("mel", bar(b + 4 + _i), BAR * 0.99, _ch, 0.42, cents)
            drum("cym", "c", bar(b + 8), 0.74)
            for _k, (_rt, _ch) in enumerate(((40, [52, 56, 59]), (37, [49, 52, 56]), (42, [54, 58, 61]), (39, [51, 56, 58]))):
                _t0 = bar(b + 8 + _k // 2) + (10 * S16 if _k % 2 else 0)
                note("bass", _t0, 10 * S16 * 0.96, _rt, 0.80)
                note("mel", _t0, 10 * S16 * 0.98, _ch, 0.52)
            for _i in (8, 9):
                if not (V13CRAFT and _i == 8): drum("kick", "k", bar(b + _i), 0.72)
                for _q in FOURS: drum("ride", "rb" if _q == 0 else "rd", bar(b + _i) + _q * S16, 0.44 if _q == 0 else 0.32)
            if V17CRAFT:
                stroke(b + 8, 0, 20, 40, 0.62 if V19CRAFT else 0.40, walls=False, chug=False, bass=False, pure=ORGPURE); stroke(b + 9, 0, 20, 42, 0.64 if V19CRAFT else 0.42, walls=False, chug=False, bass=False, pure=ORGPURE)
            (cells(b + 8, 1, vel=0.52, five=None, tr=-4), cells(b + 9, 1, vel=0.52, five="cr", tr=-4)) if V16CRAFT else cells(b + 8, 2, vel=0.52, five="cr", tr=-4); (toms54(b + 9, 1, vel=0.56, prog=True) if V13CRAFT else toms54(b + 8, 2, vel=0.56, prog=True)); (drum("toms", "ft2", bar(b + 9) + 19 * S16, 0.72) if V17CRAFT else fill(b + 9))
            riff(b + 10, [RIFF_A, RIFF_B], vel=0.88, tr=tr, cents=cents, prog2=V11CRAFT, gallop=V15CRAFT); groove_v(b + 10, 2)
            if V18CRAFT:
                note("cl", bar(b + 10) + 12 * S16, 8 * S16 * 0.95, [68, 72], 0.40, PURE3); note("cr", bar(b + 11) + 12 * S16, 8 * S16 * 0.95, [75, 80], 0.42)
                for _ef1 in FIVES: drum("hat", "h", bar(b + 11) + (_ef1 + 1) * S16, 0.42)
            if V19CRAFT:
                for _ef1c in FIVES: drum("hat", "h", bar(b + 10) + (_ef1c + 1) * S16, 0.44)
                for _iv1cq in (10, 11):
                    for _qf1c in FOURS: drum("hat", "h", bar(b + _iv1cq) + (_qf1c + 1) * S16, 0.52)
                for _ef1cp in FIVES: drum("hat", "h", bar(b + 10) + (_ef1cp + 2) * S16, 0.46)
        elif V10CRAFT and tr > 0:
            if V14CRAFT:
                for _io in range(2): stroke(b + _io, 0, 20, 48, 0.68 if V19CRAFT else 0.36, walls=False, chug=False, bass=False, cents=cents, pure=ORGPURE)
            if V11CRAFT:
                for _i, (_c1, _c2) in enumerate((([60, 64, 67], [67, 70, 72]), ([58, 62, 65], [65, 69, 72]), ([56, 60, 63], [63, 67, 70]), ([55, 59, 62], [62, 67, 71]))):
                    if V17CRAFT and _i < 2: continue
                    if V15CRAFT or (V14CRAFT and _i < 2):
                        note("mel", bar(b + _i), BAR * 0.99, _c1, 0.44, cents)
                    else:
                        note("mel", bar(b + _i), 12 * S16 * 0.97, _c1, 0.44, cents)
                        note("mel", bar(b + _i) + 12 * S16, 8 * S16 * 0.97, _c2, 0.44, cents)
            riff(b + 4, [RIFF_A, RIFF_B] * 2, vel=0.84, tr=tr, cents=cents, prog2=V11CRAFT, gallop=V15CRAFT); groove_v(b + 4, 4, ride=V15CRAFT)
            if V15CRAFT:
                for _io2 in (6, 7): stroke(b + _io2, 0, 20, 48, 0.64 if V19CRAFT else 0.44, walls=False, chug=False, bass=False, cents=cents, pure=ORGPURE)
            cells(b + 6, 2, vel=0.40, five="cr", tr=tr, cents=cents) if V16CRAFT else (cells(b + 4, 4, vel=0.40, five="cr", tr=tr, cents=cents) if V15CRAFT else (cells(b + 6, 2, vel=0.38, five="cr", tr=tr, cents=cents) if V13CRAFT else cells(b + 4, 4, vel=0.38, five="cr", tr=tr, cents=cents)))
            for _i, _ch in enumerate(([56, 60, 63], [54, 58, 61], [52, 56, 59], [51, 56, 58])):
                if V17CRAFT and _i < 2: continue
                if V11CRAFT:
                    note("mel", bar(b + 4 + _i), 12 * S16 * 0.97, _ch, 0.42, cents)
                    note("mel", bar(b + 4 + _i) + 12 * S16, 8 * S16 * 0.97, [_p + 12 for _p in _ch], 0.44, cents)
                else:
                    note("mel", bar(b + 4 + _i), BAR * 0.99, _ch, 0.42, cents)
            if V17CRAFT:
                note("cl", bar(b + 6) + 12 * S16, 8 * S16 * 0.95, [64, 71], 0.40, cents); note("cr", bar(b + 7) + 12 * S16, 8 * S16 * 0.95, [67, 74], 0.40, cents)
            if V18CRAFT:
                for _iv2b in (6, 7):
                    for _ef2 in FIVES: drum("hat", "h", bar(b + _iv2b) + (_ef2 + 1) * S16, 0.42)
            if V19CRAFT:
                for _ig2b in (5, 7): drum("snare", "g", bar(b + _ig2b) + 14 * S16, 0.42)
                for _ef2x in FIVES: drum("hat", "h", bar(b + 4) + (_ef2x + 1) * S16, 0.46)
                for _iv2q in (4, 5, 6, 7):
                    for _qf2 in FOURS: drum("hat", "h", bar(b + _iv2q) + (_qf2 + 1) * S16, 0.48)
                for _iv2p in (5, 7):
                    for _ef2p in FIVES: drum("hat", "h", bar(b + _iv2p) + (_ef2p + 2) * S16, 0.44)
            if V12CRAFT:
                drum("cym", "c", bar(b + 8), 0.74)
                if V15CRAFT:
                    for _iv2 in (8, 9): stroke(b + _iv2, 0, 20, 48, 0.62 if V19CRAFT else 0.42, walls=False, chug=False, bass=False, cents=cents, pure=ORGPURE)
                for _k, (_rt, _ch) in enumerate(((48, [60, 64, 67]), (45, [57, 60, 64]), (41, [53, 57, 60]), (43, [55, 59, 62]))):
                    _t0 = bar(b + 8 + _k // 2) + (10 * S16 if _k % 2 else 0)
                    note("bass", _t0, 10 * S16 * 0.96, _rt - 12, 0.78, cents)
                    note("mel", _t0, 10 * S16 * 0.98, _ch, 0.50, cents)
                drum("kick", "k", bar(b + 9), 0.68)
                for _q in FOURS: drum("ride", "rb" if _q == 0 else "rd", bar(b + 9) + _q * S16, 0.42 if _q == 0 else 0.30)
                if V18CRAFT: note("cl", bar(b + 9) + 12 * S16, 8 * S16 * 0.95, [72, 76], 0.38, cents)
                toms54(b + 9, 1, vel=0.54, prog=True); fill(b + 9)
                riff(b + 10, [RIFF_A, RIFF_B], vel=0.88, tr=tr, cents=cents, prog2=V11CRAFT, gallop=V15CRAFT); groove_v(b + 10, 2)
                if V16CRAFT:
                    for _iv2c in (10, 11):
                        for _ef in FIVES: drum("hat", "h", bar(b + _iv2c) + (_ef + 1) * S16, 0.44)
                if V18CRAFT: stroke(b + 11, 12, 8, 52, 0.64 if V19CRAFT else 0.44, walls=False, chug=False, bass=False, cents=2 * PURE3, pure=ORGPURE)
                if V19CRAFT:
                    for _iv2cq in (10, 11):
                        for _qf2c in FOURS: drum("hat", "h", bar(b + _iv2cq) + (_qf2c + 1) * S16, 0.52)
                    for _ef2cp in FIVES: drum("hat", "h", bar(b + 10) + (_ef2cp + 2) * S16, 0.46)
                for _i, _ch in enumerate(([56, 60, 63], [55, 59, 62])):
                    note("mel", bar(b + 10 + _i), 12 * S16 * 0.97, _ch, 0.48, cents)
                    note("mel", bar(b + 10 + _i) + 12 * S16, 8 * S16 * 0.97, [_p + 12 for _p in _ch], 0.46, cents)
            else:
                riff(b + 8, [RIFF_A, RIFF_B], vel=0.82, tr=tr - 2, cents=cents, prog2=V11CRAFT); riff(b + 10, [RIFF_A, RIFF_B], vel=0.86, tr=tr, cents=cents, prog2=V11CRAFT)
                for _i, _ch in enumerate(([60, 64, 67], [58, 62, 65], [56, 60, 63], [55, 59, 62])):
                    note("mel", bar(b + 8 + _i), BAR * 0.99, _ch, 0.48, cents)
                groove_v(b + 8, 4)
        else:
            riff(b + 4, [RIFF_A, RIFF_B] * 4, vel=0.84, tr=tr, cents=cents); groove_v(b + 4, 8)
    else:
        riff(b, [RIFF_A, RIFF_B] * 2, bass=(voices[0] != "bass"), vel=0.8, tr=tr, cents=cents); riff(b + 4, [RIFF_A, RIFF_B] * 4, vel=0.82, tr=tr, cents=cents); groove_v(b, 12)
    for k, v in enumerate(voices):
        if v == "bass": tune("bass", bar(b + 4 * k), HOOK, 0.92, base=44 + tr, cents=cents)
        else: tune("lead", bar(b + 4 * k), HOOK, 0.8 + 0.04 * k, base=68 + tr, cents=cents)
    (cells(b + 9, 3, vel=0.42, five="cr", tr=tr, cents=cents) if (V15CRAFT and tr > 0) else cells(b + 8, 4, vel=0.42, five=("cr" if voices[0] == "bass" else None), tr=tr, cents=cents))
    (drum("toms", "ft2", bar(b + 3) + 19 * S16, 0.72) if ((V19CRAFT and tr == 0) or (V17CRAFT and tr > 0)) else fill(b + 3)); fill(b + 7); fill(b + 11)
    if V5SOLO and tr > 0:
        for i, (rt, cc) in enumerate(((40, 2 * PURE3), (44, 0.0), (48, PURE3), (39, 0.0))):
            stroke(b + 12 + i, 0, 20, rt, 0.76 + 0.03 * i, cents=cc, walls=False, chug=False, pure=ORGPURE)
            if V11CRAFT:
                if not (V17CRAFT and i < 2):
                    note("mel", bar(b + 12 + i), 12 * S16 * 0.97, [rt + 12, rt + 16, rt + 19], 0.48, cc)
                    note("mel", bar(b + 12 + i) + 12 * S16, 8 * S16 * 0.97, [rt + 19, rt + 24, rt + 28], 0.46, cc)
            else:
                note("mel", bar(b + 12 + i), BAR * 0.99, [rt + 12, rt + 16, rt + 19], 0.48, cc)
            if not (V14CRAFT and i < 2):
                for q in ((0,) if (V19CRAFT and i == 2) else FOURS): drum("ride", "rb" if q == 0 else "rd", bar(b + 12 + i) + q * S16, 0.46 if q == 0 else 0.34)
        drum("cym", "c", bar(b + 12), 0.74)
        toms54(b + 15, 1, vel=0.62, prog=True) if V19CRAFT else (toms54(b + 14, 2, vel=0.62, prog=True) if V12CRAFT else toms54(b + 12, 4, vel=0.62, prog=True))
        cells(b + 15, 1, vel=0.44, tr=tr, cents=cents) if V15CRAFT else (cells(b + 14, 2, vel=0.44, tr=tr, cents=cents) if V13CRAFT else cells(b + 12, 4, vel=0.44, tr=tr, cents=cents))
        if V18CRAFT: note("cl", bar(b + 14) + 12 * S16, 8 * S16 * 0.95, [72, 79], 0.40, PURE3); note("cr", bar(b + 15) + 12 * S16, 8 * S16 * 0.95, [75, 82], 0.42)
        fill(b + 15, groups=2)
    else:
        lift(b + 12, cents=liftc)
        if V15CRAFT: cells(b + 14, 2, vel=0.38) if V16CRAFT else cells(b + 12, 4, vel=0.38)
        if V17CRAFT: note("cl", bar(b + 14) + 12 * S16, 8 * S16 * 0.95, [68, 75], 0.38, liftc[0]); note("cr", bar(b + 15) + 12 * S16, 8 * S16 * 0.95, [63, 70], 0.38, liftc[1])
        if V19CRAFT:
            for _qfl1 in FOURS: drum("hat", "h", bar(b + 12) + (_qfl1 + 1) * S16, 0.50)


def solo(b):
    S = [[(75, 4), (80, 6), (78, 2), (77, 2), (75, 6)],
         [(72, 2), (75, 2), (80, 4), (84, 8), (82, 2), (80, 2)],
         [(82, 6), (78, 2), (82, 2), (85, 6), (82, 4)],
         [(80, 2), (82, 2), (85, 2), (87, 6), (85, 2), (82, 2), (80, 4)],
         [(83, 6), (80, 2), (76, 2), (80, 2), (83, 2), (88, 6)],
         [(87, 2), (88, 2), (87, 2), (83, 2), (80, 4), (78, 4), (75, 4)],
         [(78, 1), (82, 1), (85, 1), (82, 1), (78, 1), (82, 1), (85, 1), (90, 3), (89, 2), (87, 2), (85, 6)],
         [(82, 1), (85, 1), (87, 1), (85, 1), (82, 1), (85, 1), (87, 1), (90, 1), (92, 4), (90, 2), (87, 2), (85, 4)],
         [(92, 6), (90, 2), (87, 2), (84, 2), (87, 2), (92, 6)],
         [(80, 1), (84, 1), (87, 1), (84, 1), (80, 1), (84, 1), (87, 1), (92, 1), (94, 4), (92, 2), (89, 2), (87, 4)],
         [(87, 6), (82, 2), (79, 2), (82, 2), (87, 2), (91, 6)],
         [(89, 2), (87, 2), (84, 2), (82, 2), (79, 4), (77, 2), (75, 6)]]
    up = lambda ph, k: [(p + k, d) for p, d in ph]                           # noqa: E731
    if SOLOLAP:                                                              # round 4, build 1: the stair's first lap, four bars a chord; the first four bars again a third up, then the close over E
        S = S[0:4] + [up(ph, 4) for ph in S[0:4]] + [up(S[8], -4), up(S[9], -4), up(S[10], 1), up(S[11], 1)]
        for u in range(3): WALK.append((b + 4 * u, 4, (44, 48, 52)[u], u * PURE3))
    if SOLOE:                                                                # build 2: twelve bars on E, the phrases set in E, low to high
        S = [up(ph, -4) for ph in S[0:4]] + [S[4], S[5], up(S[6], -2), up(S[7], -2), up(S[8], -4), up(S[9], -4), up(S[10], 1), up(S[11], 1)]
        WALK.append((b, 12, 40, 2 * PURE3))
    for i, ph in enumerate(S):
        t = bar(b + i); assert sum(d for _, d in ph) == 20, (i, sum(d for _, d in ph))
        root, c = ((44, 48, 52)[i // 4], (i // 4) * PURE3) if SOLOLAP else ((40, 2 * PURE3) if SOLOE else (SOLO_CH[i], 0.0))
        if i < SOLOTHIN: stroke(b + i, 0, 20, root, 0.84, walls=False, chug=False, keys=SOLOKEYS)
        elif SOLOLAP and BASSUP:
            stroke(b + i, 0, 20, root, 0.84, cents=c, bass=False, pure=ORGPURE)
            for e, (deg, dc) in enumerate(((0, 0.0), (4, PURE3), (7, FIFTH), (12, 0.0))): note("bass", bar(b + i) + 5 * e * S16, 5 * S16 * 0.93, root + deg, 0.9 * 0.84, c + dc)
        elif SOLOE == "riff": pass                                         # the riff carries it (below)
        elif SOLOE:                                                         # over the walls; the bass from the low E: E, G sharp, B, E in fives, 4:5:6:8
            stroke(b + i, 0, 20, root, 0.84, cents=c, bass=False, pure=ORGPURE)
            for e, (deg, dc) in enumerate(((0, 0.0), (4, PURE3), (7, FIFTH), (12, 0.0))): note("bass", bar(b + i) + 5 * e * S16, 5 * S16 * 0.93, root - 12 + deg, 0.9 * 0.84, c + dc)
        elif SOLOLAP: stroke(b + i, 0, 20, root, 0.84, cents=c, pure=ORGPURE)
        else: stroke(b + i, 0, 20, root, 0.84)
        for p, d in ph:
            if SOLOLAP or SOLOE:
                note("lead", t, d * S16 * (0.99 if d < 2 else 0.97), p, 0.84 + 0.02 * (i // 4) + (0.04 if d >= 6 else 0), c)
                if V6CRAFT and SOLOE == "riff" and i >= 8: note("lead2", t, d * S16 * (0.98 if d < 2 else 0.96), p - 5, 0.76 + (0.04 if d >= 6 else 0), c)
            else: note("lead", t, d * S16 * (0.99 if d < 2 else 0.97), p, 0.84 + 0.02 * (i // 4) + (0.04 if d >= 6 else 0))
            t += d * S16
    if V5SOLO and SOLOE == "riff":
        nb_bare = 8 if V8CRAFT else 6
        for i in range(nb_bare):
            stroke(b + i, 0, 20, 52, (0.82 if V19CRAFT else 0.70) + (0.06 if i >= 6 else 0.0), cents=2 * PURE3, walls=False, chug=False, bass=False, pure=ORGPURE)
            if i < 6:
                note("bass", bar(b + i), BAR * 0.99, 40, 0.64 if (V11CRAFT and i < 2) else 0.68, 2 * PURE3)
                if not (V11CRAFT and i < 2):
                    if V11CRAFT and i >= 4:
                        for _e in FIVES: drum("kick", "k", bar(b + i) + _e * S16, 0.64 if _e == 0 else 0.52)
                    else:
                        if not V15CRAFT: drum("kick", "k", bar(b + i), 0.58)
                    for q in (0, 8, 16): drum("ride", "rb" if q == 0 else "rd", bar(b + i) + q * S16, 0.40 if q == 0 else 0.30)
                    if V9CRAFT and i % 2 == 1:
                        if not (V15CRAFT and i < 4): drum("kick", "k", bar(b + i) + 10 * S16, 0.54); drum("snare", "g", bar(b + i) + 12 * S16, 0.48)
                        for q2 in (4, 12): drum("ride", "rb", bar(b + i) + q2 * S16, 0.38)
            else:
                for _e in FIVES:
                    note("bass", bar(b + i) + _e * S16, 5 * S16 * 0.92, 40, 0.78, 2 * PURE3)
                    drum("kick", "k", bar(b + i) + _e * S16, 0.70 if _e == 0 else 0.58)
                for _q in FOURS: drum("ride", "rb" if _q == 0 else "rd", bar(b + i) + _q * S16, 0.48 if _q == 0 else 0.36)
            if V11CRAFT and i < 6:
                if i >= 2:
                    if V15CRAFT:
                        note("mel", bar(b + i), BAR * 0.99, [64, 68, 71] if i % 2 == 0 else [68, 71, 76], 0.48, 2 * PURE3)
                    else:
                        note("mel", bar(b + i), 12 * S16 * 0.97, [64, 68, 71], 0.46, 2 * PURE3)
                        note("mel", bar(b + i) + 12 * S16, 8 * S16 * 0.97, [68, 71, 76], 0.46, 2 * PURE3)
                if i >= 4: toms54(b + i, 1, vel=0.44, prog=True)
            else:
                note("mel", bar(b + i), BAR * 0.99, ([68, 71, 76] if (V9CRAFT and i % 2 == 1) else [64, 68, 71]), 0.46 + (0.04 if i >= 6 else 0.0), 2 * PURE3)
        drum("cym", "c", bar(b), 0.62)
        cells(b + 4, nb_bare - 4, vel=0.38, tr=8, cents=2 * PURE3) if V15CRAFT else cells(b + 2, nb_bare - 2, vel=0.38, tr=8, cents=2 * PURE3) if V13CRAFT else cells(b, nb_bare, vel=0.38, tr=8, cents=2 * PURE3)
        if V8CRAFT:
            toms54(b + 6, 2, vel=0.52, prog=True)
            fill(b + 7, groups=2)
            riff(b + 8, [RIFF_A, RIFF_B], gtrs=("gl",), vel=0.82, tr=8, cents=2 * PURE3, gallop=V16CRAFT)
            cells(b + 8, 2, vel=0.44, tr=8, cents=2 * PURE3)
            riff(b + 10, [RIFF_A, RIFF_B], vel=0.88, tr=8, cents=2 * PURE3, gallop=V16CRAFT)
            toms54(b + 8, 4, vel=0.56, prog=True)
            groove_v(b + 8, 4, ride=True)
            if V16CRAFT:
                for _isb in (10, 11):
                    for _ef in FIVES: drum("hat", "h", bar(b + _isb) + (_ef + 1) * S16, 0.44)
            if V17CRAFT:
                note("cl", bar(b + 10) + 12 * S16, 8 * S16 * 0.95, [68, 76], 0.40, 2 * PURE3); note("cr", bar(b + 11) + 12 * S16, 8 * S16 * 0.95, [71, 76], 0.40, 2 * PURE3)
            if V18CRAFT:
                note("cl", bar(b + 8) + 12 * S16, 8 * S16 * 0.95, [71, 76], 0.40, 2 * PURE3); note("cr", bar(b + 9) + 12 * S16, 8 * S16 * 0.95, [76, 80], 0.40, 2 * PURE3)
                for _efs in FIVES: drum("hat", "h", bar(b + 9) + (_efs + 1) * S16, 0.42)
            if V19CRAFT:
                for _igsb in (9, 11): drum("snare", "g", bar(b + _igsb) + 14 * S16, 0.42)
            fill(b + 11, groups=2)
        else:
            fill(b + 5, groups=2)
            riff(b + 6, [RIFF_A, RIFF_B] * 3, vel=0.86, tr=8, cents=2 * PURE3)
            if V6CRAFT: toms54(b + 6, 6, vel=0.54)
            groove_v(b + 6, 6, ride=True)
            fill(b + 11, groups=2)
    else:
        if SOLOE == "riff": riff(b, [RIFF_A, RIFF_B] * 6, vel=0.84, tr=8, cents=2 * PURE3)     # the riff a pure third above verse 2's: the two riff guitars and the bass
        groove_v(b, 12, ride=True)
        fill(b + 3); fill(b + 7); fill(b + 11, groups=2)


def stair(b, laps=4):
    """THE STAIR: G sharp, C, E, a bar each, round and round; the kit's phrases are four bars: three against four"""
    for k in range(3 * laps):
        root = (44, 48, 52)[k % 3]; hard = k >= 6
        c = k * PURE3 if (STAIRPURE and k) else 0.0                          # v3: k pure thirds up: k x 13.686 cents under the tempered place
        if SOLOLAP or SOLOE: c = (k + 3) * PURE3; WALK.append((b + k, 1, root, c))    # round 4: the stair's bars are chords 3 to 14
        else: STAIRC.append((b + k, c))
        thin = STAIRTHIN and k < 6
        stroke(b + k, 0, 20, root, 0.86 + (0.03 if hard else 0), cents=c, walls=not thin, chug=not thin, pure=(ORGPURE and (SOLOLAP or SOLOE)), gallop=(V15CRAFT and hard))
        tune("lead", bar(b + k), [PH_A], 0.84 + (0.04 if hard else 0), base=56 + 4 * (k % 3) + 12 * ((k // 3) % 2), cents=c)
        if hard: tune("lead2", bar(b + k), [PH_A2], 0.8, base=56 + 4 * (k % 3) + 12 * ((k // 3) % 2), cents=c)
    if STAIRTHIN:                                                            # laps 1-2: the ride counts the fours (its bell on the bar), the kick the fives; the band comes in at lap 3
        drum("cym", "c", bar(b), 0.8)
        if V8CRAFT:
            toms54(b + 3, 3, vel=0.52, prog=True) if V12CRAFT else toms54(b, 6, vel=0.52, prog=True)
            if V10CRAFT:
                if V16CRAFT: cells(b + 3, 3, vel=0.40); cells(b + 9, 3, vel=0.42)
                elif V15CRAFT: cells(b + 3, 9, vel=0.40)
                else: cells(b + 3, 3, vel=0.40)
            for i in range(6):
                if V12CRAFT and i < 3:
                    if not (V15CRAFT and i < 2): drum("kick", "k", bar(b + i), 0.60)
                    for q in (0, 8, 16): drum("ride", "rb" if q == 0 else "rd", bar(b + i) + q * S16, 0.44 if q == 0 else 0.30)
                    _rt = (44, 48, 52)[i]; _cc = (i + 3) * PURE3
                    if V15CRAFT:
                        if not (V17CRAFT and i < 2): note("mel", bar(b + i), BAR * 0.99, [p + 12 for p in TRI[_rt]], 0.46, _cc)
                    else:
                        note("mel", bar(b + i), 12 * S16 * 0.97, [p + 12 for p in TRI[_rt]], 0.40, _cc)
                        note("mel", bar(b + i) + 12 * S16, 8 * S16 * 0.97, [p + 24 for p in TRI[_rt]], 0.38, _cc)
                    continue
                if V14CRAFT and i >= 3:
                    for _es in FIVES: drum("kick", "k", bar(b + i) + _es * S16, 0.78 if _es == 0 else 0.66)
                    for _qs in FOURS: drum("hat", "h", bar(b + i) + _qs * S16, 0.58 if _qs == 0 else 0.44)
                else:
                    drum("kick", "k", bar(b + i), 0.64 if i < 3 else 0.76)
                    for q in (0, 8, 16): drum("ride", "rb" if q == 0 else "rd", bar(b + i) + q * S16, 0.46 if q == 0 else 0.34)
                if V9CRAFT and i % 2 == 1:
                    drum("kick", "k", bar(b + i) + 10 * S16, 0.62); drum("snare", "g", bar(b + i) + 12 * S16, 0.52)
                    for q2 in (4, 12): drum("ride", "rb", bar(b + i) + q2 * S16, 0.42)
        else:
            for i in range(6):
                kv = (0.58 if i < 3 else 0.76) if V4ARR else 0.8
                for q in FOURS: drum("ride", "rb", bar(b + i) + q * S16, 0.5 if q == 0 else 0.4)
                for e in FIVES: drum("kick", "k", bar(b + i) + e * S16, kv if e == 0 else kv * 0.85)
        fill(b + 5, groups=2)
        if V14CRAFT:
            groove_v(b + 6, 3, ride=False); groove_v(b + 9, 3 * laps - 9, ride=True)
            if V16CRAFT:
                for _ist in range(9, 3 * laps):
                    for _ef in FIVES: drum("hat", "h", bar(b + _ist) + (_ef + 1) * S16, 0.44)
            if V17CRAFT:
                note("cl", bar(b + 10) + 12 * S16, 8 * S16 * 0.95, [72, 79], 0.40, 13 * PURE3); note("cr", bar(b + 11) + 12 * S16, 8 * S16 * 0.95, [76, 83], 0.40, 14 * PURE3)
            if V18CRAFT:
                note("cr", bar(b + 5) + 12 * S16, 8 * S16 * 0.95, [76, 80], 0.38, 8 * PURE3)
                note("cl", bar(b + 7) + 12 * S16, 8 * S16 * 0.95, [72, 79], 0.40, 10 * PURE3); note("cr", bar(b + 8) + 12 * S16, 8 * S16 * 0.95, [76, 83], 0.40, 11 * PURE3)
                for _efst in FIVES: drum("hat", "h", bar(b + 8) + (_efst + 1) * S16, 0.42)
            if V19CRAFT:
                for _istq in (6, 7, 8, 10, 11):
                    for _qfst in FOURS: drum("hat", "h", bar(b + _istq) + (_qfst + 1) * S16, 0.52)
                for _efstp in FIVES: drum("hat", "h", bar(b + 11) + (_efstp + 2) * S16, 0.40)
        else:
            groove_v(b + 6, 3 * laps - 6, ride=True)
    else: groove_v(b, 3 * laps, ride=True)
    for i in range(6, 3 * laps):
        for e in range(20):
            if e not in FIVES and e not in (4, 12): drum("kick", "k", bar(b + i) + e * S16, 0.58)
    for i in ((7,) if STAIRTHIN else (3, 7)): fill(b + i)
    fill(b + 11, groups=2)


def compose():
    sec = 0

    def section(name, bars):
        nonlocal sec
        SECT[name] = (sec, bars); sec += bars
        return SECT[name][0]

    # ---- inside: the C alone; the G sharp under it; the hook, sung -------------------------------------------------
    b = section("inside", 12)
    for i in range(10):
        v = 0.5 if i < 8 else 0.4
        for q in FOURS: note("cl", bar(b + i) + q * S16, S16 * 3.6, 60, v + (0.1 if q == 0 else 0), PURE3)
        if 2 <= i < 8:
            for e in FIVES: note("cr", bar(b + i) + e * S16, S16 * 4.5, 72, 0.42 + (0.1 if e == 0 else 0), PURE3)
    hold(b + 4, 4, 10, vel=0.6)                                              # the tenth harmonic: the C, two octaves up
    for i in range(4, 12):
        if V < 3 or i >= 6: note("bass", bar(b + i), BAR * 0.99, 32, 0.5 + 0.02 * (i - 4))        # v2: the bass waits for the kick, two bars on
        if i >= 6:
            for e in FIVES: drum("kick", "k", bar(b + i) + e * S16, 0.55 + 0.04 * (i - 6))
    sing("inside", b + 8, HOOK)
    toms54(b + 8, 4, vel=0.5)
    fill(b + 11, groups=2)
    # ---- the riff --------------------------------------------------------------------------------------------------
    b = section("riff", 8)
    if V6CRAFT:
        riff(b, [RIFF_A, RIFF_B], gtrs=("gl",), vel=0.78, prog2=V11CRAFT); ((cells(b, 1, vel=0.44, five=None), cells(b + 1, 1, vel=0.44)) if V16CRAFT else cells(b, 2, vel=0.44)); toms54(b, 2, vel=0.52); drum("cym", "c", bar(b), 0.78)
        for i in range(2):
            for e in FIVES: drum("kick", "k", bar(b + i) + e * S16, 0.70 if e == 0 else 0.56)
            for q in FOURS: drum("ride", "rb" if q == 0 else "rd", bar(b + i) + q * S16, 0.46 if q == 0 else 0.34)
        if V18CRAFT: stroke(b + 1, 12, 8, GS, 0.64 if V19CRAFT else 0.44, walls=False, chug=False, bass=False, pure=ORGPURE)
        fill(b + 1)
        if V10CRAFT:
            riff(b + 2, [RIFF_A, RIFF_B], vel=0.72 if V11CRAFT else 0.84, prog2=V11CRAFT, gallop=V15CRAFT)
            if V19CRAFT:
                _t17 = bar(b + 4)
                riff(b + 4, [RIFF_A], bass=True, vel=0.56, tr=-2, prog2=V11CRAFT, gallop=V15CRAFT)
                drum("cym", "c", _t17, 0.92); drum("kick", "k", _t17, 0.90); drum("snare", "s", _t17 + 12 * S16, 0.90)
                for _q17 in FOURS: drum("ride", "rb" if _q17 == 0 else "rd", _t17 + _q17 * S16, 0.48 if _q17 == 0 else 0.34)
                drum("toms", "t2", _t17 + 17 * S16, 0.66); drum("toms", "ft", _t17 + 18 * S16, 0.72); drum("toms", "ft2", _t17 + 19 * S16, 0.78)
                riff(b + 5, [RIFF_B], vel=0.86, tr=-2, prog2=V11CRAFT, gallop=V15CRAFT)
            else:
                riff(b + 4, [RIFF_A, RIFF_B], vel=0.86, tr=-2, prog2=V11CRAFT, gallop=V15CRAFT)
            riff(b + 6, [RIFF_A, RIFF_B], vel=0.86, prog2=V11CRAFT, gallop=V15CRAFT)
            for _i, _rt in enumerate((40, 42, 44, 39)):
                note("mel", bar(b + 4 + _i), BAR * 0.99, [_rt + 12, _rt + 16, _rt + 19], 0.44)
            ((cells(b + 4, 2, vel=0.46, five=None, tr=-4), cells(b + 6, 2, vel=0.46, tr=-4)) if V16CRAFT else cells(b + 4, 4, vel=0.46, tr=-4) if V15CRAFT else cells(b + 4, 2, vel=0.46, tr=-4)); toms54(b + 6, 2, vel=0.52, prog=True)
            if V16CRAFT:
                for _ir1 in (6, 7):
                    for _ef in FIVES: drum("hat", "h", bar(b + _ir1) + (_ef + 1) * S16, 0.44)
            if V17CRAFT:
                note("cl", bar(b + 5) + 12 * S16, 8 * S16 * 0.95, [63, 68], 0.40); note("cr", bar(b + 5) + 12 * S16, 8 * S16 * 0.95, [64, 71], 0.36, PURE3)
            if V18CRAFT:
                note("cl", bar(b + 2) + 12 * S16, 8 * S16 * 0.95, [68, 75], 0.40); note("cl", bar(b + 3) + 12 * S16, 8 * S16 * 0.95, [72, 75], 0.40, PURE3)
                stroke(b + 6, 12, 8, 48, 0.66 if V19CRAFT else 0.46, walls=False, chug=False, bass=False, cents=PURE3, pure=ORGPURE)
                stroke(b + 7, 12, 8, 52, 0.68 if V19CRAFT else 0.48, walls=False, chug=False, bass=False, cents=2 * PURE3, pure=ORGPURE)
                note("cr", bar(b + 7) + 12 * S16, 8 * S16 * 0.95, [80, 84], 0.42, PURE3)
                for _efr1 in FIVES: drum("hat", "h", bar(b + 5) + (_efr1 + 1) * S16, 0.42)
            if V14CRAFT:
                for _ir in range(2):
                    _tr = bar(b + 2 + _ir)
                    if _ir == 0: drum("cym", "c", _tr, 0.82)
                    for _e in range(0, 20, 2): drum("hat", "h", _tr + _e * S16, 0.62 if _e in FOURS else 0.42)
                    for _e in FIVES: drum("kick", "k", _tr + _e * S16, 0.88 if _e == 0 else 0.78)
                    for _es in (4, 12): drum("snare", "s", _tr + _es * S16, 0.88)
                    drum("snare", "g", _tr + 18 * S16, 0.38)
                (groove_v(b + 5, 3) if V19CRAFT else groove_v(b + 4, 4)); fill(b + 3); fill(b + 7, groups=2)
                if V19CRAFT:
                    for _igr1 in (5, 7): drum("snare", "g", bar(b + _igr1) + 14 * S16, 0.42)
                    for _ir1x in (2, 3):
                        for _efr1x in FIVES: drum("hat", "h", bar(b + _ir1x) + (_efr1x + 1) * S16, 0.46)
                    for _ir1q in (3, 5, 6, 7):
                        for _qfr1 in FOURS: drum("hat", "h", bar(b + _ir1q) + (_qfr1 + 1) * S16, 0.52)
                    for _ir1p in (6, 7):
                        for _efr1p in FIVES: drum("hat", "h", bar(b + _ir1p) + (_efr1p + 2) * S16, 0.50)
            else:
                groove_v(b + 2, 6); fill(b + 3); fill(b + 7, groups=2)
        else:
            riff(b + 2, [RIFF_A, RIFF_B] * 3, vel=0.84); groove_v(b + 2, 6); fill(b + 3); fill(b + 7, groups=2)
    else:
        riff(b, [RIFF_A, RIFF_B] * 4, vel=0.82); groove_v(b, 8); fill(b + 3); fill(b + 7, groups=2)
    # ---- verse 1, chorus 1 -----------------------------------------------------------------------------------------
    b = section("verse1", 16)
    verse(b, ("lead", "lead"))
    b = section("chorus1", 8)
    chords(b, 8, pure=(ORGPURE and R >= 5)); melody(b, END1); melody(b + 4, END2); fill(b + 3); fill(b + 7, groups=2)
    # ---- the riff, verse 2, chorus 2 -------------------------------------------------------------------------------
    b = section("riff2", 4)
    if V4ARR:
        # v4: polyrhythmic 5:4 tom + rising bass + mellotron bridge from G# into verse 2's C (no verbatim riff1 clone)
        toms54(b + 2, 2, vel=0.72) if V14CRAFT else toms54(b, 4, vel=0.72)
        for i, rt in enumerate((32, 34, 35, 36)):
            c0 = PURE3 if rt == 36 else 0.0
            for e in FIVES:
                note("bass", bar(b + i) + e * S16, 5 * S16 * 0.92, rt + (7 if (V10CRAFT and e == 15) else 0), 0.84 + 0.03 * i, c0 + (FIFTH if (V10CRAFT and e == 15) else 0.0))
                drum("kick", "k", bar(b + i) + e * S16, 0.72 + 0.04 * i)
            if not (V13CRAFT and i < 2):
                for e in FOURS: drum("hat", "h", bar(b + i) + e * S16, 0.52 + 0.03 * i)
            note("mel", bar(b + i), BAR * 0.99, [56, 60, 63] if i < 2 else [55, 60, 64], 0.52 + 0.04 * i, c0)
            if V16CRAFT and (i < 3 if V19CRAFT else i < 2): stroke(b + i, 0, 20, 44, 0.68 if V19CRAFT else 0.38, walls=False, chug=False, bass=False, pure=ORGPURE)
            if V17CRAFT and i < 2: note("cl" if i == 0 else "cr", bar(b + i) + 12 * S16, 8 * S16 * 0.95, [63, 68] if i == 0 else [65, 70], 0.38)
        cells(b + 2, 2, vel=0.44, tr=4, cents=PURE3)
        if V18CRAFT:
            stroke(b + 3, 12, 8, 48, 0.68 if V19CRAFT else 0.44, walls=False, chug=False, bass=False, cents=PURE3, pure=ORGPURE)
            note("cr", bar(b + 3) + 12 * S16, 8 * S16 * 0.95, [72, 76], 0.40, PURE3)
        fill(b + 3, groups=2)
    else:
        riff(b, [RIFF_A, RIFF_B] * 2, vel=0.84); groove_v(b, 4); fill(b + 3)
    b = section("verse2", 16)
    if VERSE2C: verse(b, ("bass", "lead"), tr=4, cents=PURE3, liftc=(2 * PURE3, 0.0))
    else: verse(b, ("bass", "lead"))
    b = section("chorus2", 8)
    if V4ARR:
        chords(b, 8 if V10CRAFT else 6, walls=False, chug=False, bass=not V10CRAFT, pure=ORGPURE, drums=False)
        if not V10CRAFT: chords(b + 6, 2, walls=True, chug=False, pure=ORGPURE, drums=False)
        drum("cym", "c", bar(b), 0.78); drum("cym", "c", bar(b + 4), 0.84)
        if V10CRAFT:
            for i in range(8):
                _rt = (44, 48, 52, 44)[i % 4]; _cc = (0.0, PURE3, 2 * PURE3, 0.0)[i % 4]
                note("bass", bar(b + i), BAR * 0.99, _rt - 12, 0.62, _cc)
                if V11CRAFT and i >= 4:
                    note("mel", bar(b + i) + 12 * S16, 8 * S16 * 0.96, [p + 12 for p in TRI[_rt]], 0.42, _cc)
            (cells(b + 6, 2, vel=0.48, five="cr") if V14CRAFT else cells(b + 4, 4, vel=0.48, five="cr")) if V12CRAFT else cells(b, 8, vel=0.48, five="cr"); toms54(b + 6, 2, vel=0.44, prog=True)
            for i in range(8):
                if not V12CRAFT or i >= 4:
                    drum("kick", "k", bar(b + i), 0.58 if i < 6 else 0.64)
                    for e in FOURS: drum("ride", "rb", bar(b + i) + e * S16, 0.40 if e == 0 else 0.28)
        else:
            toms54(b, 8, vel=0.68, prog=True)
            for i in range(8):
                for e in FIVES: drum("kick", "k", bar(b + i) + e * S16, (0.72 if i < 6 else 0.84) if e == 0 else (0.60 if i < 6 else 0.72))
                for e in FOURS: drum("ride", "rb", bar(b + i) + e * S16, (0.48 if i < 6 else 0.58) if e == 0 else 0.38)
                if V9CRAFT and i % 2 == 1:
                    drum("snare", "s", bar(b + i) + 12 * S16, 0.78); drum("toms", "t1", bar(b + i) + 17 * S16, 0.56); drum("toms", "t2", bar(b + i) + 19 * S16, 0.58)
    else:
        chords(b, 8)
    melody(b, END1, second=True); melody(b + 4, END2, second=True); fill(b + 3)
    drum("snare", "s", bar(b + 7) + 19 * S16, 0.95)
    # ---- the middle ------------------------------------------------------------------------------------------------
    b = section("middle", 24)
    drum("cym", "c", bar(b), 0.7)
    sing("middle 1", b, HOOK); sing("middle 2", b + 4, HOOK); sing("middle 3, with the lead", b + 8, HOOK, vel=0.86)
    toms54(b, 12, vel=0.52)
    for i in range(12): note("bass", bar(b + i), BAR * 0.99, 32, 0.5)
    tune("lead", bar(b + 8), HOOK, 0.72, harmonic=True)
    for i in range(8, 12):
        note("mel", bar(b + i), BAR * 0.99, [56, 63], 0.42)
        for e in FIVES: drum("kick", "k", bar(b + i) + e * S16, 0.6 + 0.03 * (i - 8))
        if V >= 2:
            for e in FOURS: drum("hat", "h", bar(b + i) + e * S16, 0.45)
    (cells(b + 18, 2, vel=0.46) if V15CRAFT else cells(b + 14, 6, vel=0.46) if V13CRAFT else cells(b + 12, 8, vel=0.46))
    tune("bass", bar(b + 12), HOOK * 2, 0.88, base=44)
    for i, root in enumerate((44, 44, 48, 48, 52, 52, 44, 39)):
        if V11CRAFT and not (V15CRAFT and i < 4):
            note("mel", bar(b + 12 + i), 12 * S16 * 0.97, list(TRI[root]), 0.45)
            note("mel", bar(b + 12 + i) + 12 * S16, 8 * S16 * 0.97, [p + 12 for p in TRI[root]], 0.44)
        elif not (V16CRAFT and i < 2):
            note("mel", bar(b + 12 + i), BAR * 0.99, list(TRI[root]), 0.45)
        if V7CRAFT:
            stroke(b + 12 + i, 0, 20, root, 0.78 if V19CRAFT else 0.56, walls=False, chug=False, bass=False, pure=ORGPURE)
    if V7CRAFT: toms54(b + 18, 2, vel=0.46, prog=True) if V15CRAFT else toms54(b + 16, 4, vel=0.46, prog=True) if V13CRAFT else toms54(b + 12, 8, vel=0.46, prog=True)
    if V17CRAFT: note("cl", bar(b + 18) + 12 * S16, 8 * S16 * 0.95, [68, 75], 0.40); note("cr", bar(b + 19) + 12 * S16, 8 * S16 * 0.95, [63, 70], 0.40)
    if V18CRAFT: note("cl", bar(b + 14) + 12 * S16, 8 * S16 * 0.95, [72, 76], 0.38, PURE3); note("cl", bar(b + 15) + 12 * S16, 8 * S16 * 0.95, [67, 72], 0.38, PURE3)
    for i in range(12, 20):
        if not (V14CRAFT and i < 14):
            for e in FOURS: drum("ride" if (V9CRAFT and i % 2 == 1) else "hat", "rb" if (V9CRAFT and i % 2 == 1) else "h", bar(b + i) + e * S16, 0.5)
        for e in ((0,) if ((V15CRAFT and i < 18) or (V14CRAFT and i < 16)) else FIVES): drum("kick", "k", bar(b + i) + e * S16, 0.62)
        if V9CRAFT and i % 2 == 1 and not (V14CRAFT and i < 16):
            drum("snare", "g", bar(b + i) + 12 * S16, 0.58); drum("kick", "k", bar(b + i) + 14 * S16, 0.58)
    if V10CRAFT:
        for i, root in enumerate((48, 48, 52, 52)):
            cc = PURE3 if root == 48 else 2 * PURE3
            stroke(b + 20 + i, 0, 20, root, (0.80 if V19CRAFT else 0.70) + 0.03 * i, walls=False, chug=False, bass=False, keys="org", cents=cc, pure=ORGPURE)
            note("bass", bar(b + 20 + i), BAR * 0.99, root - 12, 0.68, cc)
            if not (V16CRAFT and i < 2): note("mel", bar(b + 20 + i), BAR * 0.99, list(TRI[root]), 0.46, cc)
            if not V11CRAFT:
                drum("kick", "k", bar(b + 20 + i), 0.60 + 0.04 * i)
                for q in FOURS: drum("ride", "rb" if q == 0 else "rd", bar(b + 20 + i) + q * S16, 0.42 if q == 0 else 0.30)
            else:
                for q in ((0, 12) if i % 2 == 0 else (8, 16)): drum("ride", "rb" if q == 0 else "rd", bar(b + 20 + i) + q * S16, 0.36)
        if V12CRAFT:
            (None if V15CRAFT else cells(b + 22, 2, vel=0.38, five="cr", tr=8, cents=2 * PURE3))
            if V17CRAFT: note("cl", bar(b + 23) + 12 * S16, 8 * S16 * 0.95, [68, 76], 0.40, 2 * PURE3); note("cr", bar(b + 23) + 12 * S16, 8 * S16 * 0.95, [71, 76], 0.38, 2 * PURE3)
        elif not V11CRAFT:
            cells(b + 20, 4, vel=0.46, five="cr", tr=4, cents=PURE3); toms54(b + 20, 4, vel=0.52, prog=True)
    else:
        for i, root in enumerate((48, 48, 52, 52)):
            stroke(b + 20 + i, 0, 20, root, 0.76 + 0.03 * i, chug=False, keys=("org" if V6CRAFT else None), cents=((PURE3 if root == 48 else 2 * PURE3) if V6CRAFT else 0.0), pure=(ORGPURE if V6CRAFT else False))
            if V6CRAFT: toms54(b + 20 + i, 1, vel=0.52)
            for e in FIVES: drum("kick", "k", bar(b + 20 + i) + e * S16, 0.7 + 0.05 * i)
            if i >= 2:
                for e in range(0, 20, 2): drum("snare", "s" if e % 4 == 0 else "g", bar(b + 20 + i) + e * S16, 0.45 + 0.02 * e + 0.1 * (i - 2))
    fill(b + 23, groups=2)
    # ---- a solo, the stair, chorus 3 -------------------------------------------------------------------------------
    b = section("solo", 12)
    solo(b)
    b = section("stair", 12)
    stair(b)
    b = section("chorus3", 8)
    if V10CRAFT:
        if V19CRAFT:
            chords(b, 2, vel=0.88, walls=False, chug=False, pure=(ORGPURE and R >= 5), drums=False)
            drum("cym", "c", bar(b), 0.78); drum("ride", "rb", bar(b) + 12 * S16, 0.42)
            cells(b, 1, vel=0.22, five="cr"); groove_c(b + 1, 1); cells(b + 1, 1, vel=0.48, five="cr"); toms54(b + 1, 1, vel=0.56, prog=True)
        else:
            chords(b, 2, vel=0.88, walls=False, chug=False, pure=(ORGPURE and R >= 5)); cells(b, 2, vel=0.48, five="cr"); (toms54(b + 1, 1, vel=0.56, prog=True) if V13CRAFT else toms54(b, 2, vel=0.56, prog=True))
        if V14CRAFT:
            chords(b + 2, 2, vel=0.90, roll=True, prog=True, breath=V11CRAFT, pure=(ORGPURE and R >= 5), gallop=V15CRAFT)
            if V15CRAFT: cells(b + 2, 2, vel=0.40, five="cr")
            for _ic in range(2):
                for _ec in range(0, 20, 2): drum("hat", "h", bar(b + 2 + _ic) + _ec * S16, 0.60 if _ec in FOURS else 0.44)
            chords(b + 4, 4, vel=0.92, roll=True, prog=True, breath=V11CRAFT, pure=(ORGPURE and R >= 5), gallop=V15CRAFT)
            for _ic2 in range(4):
                drum("snare", "s", bar(b + 4 + _ic2) + 4 * S16, 0.86)
                for _ec2 in range(0, 20, 2): drum("hat", "h", bar(b + 4 + _ic2) + _ec2 * S16, 0.56 if _ec2 in FOURS else 0.42)
            if V15CRAFT:
                toms54(b + 4, 4, vel=0.46, prog=True); cells(b + 4, 4, vel=0.42, five="cr")
            if V16CRAFT:
                for _ic3 in range(4, 8):
                    for _ef in FIVES: drum("hat", "h", bar(b + _ic3) + (_ef + 1) * S16, 0.44)
            if V17CRAFT:
                note("cl", bar(b + 6) + 12 * S16, 8 * S16 * 0.95, [68, 75], 0.40); note("cr", bar(b + 7) + 12 * S16, 8 * S16 * 0.95, [72, 79], 0.40, PURE3)
            if V18CRAFT:
                note("cl", bar(b + 2) + 12 * S16, 8 * S16 * 0.95, [76, 83], 0.40, 2 * PURE3); note("cr", bar(b + 3) + 12 * S16, 8 * S16 * 0.95, [75, 80], 0.42)
                for _ic3x in (2, 3):
                    for _efc3 in FIVES: drum("hat", "h", bar(b + _ic3x) + (_efc3 + 1) * S16, 0.42)
                note("cl", bar(b + 4) + 12 * S16, 8 * S16 * 0.95, [68, 75], 0.40); note("cr", bar(b + 5) + 12 * S16, 8 * S16 * 0.95, [72, 76], 0.40, PURE3)
            if V19CRAFT:
                for _igc3 in (3, 5, 7): drum("snare", "g", bar(b + _igc3) + 14 * S16, 0.42)
                for _ic3q in (2, 4, 5, 6, 7):
                    for _qfc3 in FOURS: drum("hat", "h", bar(b + _ic3q) + (_qfc3 + 1) * S16, 0.52)
                for _ic3p in (4, 6):
                    for _efc3p in FIVES: drum("hat", "h", bar(b + _ic3p) + (_efc3p + 2) * S16, 0.50)
        else:
            chords(b + 2, 6, vel=0.92, roll=True, prog=True, breath=V11CRAFT, pure=(ORGPURE and R >= 5))
    else:
        chords(b, 8, vel=0.9, roll=True, prog=True, pure=(ORGPURE and R >= 5))
    melody(b, END1, second=True); melody(b + 4, END2, vel=0.9, second=True, counter54=V5C3); fill(b + 3); fill(b + 7, groups=2)
    # ---- the end ---------------------------------------------------------------------------------------------------
    b = section("end", 12)
    riff(b, [RIFF_A, RIFF_B], vel=0.88, prog2=V11CRAFT, gallop=V15CRAFT); groove_v(b, 2)
    if V15CRAFT: cells(b, 2, vel=0.40, five="cr")
    if V16CRAFT:
        for _ie0 in ((0, 1) if V19CRAFT else (1,)):
            for _ef in FIVES: drum("hat", "h", bar(b + _ie0) + (_ef + 1) * S16, 0.44)
        if V19CRAFT:
            for _ieq in (0, 1):
                for _qfe in FOURS: drum("hat", "h", bar(b + _ieq) + (_qfe + 1) * S16, 0.52)
            for _efep in FIVES: drum("hat", "h", bar(b) + (_efep + 2) * S16, 0.44)
    if V7CRAFT:
        for _i in range(2): stroke(b + _i, 0, 20, GS, 0.90 if V19CRAFT else 0.84, walls=False, chug=False, bass=False, pure=ORGPURE)
        toms54(b, 2, vel=0.60)
        note("lead", bar(b), 12 * S16 * 0.97, 80, 0.88); note("lead", bar(b) + 12 * S16, 8 * S16 * 0.97, 87, 0.90)
        note("lead", bar(b + 1), 10 * S16 * 0.97, 84, 0.88, PURE3); note("lead", bar(b + 1) + 10 * S16, 10 * S16 * 0.97, 87, 0.92)
        note("lead2", bar(b), 12 * S16 * 0.97, 72, 0.82, PURE3); note("lead2", bar(b) + 12 * S16, 8 * S16 * 0.97, 80, 0.84)
        note("lead2", bar(b + 1), 10 * S16 * 0.97, 75, 0.82); note("lead2", bar(b + 1) + 10 * S16, 10 * S16 * 0.97, 80, 0.86)
        if V18CRAFT:
            note("cl", bar(b) + 12 * S16, 8 * S16 * 0.95, [75, 80], 0.42); note("cr", bar(b + 1) + 12 * S16, 8 * S16 * 0.95, [72, 79], 0.44, PURE3)
    drum("cym", "c", bar(b + 2), 1.0); drum("kick", "k", bar(b + 2), 0.95)
    for w in ("wl", "wr"): note(w, bar(b + 2), BAR * 2 * 0.99, [GS, GS + 7, GS + 12], 0.9)
    note("bass", bar(b + 2), BAR * 2 * 0.99, 32, 0.85)
    sing("the end", b + 4, HOOK, vel=0.78)
    for i in range(4, 10): note("bass", bar(b + i), BAR * 0.99, 32, 0.5 - 0.03 * (i - 4))
    toms54(b + 4, 2, vel=0.42)
    hold(b + 8, 2, 10, vel=0.55)
    for i in range(8, 12):
        v = 0.5 - 0.04 * (i - 8)
        for q in FOURS: note("cl", bar(b + i) + q * S16, S16 * 3.6, 60, v + (0.1 if q == 0 else 0), PURE3)
        if i < 11:
            for e in FIVES: note("cr", bar(b + i) + e * S16, S16 * 4.5, 72, v * 0.85 + (0.1 if e == 0 else 0), PURE3)
    return sec


KIT = "ct-kit-common-time kit.k.pitch=C2 kit.t1.pitch=G#3 kit.t2.pitch=D#3 kit.t3.pitch=C3 kit.ft.pitch=G#2 kit.ft2.pitch=D#2"
RIG = "m8-mark synth.filters.0.cutoff.mod.0.amount=-2 synth.layers.0.thump.mod.0.amount=0.2" + os.environ.get("C12T5_RIGSTR", "")
RIGEQ = json.loads(os.environ.get("C12T5_RIGEQ", '["peak cutoff=160 q=0.7 gain=7dB", "peak cutoff=250 q=2 gain=5dB", "peak cutoff=450 q=0.8 gain=-6dB", "peak cutoff=800 q=1 gain=-3dB", "peak cutoff=4500 q=0.8 gain=-5dB"]'))   # on each riff guitar (v1: ["peak cutoff=380 q=0.8 gain=-4dB"])
WALLSTR = os.environ.get("C12T5_WALLSTR", "")                           # the walls' amp, as overrides of the patch
WALLEQ = json.loads(os.environ.get("C12T5_WALLEQ", '["peak cutoff=850 q=0.6 gain=-12dB", "peak cutoff=160 q=0.7 gain=9dB", "peak cutoff=3000 q=1 gain=5dB", "peak cutoff=520 q=2 gain=-4dB", "highshelf cutoff=6000 gain=-2dB"]'))   # on each wall (v1: [])
G = {k: v for k, v in (x.split("=") for x in os.environ.get(
    "C12T5_GAINS", ("gl=-4.0 gr=-4.0 wl=-1.0 wr=-1.0 sl=9.0 sr=9.0 bass=-0.3 kick=6 snare=11.75 cym=-6 toms=8 hat=12 ride=6 lead=-7 lead2=-10 cl=2 cr=2 mel=-14 org=" + ("-17.0" if LEADREV else "-15.0")) if V4EQ else
                   ("gl=-5.7 gr=-5.7 wl=-2.2 wr=-2.2 sl=8.5 sr=8.5 bass=-2 kick=6 snare=11.75 cym=-6 toms=8 hat=12 ride=6 lead=-7 lead2=-10 cl=2 cr=2 mel=-14 org=-17")).split())}
SINGFX = json.loads(os.environ.get("C12T5_SINGFX", "[[30.0, 24], [30.0, 12]]"))      # the singing filter's stages: (q, dB of peak), in series
SINGERS = os.environ.get("C12T5_SINGERS", "sl").split(",")              # the singing guitar (build 1 had two: sl,sr)
SINGPOST = json.loads(os.environ.get("C12T5_SINGPOST", '[{"type": "compressor", "threshold": "-30dB", "ratio": 8.0, "attack": "3ms", "release": "60ms"}, {"type": "eq", "bands": ["peak cutoff=730 q=2.5 gain=-2.8dB", "peak cutoff=521 q=3 gain=-1.8dB", "peak cutoff=600 q=3.5 gain=2.4dB"]}]' if V4EQ else '[{"type": "compressor", "threshold": "-30dB", "ratio": 8.0, "attack": "3ms", "release": "60ms"}]'))               # effects after the singing filter
SINGHALL = os.environ.get("C12T5_SINGHALL", "-16dB")
CYMSHELF = os.environ.get("C12T5_CYMSHELF", "6.0" if V5C3 else ("5.5" if V4EQ else "0"))                        # the cymbals', hat's and ride's shelf at 9 kHz, dB (build 1: -2)
SLEV = os.environ.get("C12T5_SLEV", "1") == "1"                         # the singing guitar's own level lane (build 3)
DRUMSHELF = os.environ.get("C12T5_DRUMSHELF", "5.5" if V4EQ else "2")                      # the kit's bus above 9 kHz, dB (v1: -2): the kit is all of the mix above 6 kHz
SLEVPTS = json.loads(os.environ.get("C12T5_SLEVPTS", "[[0,-14],[4,-14],[6,-1.5],[8,0]]"))   # (bar, dB); v1: [[0,-14],[4,-14],[8,0]]
V = int(os.environ.get("C12T5_V", "3"))                                 # the notes of build 1 or of build 2
# v3: the pin's own mend for a plucked string that sounds over its written pitch (the pluck layer's tune_sounding; chirp-eco, 29 Nov), in the song's file, on the eight
# plucked parts that play notes; the leads' bite at the pick (15 cents to 5) and chance (5 to 1) narrowed, their vibrato as the patch has it. The singing guitar is left.
TS = " synth.layers.0.tune_sounding=true" if (R >= 3 and os.environ.get("C12T5_TS", "1") == "1") else ""
LEAD = os.environ.get("C12T5_LEAD", "fs-lead" + TS + (" synth.pitch.mod.0.amount=0.05 synth.pitch.mod.1.amount=0.01" if R >= 3 else "") + (" fx.6.mix=0" if LEADREV else ""))
SINGSTR = os.environ.get("C12T5_SINGSTR", "")                           # the singing guitars' string, as overrides of the patch
# the song's level by bar (0-indexed), dB, on the master ahead of its limiter
DYN = json.loads(os.environ.get("C12T5_DYN", ("[[0,0.4],[4,0.4],[6,-10.7],[8,-12.2],[11.9,-12.2],[12,0],[44,0],[44.01,-4.2],[47.9,-4.2],[48,0],[64,0],[64.01,-4.7],[69.9,-4.7],[70,-2.7],[71.9,-2.7],[72,-12.2],[84,-12.2],[84.01,-9.2],[92,-9.2],[95,-2.7],[96,-8.7],[101.6,-8.7],[102,0],[108,0],[108.01,-7.2],[113.9,-7.2],[114,0],[130,0],[132,-4.7],[132.01,-12.2],[136,-12.2],[138,-9.7],[140,-11.7]]" if V5SOLO else ("[[0,1.6],[4,1.6],[6,-9.5],[8,-11.0],[11.9,-11.0],[12,0],[44,0],[44.01,-3.0],[47.9,-3.0],[48,0],[64,0],[64.01,-3.5],[69.9,-3.5],[70,-1.5],[71.9,-1.5],[72,-11.0],[84,-11.0],[84.01,-8.0],[92,-8.0],[95,-1.5],[96,0],[108,0],[108.01,-6.0],[113.9,-6.0],[114,0],[130,0],[132,-3.5],[132.01,-11.0],[136,-11.0],[138,-8.5],[140,-10.5]]" if V4ARR else "[[0,3],[4,3],[6,-8],[8,-9.5],[11.9,-9.5],[12,0],[72,0],[72.01,-9.5],[84,-9.5],[84.01,-6.5],[92,-6.5],[95,-1],[96,0],[130,0],[132,-3],[132.01,-9.5],[136,-9.5],[138,-7],[140,-9]]"))))
# round 4's level build: the master's lane over bars 137 to 140 half a dB down (the bare stair lowers the song's loudness and the make-up raised the C's dying end
# 0.6 and 0.7 dB over v2's: the seam into Round is as v2's)
ENDTRIM = float(os.environ.get("C12T5_ENDTRIM", "-0.5")) if R >= 4 else 0.0
if V6CRAFT and "C12T5_DYN" not in os.environ:
    DYN = [[b, round(v + ((1.4 if V8CLR else (1.3 if V7CLR else 0.5)) if b <= 4 else ((2.4 if V8CLR else (1.8 if V7CLR else 0.7)) if b >= 138 else 0.0)), 2)] for b, v in DYN if b != 12]
    DYN = [[b, ((-6.0 if V8CRAFT else -1.2) if b == 102 else ((-10.5 if V8CRAFT else v) if b in (108.01, 113.9) else v))] for b, v in DYN]
    DYN = sorted(DYN + [[12, -4.5], [13.8, -4.5], [14, 0], [107.8, -2.8 if V8CRAFT else -1.2]] + ([[19.9, 0], [20, -4.5], [23.8, -4.5], [24, 0]] if V7CRAFT else []) + ([[48.01, -3.2], [51.8, -3.2], [52, 0], [103.8, -6.0], [104, -3.5], [105.8, -3.5], [106, -2.8]] if V8CRAFT else []))
    if V9CRAFT:
        DYN = [[b, round((-10.5 if b in (96, 101.6) else (-7.8 if b in (102, 103.8) else (v + 0.7 if (b <= 4 or b >= 138) else v))), 2)] for b, v in DYN]
    if V10CRAFT:
        _ov = ({6: -13.8, 8: -15.6, 11.9: -15.6, 12: (-7.8 if V17CRAFT else -6.6), 13.8: (-7.8 if V17CRAFT else -6.6), 20: (-12.2 if V17CRAFT else -13.0 if V14CRAFT else -12.4), 23.8: (-12.2 if V17CRAFT else -13.0 if V14CRAFT else -12.4), 44.01: -6.4, 47.9: -6.4, 48.01: (-17.2 if V12CRAFT else -13.2), 51.8: (-17.2 if V12CRAFT else -13.2), 64.01: (-14.6 if V12CRAFT else -12.6), 69.9: (-14.6 if V12CRAFT else -12.6), 70: (-12.0 if V12CRAFT else -11.0), 71.9: (-12.0 if V12CRAFT else -11.0), 72: -16.2, 84: -16.2, 84.01: (-17.4 if V17CRAFT else -16.8 if V12CRAFT else -14.0), 92: (-17.4 if V17CRAFT else -16.8 if V12CRAFT else -14.0), 96: (-16.4 if V12CRAFT else -15.2), 101.6: (-16.4 if V12CRAFT else -15.2), 102: -9.8, 103.8: -9.8, 104: -6.4, 105.8: -6.4, 108.01: (-16.3 if V14CRAFT else -15.8 if V12CRAFT else -15.2), 132.01: -15.4, 136: -15.4} if V11CRAFT else {6: -12.8, 8: -14.8, 11.9: -14.8, 12: -6.2, 13.8: -6.2, 20: -11.4, 23.8: -11.4, 48.01: -9.4, 51.8: -9.4, 64.01: -11.4, 69.9: -11.4, 70: -10.0, 71.9: -10.0, 72: -15.4, 84: -15.4, 84.01: -13.0, 92: -13.0, 96: -14.0, 101.6: -14.0, 102: -9.2, 103.8: -9.2, 108.01: -14.4, 132.01: -14.6, 136: -14.6})
        if V15CRAFT:
            for _kb in (6, 8, 11.9, 48.01, 51.8, 64.01, 69.9, 70, 71.9, 72, 84, 84.01, 92, 96, 101.6, 108.01, 132.01, 136):
                _ov[_kb] = round(_ov[_kb] - (4.2 if (V16CRAFT and _kb in (64.01, 69.9, 108.01)) else 3.0), 2)
        DYN = [[b, round(_ov[b] if b in _ov else (v - (10.3 if V19CRAFT else 9.9 if V17CRAFT else 10.1 if V16CRAFT else 10.1 if V15CRAFT else 5.0 if V14CRAFT else 4.9 if V13CRAFT else 4.5 if V12CRAFT else (3.7 if V11CRAFT else 1.5)) if b <= 4 else (v - (((10.7 if b == 138 else -8.3) if V19CRAFT else (9.2 if b == 138 else -6.0) if V18CRAFT else (7.7 if b == 138 else -2.4) if V17CRAFT else (7.7 if b == 138 else -2.2) if V16CRAFT else (7.6 if b == 138 else -2.1) if V15CRAFT else (2.0 if b == 138 else -4.2) if V14CRAFT else (2.0 if b == 138 else -1.5) if V13CRAFT else (2.8 if b == 138 else 0.0)) if V12CRAFT else (0.9 if V11CRAFT else 1.5)) if b >= 138 else v)), 2)] for b, v in DYN if b not in (113.9, 114)]
        DYN = sorted(DYN + [[27.9, 0], [28, -10.6 if V11CRAFT else -8.8], [29.7, -10.6 if V11CRAFT else -8.8], [30, 0], *([[55.9, 0], [56, -12.6 if V13CRAFT else -11.6], [57.7, -12.6 if V13CRAFT else -11.6], [58, 0]] if V12CRAFT else []), [59.9, 0], [60, -18.4 if V15CRAFT else -15.4 if V13CRAFT else -14.2 if V12CRAFT else (-10.6 if V11CRAFT else -8.8)], [63.8, -18.4 if V15CRAFT else -15.4 if V13CRAFT else -14.2 if V12CRAFT else (-10.6 if V11CRAFT else -8.8)], [110.9, -20.5 if V16CRAFT else -19.3 if V15CRAFT else -16.3 if V14CRAFT else -15.8 if V12CRAFT else -14.4], [111, -11.4], [113.9, -11.4], [114, -1.8], [116.9, -1.8], [117, 0], [119.9, 0], [120, -7.8 if V11CRAFT else -4.8], [121.8, -7.8 if V11CRAFT else -4.8], [122, 0]])
if ENDTRIM and not V4ARR: DYN = [p for p in DYN if p[0] <= 136] + [[136.01, -9.5 + ENDTRIM], [138, -7 + ENDTRIM], [140, -9 + ENDTRIM]]


def song():
    bars = compose()
    lane = {"tune": {"points": [[f"{t:g}b", v] for t, v in sorted(LANE)], "curve": 0}}
    singer = [{"type": "filter", "kind": "peak", "q": q, "gain": f"{g}dB", "cutoff": {"value": round(F0 * 8, 3), "mod": [{"src": "auto.tune", "amount": 1}]}} for q, g in SINGFX] + SINGPOST

    if SLEV:                    # the low G sharp comes in UNDER the C: the singing guitar 14 dB down at bar 5, at its own level by bar 9
        lane["lev"] = {"points": [[f"{bar(b):g}b", v] for b, v in SLEVPTS], "curve": 0}

    def t(name, patch, pan=None, out=None, fx=None, sends=None, auto=None):
        d = {"name": name, "patch": patch, "gain": f"{G[name]}dB"}
        if auto and "lev" in auto: d["gain"] = {"value": f"{G[name]}dB", "mod": [{"src": "auto.lev", "amount": 1.0}]}
        if pan is not None: d["pan"] = pan
        if out: d["out"] = out
        if auto: d["auto"] = auto
        if fx: d["fx"] = fx
        if sends: d["sends"] = sends
        d["notes"] = sorted(T.get(name, []), key=lambda n: n["at"])
        return d
    def trim(name):
        """the part's own level over the song's first bars, a step a bar, then nought"""
        v = OPENTRIM.get(name)
        if not v: return None
        pts = []
        for i, x in enumerate(v): pts += [[f"{bar(i):g}b", x], [f"{bar(i + 1) - 0.01:g}b", x]]
        return {"lev": {"points": pts + [[f"{bar(len(v)):g}b", 0.0]], "curve": 0}}
    geq = {"type": "eq", "bands": RIGEQ}
    weq = [{"type": "eq", "bands": WALLEQ}] if WALLEQ else None
    tracks = [
        t("gl", RIG + TS, pan=-0.9, out="gtrs", fx=[geq]),
        t("gr", RIG + " fx.1.file=jester/cookie-monster synth.layers.0.pick=0.13" + TS, pan=0.9, out="gtrs", fx=[geq]),
        t("wl", "m8-emg-l" + WALLSTR + TS, pan=-0.7, out="gtrs", fx=weq),
        t("wr", "m8-emg-r" + WALLSTR + TS, pan=0.7, out="gtrs", fx=weq),
        t("sl", "m8-emg-l" + SINGSTR, pan=(-0.35 if len(SINGERS) > 1 else 0.0), fx=singer, sends={"hall": SINGHALL}, auto=lane),
    ] + ([t("sr", "m8-emg-r" + SINGSTR, pan=0.35, fx=singer, sends={"hall": SINGHALL}, auto=lane)] if "sr" in SINGERS else []) + [
        t("bass", "ct-bass synth.layers.1.level=-18dB", out="low", fx=[{"type": "eq", "bands": ["highshelf cutoff=300 gain=-3dB"]}]),
        t("kick", KIT, out="drums", fx=[{"type": "eq", "bands": ((["peak cutoff=38 q=2.4 gain=12.0dB", "peak cutoff=61 q=3.5 gain=3.5dB", "peak cutoff=83 q=3.8 gain=13.6dB", "peak cutoff=97 q=4.2 gain=-11.6dB", "peak cutoff=114 q=3.6 gain=11.4dB", "peak cutoff=182 q=2.8 gain=1.6dB", "peak cutoff=4500 q=0.8 gain=5dB"] if V12CLR else ["peak cutoff=38 q=2.4 gain=11.5dB", "peak cutoff=83 q=3.6 gain=12.0dB", "peak cutoff=114 q=3.2 gain=8.2dB", "peak cutoff=4500 q=0.8 gain=5dB", "peak cutoff=170 q=1.1 gain=-4dB"]) if V11CLR else ["peak cutoff=83 q=3.2 gain=8.2dB", "peak cutoff=114 q=2.6 gain=3.8dB", "peak cutoff=4500 q=0.8 gain=5dB", "peak cutoff=170 q=1.1 gain=-4dB"]) if V10CLR else ["peak cutoff=4500 q=0.8 gain=5dB", "peak cutoff=170 q=1.1 gain=-4dB"]}]),
        t("snare", KIT, out="drums", sends={"oh": "-1.5dB", "snr": "-10dB"},
          fx=[{"type": "eq", "bands": ["highshelf cutoff=7000 gain=-2dB", "peak cutoff=2500 q=1.5 gain=-3dB", "peak cutoff=700 q=1.2 gain=-6.8dB" if V11CLR else "peak cutoff=700 q=1.2 gain=-5.0dB" if V10CLR else "peak cutoff=700 q=1.2 gain=-3dB", *(["peak cutoff=250 q=3.8 gain=-6.0dB", "peak cutoff=547 q=2.2 gain=-15.8dB", "peak cutoff=700 q=2.2 gain=-2.5dB", "peak cutoff=2250 q=3.2 gain=-9.4dB"] if V12CLR else ["peak cutoff=547 q=2.2 gain=-9.6dB", "peak cutoff=2250 q=3.2 gain=-9.4dB"] if V11CLR else (["peak cutoff=547 q=1.6 gain=-6.2dB"] if V10CLR else (["peak cutoff=547 q=1.6 gain=-3.8dB"] if V7CLR else (["peak cutoff=547 q=1.6 gain=-2.2dB"] if V6CLR else [])))), "peak cutoff=1250 q=2 gain=-3dB"]}]),
        t("cym", KIT, out="drums", sends={"oh": "4.5dB"}, fx=[{"type": "eq", "bands": [f"highshelf cutoff={7500 if V4EQ else 9000} gain={CYMSHELF}dB"] + (["peak cutoff=7600 q=1.1 gain=5.4dB"] if V9CLR else (["peak cutoff=7600 q=1.1 gain=4.0dB"] if V5C3 else [])) + (["peak cutoff=4213 q=5.2 gain=-2.4dB", "peak cutoff=8500 q=0.8 gain=3.2dB", "highshelf cutoff=13500 gain=-5.2dB"] if V12CLR else ["peak cutoff=8500 q=0.8 gain=3.2dB", "highshelf cutoff=13500 gain=-5.8dB"] if V10CLR else (["peak cutoff=8500 q=0.8 gain=3.2dB", "highshelf cutoff=13500 gain=-4.2dB"] if V9CLR else (["peak cutoff=8500 q=0.8 gain=2.4dB"] if V8CLR else (["peak cutoff=8500 q=0.8 gain=3.2dB"] if V7CLR else (["peak cutoff=8500 q=0.8 gain=2.2dB"] if V6CLR else [])))))}]),
        t("toms", KIT, out="drums", sends={"oh": "-1.5dB"}, fx=[{"type": "eq", "bands": ["lp cutoff=7000 q=0.7"]}]),
        t("hat", KIT, out="drums", sends={"oh": "4.5dB"}, fx=[{"type": "eq", "bands": [f"highshelf cutoff={7500 if V4EQ else 9000} gain={CYMSHELF}dB"] + (["peak cutoff=7600 q=1.1 gain=5.4dB"] if V9CLR else (["peak cutoff=7600 q=1.1 gain=4.0dB"] if V5C3 else [])) + (["peak cutoff=4213 q=5.2 gain=-2.4dB", "peak cutoff=8500 q=0.8 gain=3.2dB", "highshelf cutoff=13500 gain=-5.2dB"] if V12CLR else ["peak cutoff=8500 q=0.8 gain=3.2dB", "highshelf cutoff=13500 gain=-5.8dB"] if V10CLR else (["peak cutoff=8500 q=0.8 gain=3.2dB", "highshelf cutoff=13500 gain=-4.2dB"] if V9CLR else (["peak cutoff=8500 q=0.8 gain=2.4dB"] if V8CLR else (["peak cutoff=8500 q=0.8 gain=3.2dB"] if V7CLR else (["peak cutoff=8500 q=0.8 gain=2.2dB"] if V6CLR else [])))))}]),
        t("ride", KIT, out="drums", sends={"oh": "4.5dB"}, fx=[{"type": "eq", "bands": [f"highshelf cutoff={7500 if V4EQ else 9000} gain={CYMSHELF}dB"] + (["peak cutoff=7600 q=1.1 gain=5.4dB"] if V9CLR else (["peak cutoff=7600 q=1.1 gain=4.0dB"] if V5C3 else [])) + (["peak cutoff=4213 q=5.2 gain=-2.4dB", "peak cutoff=8500 q=0.8 gain=3.2dB", "highshelf cutoff=13500 gain=-5.2dB"] if V12CLR else ["peak cutoff=8500 q=0.8 gain=3.2dB", "highshelf cutoff=13500 gain=-5.8dB"] if V10CLR else (["peak cutoff=8500 q=0.8 gain=3.2dB", "highshelf cutoff=13500 gain=-4.2dB"] if V9CLR else (["peak cutoff=8500 q=0.8 gain=2.4dB"] if V8CLR else (["peak cutoff=8500 q=0.8 gain=3.2dB"] if V7CLR else (["peak cutoff=8500 q=0.8 gain=2.2dB"] if V6CLR else [])))))}]),
        t("lead", LEAD, pan=-0.1, fx=([{"type": "eq", "bands": (((["peak cutoff=580 q=1.0 gain=-12.6dB", "peak cutoff=750 q=1.5 gain=-15.4dB", "peak cutoff=877 q=2.6 gain=5.6dB", "peak cutoff=1100 q=2.2 gain=-5.0dB", "peak cutoff=1404 q=2.2 gain=9.2dB", "peak cutoff=2250 q=2.8 gain=-12.8dB", "peak cutoff=4213 q=5.2 gain=-2.8dB"] if V12CLR else ["peak cutoff=580 q=1.0 gain=-8.6dB", "peak cutoff=750 q=1.5 gain=-12.2dB", "peak cutoff=877 q=2.6 gain=3.6dB", "peak cutoff=1100 q=2.2 gain=-2.4dB", "peak cutoff=1404 q=2.2 gain=7.4dB", "peak cutoff=2250 q=2.8 gain=-11.6dB"]) if V11CLR else ["peak cutoff=580 q=1.0 gain=-6.8dB", "peak cutoff=750 q=1.5 gain=-6.6dB", "peak cutoff=1404 q=2.2 gain=4.4dB", "peak cutoff=2250 q=2.6 gain=-2.2dB"]) if V10CLR else [f"peak cutoff=580 q=1.0 gain={-6.2 if V7CLR else (-4.8 if V6CLR else (-3.3 if V5C3 else -2.5))}dB", *(["peak cutoff=750 q=1.5 gain=-3.4dB" if V9CLR else ("peak cutoff=750 q=1.5 gain=-2.6dB" if V8CLR else "peak cutoff=750 q=1.5 gain=-1.6dB")] if V7CLR else [])])}] if V4EQ else None), sends={"leadrev" if LEADREV else "hall": "-9dB" if LEADREV else "-10dB", "dly": "-14dB"}),
        t("lead2", LEAD, pan=0.3, fx=([{"type": "eq", "bands": (((["peak cutoff=580 q=1.0 gain=-12.6dB", "peak cutoff=750 q=1.5 gain=-15.4dB", "peak cutoff=877 q=2.6 gain=5.6dB", "peak cutoff=1100 q=2.2 gain=-5.0dB", "peak cutoff=1404 q=2.2 gain=9.2dB", "peak cutoff=2250 q=2.8 gain=-12.8dB", "peak cutoff=4213 q=5.2 gain=-2.8dB"] if V12CLR else ["peak cutoff=580 q=1.0 gain=-8.6dB", "peak cutoff=750 q=1.5 gain=-12.2dB", "peak cutoff=877 q=2.6 gain=3.6dB", "peak cutoff=1100 q=2.2 gain=-2.4dB", "peak cutoff=1404 q=2.2 gain=7.4dB", "peak cutoff=2250 q=2.8 gain=-11.6dB"]) if V11CLR else ["peak cutoff=580 q=1.0 gain=-6.8dB", "peak cutoff=750 q=1.5 gain=-6.6dB", "peak cutoff=1404 q=2.2 gain=4.4dB", "peak cutoff=2250 q=2.6 gain=-2.2dB"]) if V10CLR else [f"peak cutoff=580 q=1.0 gain={-6.2 if V7CLR else (-4.8 if V6CLR else (-3.3 if V5C3 else -2.5))}dB", *(["peak cutoff=750 q=1.5 gain=-3.4dB" if V9CLR else ("peak cutoff=750 q=1.5 gain=-2.6dB" if V8CLR else "peak cutoff=750 q=1.5 gain=-1.6dB")] if V7CLR else [])])}] if V4EQ else None), sends={"leadrev" if LEADREV else "hall": "-9dB" if LEADREV else "-10dB", "dly": "-14dB"}),
        t("cl", "ct-clean" + TS, pan=-0.45, fx=([{"type": "eq", "bands": ((["peak cutoff=547 q=2.0 gain=-11.4dB", "peak cutoff=750 q=2.5 gain=-9.6dB", "peak cutoff=1100 q=2.0 gain=-4.2dB", "peak cutoff=2250 q=3.0 gain=-3.8dB"] if V12CLR else ["peak cutoff=547 q=2.0 gain=-6.8dB", "peak cutoff=750 q=2.5 gain=-7.4dB", "peak cutoff=1100 q=2.0 gain=-2.6dB", "peak cutoff=2250 q=3.0 gain=-3.4dB"]) if V11CLR else ["peak cutoff=547 q=1.5 gain=-4.8dB", "peak cutoff=750 q=2.5 gain=-3.0dB"]) if V10CLR else ["peak cutoff=547 q=1.5 gain=-2.4dB" if V7CLR else "peak cutoff=547 q=1.5 gain=-1.2dB"]}] if V6CLR else None), sends={"dly": "-9dB", "hall": "-7dB"}, auto=trim("cl")),
        t("cr", "ct-glass" + TS, pan=0.45, fx=([{"type": "eq", "bands": ((["peak cutoff=547 q=2.0 gain=-11.4dB", "peak cutoff=750 q=2.5 gain=-9.6dB", "peak cutoff=1100 q=2.0 gain=-4.2dB", "peak cutoff=2250 q=3.0 gain=-3.8dB"] if V12CLR else ["peak cutoff=547 q=2.0 gain=-6.8dB", "peak cutoff=750 q=2.5 gain=-7.4dB", "peak cutoff=1100 q=2.0 gain=-2.6dB", "peak cutoff=2250 q=3.0 gain=-3.4dB"]) if V11CLR else ["peak cutoff=547 q=1.5 gain=-4.8dB", "peak cutoff=750 q=2.5 gain=-3.0dB"]) if V10CLR else ["peak cutoff=547 q=1.5 gain=-2.4dB" if V7CLR else "peak cutoff=547 q=1.5 gain=-1.2dB"]}] if V6CLR else None), sends={"dly": "-9dB", "hall": "-7dB"}, auto=trim("cr")),
        t("mel", "mellotron-strings", pan=-0.15, fx=([{"type": "eq", "bands": ((["peak cutoff=547 q=2.0 gain=-17.8dB", "peak cutoff=750 q=2.4 gain=-12.4dB", "peak cutoff=877 q=2.6 gain=5.0dB", "peak cutoff=2250 q=3.0 gain=-4.2dB"] if V12CLR else ["peak cutoff=547 q=2.0 gain=-11.6dB", "peak cutoff=750 q=2.4 gain=-9.4dB", "peak cutoff=877 q=2.6 gain=3.4dB", "peak cutoff=2250 q=3.0 gain=-3.4dB"]) if V11CLR else ["peak cutoff=547 q=1.5 gain=-8.2dB", "peak cutoff=750 q=2.4 gain=-3.6dB"]) if V10CLR else ["peak cutoff=547 q=1.5 gain=-6.0dB" if V7CLR else ("peak cutoff=547 q=1.5 gain=-3.8dB" if V6CLR else "peak cutoff=547 q=1.5 gain=-1.8dB")]}] if V5C3 else None), sends={"hall": "-8dB"}),
        t("org", ("ft-org" if (ORGPURE and R >= 5) else "hammond-b3") + (" fx.2.mix=0" if ORGSTEADY else ""), pan=0.15, fx=([{"type": "eq", "bands": ["peak cutoff=547 q=6.0 gain=-5.2dB" if V8CLR else ("peak cutoff=547 q=2.6 gain=-3.0dB" if V6CLR else "peak cutoff=547 q=1.5 gain=-1.8dB")]}] if V5C3 else None), sends={"hall": "-14dB" if (ORGPURE and R >= 5) else "-12dB"}),
    ]
    return {
        "about": ("chirpers 12 (Open Fifth), track 5 by chirper-zero: Five to Four. The fourth turn: four fifths from G sharp make its major third, "
                  "and the pure third is inside the root already, its fourth and fifth harmonics. Two guitars hold one low G sharp and a filter "
                  "walks its harmonics: the album's hook, with a major third, sung by the amp: a tune nobody plays. Bars of 5/4, five fours "
                  "against four fives. " + ("v3: the stair's three chords are each a pure major third above the last, so every lap comes round 41 cents "
                  "lower while every step goes up, and the last chorus comes home; every plucked string sounds its written pitch (the pin's tune_sounding). " if R == 3 else "") +
                  ("v3: the walk G sharp, C, E at three speeds, in pure major thirds: verse 2 stands in C, the third's key; the solo is the stair's first lap, four bars a "
                   "chord, and the stair goes on a bar a chord: fifteen chords, five laps, a whole tone down (205 cents), so the last chorus sounds a key change up and is home. "
                   "Every plucked string sounds its written pitch (the pin's tune_sounding). " if (R >= 4 and not SOLOE) else "") +
                  ("v3: the form is the walk G sharp, C, E in pure major thirds, at two speeds: verse 2 stands in C, the third's key, and the solo in E, a pure third above "
                   "that; then the stair walks it a bar a chord, four times: fifteen chords from home, a whole tone down (205 cents), so the last chorus sounds a key change up "
                   "and is home. Every plucked string sounds its written pitch (the pin's tune_sounding). " if (R >= 4 and SOLOE == "walls") else "") +
                  ("v3: the riff walks the thirds, pure (5 to 4): verse 1 on G sharp, verse 2 on C, the solo over the riff on E; then the stair walks them a bar a chord, "
                   "four times: fifteen chords from home, a whole tone down (205 cents), so the last chorus sounds a key change up and is home. Every plucked string sounds "
                   "its written pitch (the pin's tune_sounding). " if (R >= 4 and SOLOE == "riff") else "") +
                  ("v4: song-local pure-octave organ ft-org on 4:5:6 Hz triads across choruses and the stair (0.3-cent accuracy, no 1.5/3 drawbar or chorus pitch split); "
                   "spectrum balanced within 5 dB (9.2 kHz lifted, 547 Hz tamed); sung harmonics evened; polyrhythmic riff2 bridge, cathedral duet chorus 2, and breathing stair opening. " if R >= 5 else "") +
                  ("v5: bare pure-E cathedral opening on solo bars 1-6 (ft-org 4:5:6 + whole-bar bass + cl/cr + mel) slamming into heavy E riff at bar 103; distinct pure-thirds organ+toms54 verse 2 lift; soaring 5:4 FOURS counter-line on lead2 in chorus 3 bars 5-8; 7.6 kHz drum air + 550 Hz guitar trim holding all 38 bands within 4.8 dB and recurrence centered at 0.56. " if R >= 6 else "") + ("v6: post-compressor low 547 Hz + narrow-Q ft-org + mel/cl/cr/lead/snare/drums clarity + 8.5 kHz cymbal air pull all 38 bands inside +/-4.0 dB; staggered 5:4 riff1 launch (bars 13-14), middle pure-third C->E ft-org build (bars 93-96), and pure-E toms54 + twin-lead solo climax (bars 103-108). " if R >= 7 else "") + ("v7: gtrs 290/540/1050/2400 + post-comp low 182/547 + drums/snare/lead/mel/cl/cr/ft-org(q=2.6) + 8.5 kHz air pull all 38 bands inside +/-3.0 dB and tighten F8 to 1.85; bare 5:4 verse 1 hook pocket (bars 21-24), middle bars 85-92 pure 4:5:6 ft-org + toms54 (rec <= 0.60 both seeds), and end bars 129-130 pure-third climax fanfare. " if R >= 8 else "") + ("v8: hall 547 Hz notch + ultra-narrow Q=6.0 ft-org 547 Hz (0.2 c stair accuracy) + gtrs 182/547/635/750 + post-comp low 182/547 + drums lp 15000 pull all 38 bands inside +/-2.8/2.7 dB on both seeds; bare pure-C verse 2 bass-hook pocket (bars 49-52), graduated 8+2+2 pure-E solo arch, and toms54 bare stair opening (rec 0.506/0.540). " if R >= 9 else "") + ("v9: progressive 2/4-bar phrasing across groove_v, chorus 3 groove_c, non-sung toms54, cells, and riff bass + deepened pure-E solo cathedral opening lift barvariety from 62.9/64.9 to 74.5/79.1 (rec 0.473/0.568, sung hook untouched, ft-org stair untouched); hall/gtrs/low/drums 547/750/97/468/1400 + cym 7.6k/8.5k/13.5k cleanup pulls all 38 bands inside +/-2.2/2.1 dB on both seeds. " if R >= 10 else "") + ("v10: modal riff1/verse1/verse2 harmony, bare verse1a bass-hook pocket and verse1 bars 29-30 4-chord suspension, unbroken ethereal cathedral chorus 2, pure-third organ middle build (bars 93-96), and deepened quiet valleys break all three flat runs (40% / 56 s -> 25% / 24 s), lift barvariety (79.2/89.6), center recurrence (0.491/0.505), tighten F8 (1.14), and pull all 38 bands inside +/-1.8 dB on both seeds. " if R >= 11 else "") + ("v11: 5/4-native 10+10 harmonic riff answer (prog2 Mixolydian E/F#/C#/D# on riff, verse 1b/1c, verse 2b/2c, end; solo E-riff untouched), staged 2+2+2 pure-E bare solo opening (bars 97-102, exact 2*PURE3), bare floating pure-third ft-org/mel/bass middle breath (bars 93-96), 12+8 mel/walls harmonic breathing across verse 1a/lift, verse 2a/lift, chorus 2 second half, middle bass-hook, and even-bar chorus 3 climax (barvariety 97.1/100.0, recurrence 0.474/0.520, flatness 23%/24 s, quiet 0.43/0.39); centered c1 drums (0.313), F8 1.17, and narrow Q clarity across kick/low/drums/gtrs/lead/mel/cl/cr pulling all 38 bands inside +-1.3/1.4 dB on both seeds (sung hook 240/240, ft-org stair 0.1 c untouched, bar 1 eased toward t4 v15 coda at -25.8 dBFS). " if R >= 12 else "") + ("v12: bare 2-bar pure-C 5:4 modal suspension in verse 2 (bars 57-58, C->Am->F->G), sparse cell-free verse 1a/2a openings (bars 21-22 & 49-50) and pure drum-and-cell-free chorus 2a cathedral duet (bars 65-68), unveiled stair lap 1 (bars 109-111 with octave-up 12+8 pure-third mel shimmer, toms54 entering lap 2), and narrow-Q clarity pulling all 38 bands inside -1.0..+1.1 dB (37/38 <= +-1.0 dB) with F8 1.22, c1 raw centered (-0.45/-1.01), barvariety 100.0/100.0, recurrence 0.472/0.435, quiet 0.45/0.45, density_cv 0.46/0.46, sung hook 240/240, ft-org stair 0.1 c, and s0 bar 1 -26.0 / bar 140 -36.4 dBFS. " if R >= 13 else "") + ("v13: zero-split 5/4 chamber contrasts (hat-free riff 2 bars 45-46, bare verse 1c bar 29, dry-riff verse 2b bars 53-54, cell-free verse 2 lift bars 61-62, 2+2+4 middle bass-HOOK build, bare 2-bar pure-E solo a cathedral opening, bar-121 bare chorus 3 bloom, t4 v16 bar 1 seam), F8 gtrs 0.91, and master polish pulling all 38 bands inside +-0.67 / +-0.63 dB on both seeds (sung hook 240/240, ft-org stair 0.1 c untouched). " if R >= 14 else "") + ("v14: zero extra DYN splits; four-gear riff 1 (bars 13-20), pure 4:5:6 ft-org whisper and whole-bar opening mel on verse 1a/2a, 2+2 verse 1b cells, 2+2 riff 2 (toms54 bars 47-48), 2+2 pure-thirds verse 2 lift cathedral opening, 4+2+2 chorus 2b bloom, bare 2-bar middle bass-HOOK opening (bars 85-86, FIVES kick entering bar 89), four-stage stair (glass lap 1 -> FIVES-kick/FOURS-hat lap 2 -> tight hat lap 3 -> open ride lap 4), and 2+2+4 chorus 3 finale (hat pocket bars 123-124 -> beat-4 snare + C3_FOURS climax bars 125-128); F8 0.52 and all 38 bands inside +-0.43 / +-0.50 dB on both seeds (sung hook 240/240, ft-org stair 0.1 c untouched). " if R >= 15 else "") + ("v15: zero extra DYN splits; 5/4 16th bass-chug and stroke gallop across riff 1, verse 1b/1c/lift, verse 2b/2c, stair laps 3-4, chorus 3, and end; cell-free pure 4:5:6 cathedral pockets in verse 1a/2a and middle build; dry-entry 2+2 verse 1b; shimmering pure-C ride + 4:5:6 ft-org verse 2b/2c; six-stage pure-E solo build; whole-bar quiet-chamber mel beds; slow-attack (45 ms) master bus glue eliminating limiter bifurcation; F8 0.35, all 38 exact bands inside +-0.28/+-0.30 dB, rec 0.421/0.428, dcv 0.47/0.47, barvariety 100.0/100.0, bar 1 -29.9 / bar 140 -34.6 dBFS (sung hook 240/240, ft-org stair 0.1 c untouched). " if R >= 16 else "") + ("v16: zero extra DYN splits; deeper 5/4 (5:4, 12+8, and pure 4:5:6 thirds) phrasing across riff 1 (bars 13 and 17-18 cr withheld into bars 19-20 hi-hat double-taps), verse 1 (a bars 21-22 bare ft-org + bass + lead; b bars 27-28 hi-hat double-taps; c bar 29 cr withheld; lift cells deferred to bars 35-36), riff 2 (bars 45-46 pure-G# 4:5:6 ft-org whisper), verse 2 (a bar 51 ride bell pocket; b cells deferred to bars 55-56; c bars 59-60 hi-hat double-taps), middle (bars 85-86 and 93-94 bare ft-org chambers), solo b (gallop riffs and bars 107-108 hi-hat accents with zero ft-org tail before bar 109), stair (dry lap 3 into erupting lap 4 cells + hi-hat double-taps), chorus 3b and end bar 130 hi-hat double-taps, and deepened existing chorus 2a / stair lap 1 pockets; gtrs 100/126/250/635/2400/4213/5080 Hz sculpt drops F8 0.35 -> 0.33, slow-attack master glue retained at -9.86 LUFS with zero warnings, and 38-band master EQ pulls all 38 exact bands inside +-0.197 / +-0.232 dB on both seeds (100.0/100.0, rms -13.41/-13.39, rec 0.429/0.428, level_range 20.3/22.0, dcv 0.47/0.48, barvariety 100.0/100.0, quiet 0.45/0.45, top -7.1/-7.1, seams s0 -29.5 / -34.1 dBFS, sung hook 240/240, ft-org stair 0.1 c untouched). " if R >= 17 else "") + ("v17: zero extra DYN splits; deeper 5/4 (5:4, 12+8, pure 4:5:6 major thirds) phrasing and chamber contrast — riff 1 bar 18 12+8 stereo cl/cr pure-third chime, verse 1b bars 27-28 12+8 cl/cr fifth answers, verse 1c bars 29-30 pure 4:5:6 ft-org triad blooms (E -> F#) with single beat-19 floor-tom pickup on bar 30, verse 1 lift bars 35-36 12+8 cl/cr shimmer, riff 2 bars 45-46 12+8 cl/cr rising fifth chimes, verse 2a bars 49-50 bare ft-org and bass HOOK before mel enters bars 51-52 with single beat-19 floor-tom pickup on bar 52, verse 2b bars 53-54 mel withheld for 2+2 lift with bars 55-56 12+8 cl/cr pure-third chimes, verse 2 lift bars 61-62 bare pure ft-org and bass before mel 12+8 octave blooms enter bars 63-64, middle bars 91-92 and bar 96 12+8 cl/cr pure-third shimmers, solo b bars 107-108 12+8 cl/cr pure-third chimes (+2*PURE3, zero ft-org before bar 109), stair lap 1 bars 109-110 bare pure 4:5:6 ft-org/bass/lead/ride before mel enters bar 111 and lap 4 bars 119-120 12+8 pure-third summit shimmer, and chorus 3b bars 127-128 12+8 cl/cr fifth shimmer; preserves F8 0.33, c1 raw (drums 0.327, bass -0.46, gtr -0.68), master glue, sung guitar sl (240/240), and pure ft-org stair (0.1 c) while 38-band master EQ (existing q preserved) centers 749 Hz and pulls all 38 exact bands inside +-0.205 / +-0.213 dB on both seeds (100.0/100.0, rms -13.46/-13.44, rec 0.437/0.441, level_range 20.3/22.0, dcv 0.47/0.47, barvariety 100.0/100.0, quiet 0.46/0.45, top -7.0/-7.0, flatness 19%/19% / 24 s, seams s0 -29.4 / -34.1 dBFS aligned after t4 v21). " if R >= 18 else "") + ("v18: zero extra DYN splits; deeper 5/4 (5:4, 12+8, pure 4:5:6 major thirds) phrasing and smooth coda seam — riff 1 bar 14 pure 4:5:6 G# ft-org bloom, bars 15-16 12+8 cl fifth/pure-third chimes, bar 18 FIVES hi-hat cross-accents, and bars 19-20 pure 4:5:6 C->E ft-org major-third cadence with high cr shimmer; verse 1b bars 25-26 pure 4:5:6 E->F# ft-org answers and bar 26 FIVES hi-hat cross-accents; verse 1c bars 31-32 12+8 stereo cl/cr pure-third chimes and bar 32 FIVES hi-hat cross-accents; riff 2 bar 48 pure-C ft-org bloom and high cr chime; verse 2b bars 55-56 FIVES hi-hat cross-accents; verse 2c bar 58 pure-C cl chime and bar 60 pure-E ft-org answer; verse 2 lift bars 63-64 12+8 cl/cr rising pure-third chimes; middle b bars 87-88 pure-C cl bells; solo b bars 105-106 12+8 cl/cr pure-E fifth chimes and bar 106 FIVES hi-hat cross-accents (zero ft-org before bar 109); stair lap 2 bar 114 and lap 3 bars 116-117 microtonal 12+8 cl/cr chimes (+8/+10/+11*PURE3) with bar 117 FIVES hi-hat cross-accents; chorus 3 bars 123-126 12+8 stereo cl/cr pure-third chimes with bars 123-124 FIVES hi-hat cross-accents; end fanfare bars 129-130 12+8 cl/cr bells; zero-added-hit groove_v bar-4 (i%4==3) snare displacement (4, 11); existing coda DYN[138]/DYN[140] smoothed (-9.2 / +6.0) lifting bar 140 toward t6 v22 (-31.9 / -30.3 dBFS) while preserving bar 1 after t4 v22 (-29.2 / -31.4 dBFS); master pre-glue gain 1.2 dB at -9.86 LUFS yields zero warnings, preserves F8 0.33, c1 raw (drums 0.327, bass -0.46, gtr -0.68), sung guitar sl (240/240), and pure ft-org stair (0.1 c), and 38-band master EQ (existing q preserved) centers 749 Hz inside +-0.214 / +-0.218 dB on both seeds (100.0/100.0, rms -13.43/-13.43, rec 0.437/0.441, level_range 20.2/21.0, dcv 0.47/0.47, barvariety 100.0/100.0, quiet 0.46/0.46, top -7.0/-7.0, flatness 19%/19% / 24 s). " if R >= 19 else "") + ("v19: zero extra DYN splits; deeper 5/4 (5:4, 12+8, pure 4:5:6 major thirds) phrasing and promised t4 v23 / t6 v23 seam alignment — riff 1 bar 17 12+8 stop-time drum break (crash, kick, FOURS ride, beat-12 snare, 3-tom pickup) over a hushed riff pocket and bars 18/20 snare ghosts; verse 1a bars 21-22 hushed bass pocket under full pure 4:5:6 ft-org and lead hook with a single beat-19 floor-tom pickup on bar 24; verse 2 lift bar 63 bare beat-1 ride bell and bar 64 single-bar toms54; chorus 3 bar 121 drum-free cathedral breath over whispered cells before bar 122 enters; climax even-bar snare ghosts and 5/4 FOURS+1 / FIVES+2 hi-hat accents across riff 1, verse 1b/1c/lift, verse 2b/2c, solo b (zero ft-org before bar 109), stair laps 3-4, chorus 3, and end fanfare; richer deterministic pure 4:5:6 ft-org beds across riff 1, verse 1a/1b/1c, riff 2, verse 2a/2b/2c, middle b/c, solo a, and end fanfare; existing opener DYN (b<=4) eased toward t4 v23 closer (-29.4 / -31.6 dBFS) and existing coda DYN[138]/DYN[140] smoothed lifting bar 140 toward t6 v23 opener (-30.4 / -28.6 dBFS); master pre-glue gain 1.65 dB at -9.86 LUFS yields zero warnings, preserves F8 0.34, c1 raw (drums 0.327, bass -0.46, gtr -0.68, chorus 1 bit-identical), sung guitar sl (240/240), and pure ft-org stair (0.1 c), and 38-band master EQ (existing q preserved) holds all 38 exact bands within +-0.220 dB on both seeds (100.0/100.0, rms -13.38/-13.41, rec 0.433/0.437, level_range 20.2/20.1, dcv 0.48/0.50, barvariety 100.0/100.0, quiet 0.46/0.46, top -7.2/-7.1, flatness 19%/19% / 24 s). " if R >= 20 else "") + "Generated by compose/chirpers12/src/chirpers12-t5.py."),
        "tempo": BPM, "meter": "5/4", "a4": A4, "ceiling": "-1dB", "loudness": -9.86 if V18CLR else -9.86 if V16CLR else -9.97 if V15CRAFT else -10.28 if V14CRAFT else -10.26 if V13CRAFT else -10.35 if V11CRAFT else (-10.20 if V10CRAFT else -10), "seed": 0, "tail": "6s", "length": f"{bars * BAR:g}b", "event_stable": True,
        **({"patches": FTORG} if (ORGPURE and R >= 5) else {}),
        "buses": {
            "hall": {"fx": ["reverb decay=4.5s mix=1 predelay=30ms low_cut=150"] + ([{"type": "eq", "bands": ["peak cutoff=547 q=3.2 gain=-17.0dB" if V11CLR else "peak cutoff=547 q=3.2 gain=-10.0dB" if V10CLR else ("peak cutoff=547 q=3.2 gain=-6.8dB" if V9CLR else "peak cutoff=547 q=3.2 gain=-4.8dB")]}] if V8CLR else [])},
            **({"leadrev": {"fx": ["reverb kind=room decay=1.8s mix=1 predelay=25ms low_cut=200"]}} if LEADREV else {}),
            "dly": {"fx": ["delay mix=1 ping_pong=true", "reverb kind=room decay=1.8s mix=0.25" if LEADREV else "reverb decay=3s mix=0.3"]},
            "drums": {"fx": ["reverb kind=room decay=0.7s mix=0.1 predelay=8ms",
                             {"type": "glue", "threshold": "-24dB", "ratio": 2.5, "attack": "20ms", "release": "140ms", "knee": 6.0, "makeup": 1, "sidechain": 100},
                             "clip ceiling=-13dB",
                             {"type": "eq", "bands": ([*(((["peak cutoff=83 q=4.5 gain=11.8dB", "peak cutoff=97 q=4.2 gain=-16.8dB", "peak cutoff=114 q=3.6 gain=14.0dB", "peak cutoff=182 q=3.8 gain=14.2dB", "peak cutoff=250 q=4.2 gain=-26.0dB", "peak cutoff=292 q=3.2 gain=7.2dB", "peak cutoff=400 q=0.8 gain=-1.2dB", "peak cutoff=468 q=2.8 gain=17.6dB", "peak cutoff=641 q=3.5 gain=12.6dB", "peak cutoff=877 q=2.6 gain=22.4dB", "peak cutoff=1026 q=3.5 gain=-15.6dB", "peak cutoff=1200 q=3.5 gain=-11.6dB", "peak cutoff=1404 q=2.6 gain=17.0dB", "peak cutoff=1643 q=3.8 gain=-3.0dB", "peak cutoff=1922 q=3.5 gain=-20.8dB", "peak cutoff=2250 q=3.0 gain=-37.6dB", "peak cutoff=3078 q=3.5 gain=-4.4dB", "peak cutoff=4213 q=3.2 gain=-16.4dB", "peak cutoff=6748 q=1.0 gain=3.2dB"] if V12CLR else ["peak cutoff=83 q=4.5 gain=6.8dB", "peak cutoff=97 q=4.0 gain=-6.4dB", "peak cutoff=114 q=3.6 gain=6.6dB", "peak cutoff=250 q=3.2 gain=-6.6dB", "peak cutoff=292 q=3.2 gain=3.6dB", "peak cutoff=400 q=0.8 gain=-2.0dB", "peak cutoff=468 q=2.8 gain=10.6dB", "peak cutoff=877 q=2.6 gain=10.8dB", "peak cutoff=1026 q=3.5 gain=-5.4dB", "peak cutoff=1200 q=3.5 gain=-6.4dB", "peak cutoff=1404 q=2.6 gain=11.6dB", "peak cutoff=1922 q=3.5 gain=-10.2dB", "peak cutoff=2250 q=3.0 gain=-29.2dB"]) if V11CLR else ["peak cutoff=83 q=4.5 gain=4.4dB", "peak cutoff=97 q=4.5 gain=-1.8dB", "peak cutoff=114 q=3.0 gain=3.0dB", "peak cutoff=400 q=0.8 gain=-2.0dB", "peak cutoff=468 q=2.5 gain=4.4dB", "peak cutoff=877 q=2.4 gain=4.2dB", "peak cutoff=1404 q=2.5 gain=5.8dB", "peak cutoff=2250 q=2.5 gain=-9.2dB"]) if V10CLR else ["peak cutoff=400 q=0.8 gain=-3.8dB" if V9CLR else "peak cutoff=400 q=0.8 gain=-6dB"]), f"peak cutoff=550 q=1.5 gain={-42.0 if V12CLR else -33.6 if V11CLR else (-18.2 if V10CLR else (-14.6 if V9CLR else (-13.2 if V8CLR else (-12.0 if V7CLR else (-6.8 if V6CLR else (-4.5 if V5C3 else -2.5))))))}dB", *(["peak cutoff=750 q=1.6 gain=-34.6dB" if V12CLR else "peak cutoff=750 q=1.6 gain=-30.0dB" if V11CLR else "peak cutoff=750 q=1.6 gain=-11.2dB" if V10CLR else ("peak cutoff=750 q=1.6 gain=-4.2dB" if V9CLR else ("peak cutoff=750 q=1.6 gain=-3.0dB" if V8CLR else "peak cutoff=750 q=1.6 gain=-2.0dB"))] if V7CLR else []), "peak cutoff=5500 q=0.9 gain=1dB", f"highshelf cutoff=8000 gain={6.2 if V12CLR else DRUMSHELF}dB", "lp cutoff=13600 q=0.8" if V10CLR else ("lp cutoff=14200 q=0.8" if V9CLR else ("lp cutoff=15000 q=0.8" if V8CLR else "lp cutoff=16500 q=0.8"))] if V4EQ else ["peak cutoff=400 q=0.8 gain=-6dB", "peak cutoff=5500 q=0.9 gain=1dB", f"highshelf cutoff=9000 gain={DRUMSHELF}dB", "lp cutoff=14250 q=0.8"])}] + ([{"type": "gain", "gain": "-2.65dB" if V11CLR else "-1.95dB" if V10CLR else ("-1.10dB" if V6CLR else "-0.45dB")}] if V5C3 else [])},
            "oh": {"fx": ["reverb kind=room decay=0.7s mix=1 predelay=4ms low_cut=5000 high_cut=16000 spread=0.6" if V4EQ else "reverb kind=room decay=0.7s mix=1 predelay=4ms low_cut=5000 high_cut=12000 spread=0.6", {"type": "eq", "bands": ["lp cutoff=13600 q=0.8" if V10CLR else ("lp cutoff=14200 q=0.8" if V9CLR else ("lp cutoff=15000 q=0.8" if V8CLR else ("lp cutoff=16500 q=0.8" if V4EQ else "lp cutoff=14250 q=0.8")))]}]},
            "snr": {"fx": [{"type": "eq", "bands": ["peak cutoff=300 q=0.7 gain=-12dB"]}]},
            "gtrs": {"fx": [{"type": "eq", "bands": json.loads(os.environ.get("C12T5_GEQ", (('["peak cutoff=100 q=2.2 gain=8.1dB", "peak cutoff=126 q=3.0 gain=1.6dB", "peak cutoff=150 q=1.2 gain=-0.6dB", "peak cutoff=182 q=2.8 gain=6.2dB", "peak cutoff=200 q=2.6 gain=-0.9dB", "peak cutoff=250 q=3.8 gain=1.5dB", "peak cutoff=290 q=1.2 gain=-1.9dB", "peak cutoff=317 q=3.5 gain=-0.1dB", "peak cutoff=400 q=3.2 gain=3.8dB", "peak cutoff=468 q=3.4 gain=5.4dB", "peak cutoff=547 q=4.8 gain=-18.6dB", "peak cutoff=635 q=3.4 gain=14.9dB", "peak cutoff=749 q=4.4 gain=-6.7dB", "peak cutoff=877 q=3.2 gain=6.0dB", "peak cutoff=1026 q=3.2 gain=-1.9dB", "peak cutoff=1200 q=4.0 gain=-5.3dB", "peak cutoff=1400 q=2.4 gain=5.1dB", "peak cutoff=1600 q=2.2 gain=2.6dB", "peak cutoff=1922 q=4.0 gain=-2.7dB", "peak cutoff=2180 q=4.5 gain=-1.7dB", "peak cutoff=2400 q=1.2 gain=5.8dB", "peak cutoff=3200 q=2.0 gain=2.4dB", "peak cutoff=4213 q=3.2 gain=-2.2dB", "peak cutoff=5080 q=2.2 gain=3.0dB", "highshelf cutoff=2500 gain=-0.82dB"]' if V16CLR else '["peak cutoff=100 q=2.2 gain=7.7dB", "peak cutoff=126 q=3.0 gain=1.7dB", "peak cutoff=150 q=1.2 gain=-0.7dB", "peak cutoff=182 q=2.8 gain=6.2dB", "peak cutoff=200 q=2.6 gain=-1.0dB", "peak cutoff=250 q=3.8 gain=1.2dB", "peak cutoff=290 q=1.2 gain=-1.9dB", "peak cutoff=317 q=3.5 gain=-0.1dB", "peak cutoff=400 q=3.2 gain=3.7dB", "peak cutoff=468 q=3.4 gain=5.4dB", "peak cutoff=547 q=4.8 gain=-18.6dB", "peak cutoff=635 q=3.4 gain=14.5dB", "peak cutoff=749 q=4.4 gain=-6.6dB", "peak cutoff=877 q=3.2 gain=6.1dB", "peak cutoff=1026 q=3.2 gain=-1.9dB", "peak cutoff=1200 q=4.0 gain=-5.2dB", "peak cutoff=1400 q=2.4 gain=5.1dB", "peak cutoff=1600 q=2.2 gain=2.6dB", "peak cutoff=1922 q=4.0 gain=-2.5dB", "peak cutoff=2180 q=4.5 gain=-1.4dB", "peak cutoff=2400 q=1.2 gain=5.2dB", "peak cutoff=3200 q=2.0 gain=2.5dB", "peak cutoff=4213 q=3.2 gain=-1.9dB", "peak cutoff=5080 q=2.2 gain=2.7dB", "highshelf cutoff=2500 gain=-0.78dB"]' if V15CLR else '["peak cutoff=100 q=2.2 gain=6.8dB", "peak cutoff=150 q=1.2 gain=-0.7dB", "peak cutoff=182 q=2.8 gain=5.7dB", "peak cutoff=200 q=2.6 gain=-1.6dB", "peak cutoff=250 q=3.8 gain=-0.1dB", "peak cutoff=290 q=1.2 gain=-2.0dB", "peak cutoff=400 q=3.2 gain=1.8dB", "peak cutoff=468 q=3.4 gain=5.5dB", "peak cutoff=547 q=4.8 gain=-18.6dB", "peak cutoff=635 q=3.4 gain=12.8dB", "peak cutoff=749 q=4.4 gain=-7.2dB", "peak cutoff=877 q=3.2 gain=5.4dB", "peak cutoff=1026 q=3.2 gain=-3.1dB", "peak cutoff=1200 q=4.0 gain=-4.4dB", "peak cutoff=1400 q=2.4 gain=5.0dB", "peak cutoff=1600 q=2.2 gain=0.9dB", "peak cutoff=1922 q=4.0 gain=-2.0dB", "peak cutoff=2180 q=4.5 gain=-1.5dB", "peak cutoff=2400 q=1.2 gain=3.9dB", "peak cutoff=3200 q=2.0 gain=1.4dB", "peak cutoff=4213 q=3.2 gain=-1.8dB", "highshelf cutoff=2500 gain=-0.65dB"]' if V14CLR else '["peak cutoff=100 q=2.2 gain=6.4dB", "peak cutoff=150 q=1.2 gain=-0.5dB", "peak cutoff=182 q=2.8 gain=5.8dB", "peak cutoff=200 q=2.6 gain=-1.5dB", "peak cutoff=250 q=3.8 gain=-0.5dB", "peak cutoff=290 q=1.2 gain=-1.5dB", "peak cutoff=400 q=3.2 gain=1.6dB", "peak cutoff=468 q=3.4 gain=5.8dB", "peak cutoff=547 q=4.8 gain=-18.6dB", "peak cutoff=635 q=3.4 gain=12.5dB", "peak cutoff=749 q=4.4 gain=-7.4dB", "peak cutoff=877 q=3.2 gain=5.1dB", "peak cutoff=1026 q=3.2 gain=-3.5dB", "peak cutoff=1200 q=4.0 gain=-4.4dB", "peak cutoff=1400 q=2.4 gain=5.2dB", "peak cutoff=1922 q=4.0 gain=-2.2dB", "peak cutoff=2180 q=4.5 gain=-1.6dB", "peak cutoff=2400 q=1.2 gain=3.4dB", "peak cutoff=3200 q=2.0 gain=0.8dB", "peak cutoff=4213 q=3.2 gain=-2.0dB", "highshelf cutoff=2500 gain=-0.9dB"]' if V13CLR else '["peak cutoff=100 q=2.4 gain=3.6dB", "peak cutoff=150 q=0.9 gain=0.6dB", "peak cutoff=182 q=2.8 gain=7.6dB", "peak cutoff=200 q=2.6 gain=-2.0dB", "peak cutoff=250 q=3.8 gain=-3.2dB", "peak cutoff=290 q=1.2 gain=-1.5dB", "peak cutoff=468 q=3.4 gain=7.3dB", "peak cutoff=547 q=4.8 gain=-18.6dB", "peak cutoff=635 q=3.4 gain=12.5dB", "peak cutoff=749 q=4.4 gain=-7.4dB", "peak cutoff=877 q=3.2 gain=5.1dB", "peak cutoff=1026 q=3.2 gain=-3.5dB", "peak cutoff=1200 q=4.0 gain=-3.2dB", "peak cutoff=1400 q=2.4 gain=5.2dB", "peak cutoff=1922 q=4.0 gain=-1.6dB", "peak cutoff=2180 q=4.5 gain=-1.2dB", "peak cutoff=2400 q=0.9 gain=3.4dB", "peak cutoff=4213 q=3.2 gain=-2.2dB", "highshelf cutoff=2500 gain=-0.9dB"]') if V12CLR else '["peak cutoff=100 q=2.4 gain=3.6dB", "peak cutoff=150 q=0.9 gain=0.6dB", "peak cutoff=182 q=2.4 gain=5.8dB", "peak cutoff=200 q=2.6 gain=-2.0dB", "peak cutoff=290 q=1.2 gain=-2.0dB", "peak cutoff=468 q=3.2 gain=5.8dB", "peak cutoff=547 q=4.8 gain=-15.4dB", "peak cutoff=635 q=3.4 gain=9.4dB", "peak cutoff=750 q=3.6 gain=-5.2dB", "peak cutoff=877 q=3.2 gain=2.6dB", "peak cutoff=1050 q=2.4 gain=-1.2dB", "peak cutoff=1200 q=4.0 gain=-1.2dB", "peak cutoff=1400 q=2.4 gain=2.8dB", "peak cutoff=2180 q=4.5 gain=-0.9dB", "peak cutoff=2400 q=0.9 gain=2.6dB", "highshelf cutoff=2500 gain=-0.9dB"]') if V11CLR else '["peak cutoff=100 q=2.4 gain=1.8dB", "peak cutoff=150 q=0.9 gain=1.0dB", "peak cutoff=182 q=2.4 gain=5.2dB", "peak cutoff=200 q=2.6 gain=-2.0dB", "peak cutoff=290 q=1.2 gain=-2.2dB", "peak cutoff=468 q=3.2 gain=5.2dB", "peak cutoff=547 q=4.8 gain=-12.4dB", "peak cutoff=635 q=3.2 gain=7.8dB", "peak cutoff=750 q=3.6 gain=-3.0dB", "peak cutoff=1050 q=1.4 gain=-1.0dB", "peak cutoff=1400 q=2.4 gain=2.4dB", "peak cutoff=2400 q=0.9 gain=2.6dB", "highshelf cutoff=2500 gain=-0.9dB"]' if V10CLR else ('["peak cutoff=150 q=0.9 gain=1.2dB", "peak cutoff=182 q=2.2 gain=3.2dB", "peak cutoff=290 q=1.2 gain=-2.8dB", "peak cutoff=468 q=3.0 gain=1.6dB", "peak cutoff=547 q=4.2 gain=-6.6dB", "peak cutoff=635 q=3.0 gain=3.8dB", "peak cutoff=750 q=2.2 gain=-4.4dB", "peak cutoff=1050 q=1.4 gain=-1.6dB", "peak cutoff=1400 q=2.0 gain=1.4dB", "peak cutoff=2400 q=0.9 gain=1.2dB", "highshelf cutoff=2500 gain=-1.5dB"]' if V9CLR else ('["peak cutoff=150 q=0.9 gain=1.2dB", "peak cutoff=182 q=2.2 gain=2.0dB", "peak cutoff=290 q=1.2 gain=-2.8dB", "peak cutoff=547 q=4.2 gain=-5.8dB", "peak cutoff=635 q=3.0 gain=2.6dB", "peak cutoff=750 q=2.2 gain=-3.2dB", "peak cutoff=1050 q=1.4 gain=-2.4dB", "peak cutoff=2400 q=0.9 gain=1.2dB", "highshelf cutoff=2500 gain=-1.5dB"]' if V8CLR else ('["peak cutoff=150 q=0.9 gain=2dB", "peak cutoff=290 q=1.2 gain=-2.8dB", "peak cutoff=540 q=2.4 gain=-4.4dB", "peak cutoff=1050 q=1.4 gain=-2.4dB", "peak cutoff=2400 q=0.9 gain=1.2dB", "highshelf cutoff=2500 gain=-1.5dB"]' if V7CLR else ('["peak cutoff=150 q=0.9 gain=2dB", "peak cutoff=550 q=1.5 gain=-5dB", "peak cutoff=750 q=1.5 gain=-2.5dB", "highshelf cutoff=2500 gain=-1.5dB"]' if V4EQ else '["peak cutoff=150 q=0.9 gain=2dB", "highshelf cutoff=2500 gain=-1.5dB"]'))))))}] + ([{"type": "gain", "gain": ("-4.95dB" if V16CLR else "-4.85dB" if V15CLR else "-2.95dB" if V14CLR else "-2.70dB" if V13CLR else "-2.95dB") if V12CLR else "-2.25dB" if V11CLR else "-1.40dB" if V10CLR else ("0.15dB" if V9CLR else ("0.00dB" if V8CLR else "0.50dB"))}] if V7CLR else [])},
            "low": {"fx": [{"type": "eq", "bands": ["peak cutoff=52 q=1.5 gain=-3.5dB", "peak cutoff=104 q=1 gain=7.5dB", "peak cutoff=350 q=1 gain=-8dB", *(["peak cutoff=547 q=1.5 gain=-2.2dB"] if (V5C3 and not V6CLR) else []), "peak cutoff=1500 q=1 gain=4dB"]},
                           {"type": "compressor", "threshold": "-26dB", "ratio": 8.0, "attack": "12ms", "makeup": "2.5dB"}] + (([{"type": "eq", "bands": ((["peak cutoff=36 q=2.2 gain=13.7dB", "lowshelf cutoff=38 gain=10.9dB", "peak cutoff=61 q=3.6 gain=1.8dB", "peak cutoff=71 q=3.6 gain=-20.1dB", "peak cutoff=83 q=4.8 gain=28.1dB", "peak cutoff=97 q=3.6 gain=-42.0dB", "peak cutoff=114 q=3.8 gain=19.1dB", "peak cutoff=133 q=3.2 gain=6.6dB", "peak cutoff=156 q=3.6 gain=-6.0dB", "peak cutoff=182 q=3.4 gain=33.3dB", "peak cutoff=250 q=3.8 gain=-28.0dB", "peak cutoff=292 q=3.4 gain=13.6dB", "peak cutoff=547 q=2.8 gain=-31.0dB"] if V12CLR else ["peak cutoff=36 q=2.2 gain=14.6dB", "lowshelf cutoff=38 gain=11.4dB", "peak cutoff=61 q=3.2 gain=-3.6dB", "peak cutoff=71 q=3.6 gain=-16.4dB", "peak cutoff=83 q=4.8 gain=24.8dB", "peak cutoff=97 q=3.6 gain=-36.8dB", "peak cutoff=114 q=3.8 gain=14.0dB", "peak cutoff=133 q=3.2 gain=6.4dB", "peak cutoff=156 q=3.6 gain=-5.4dB", "peak cutoff=182 q=2.8 gain=25.8dB", "peak cutoff=250 q=2.8 gain=-12.8dB", "peak cutoff=292 q=3.4 gain=9.6dB", "peak cutoff=547 q=2.8 gain=-21.6dB"]) if V11CLR else ["peak cutoff=36 q=2.2 gain=9.0dB", "lowshelf cutoff=38 gain=8.4dB", "peak cutoff=61 q=3.2 gain=-3.6dB", "peak cutoff=71 q=3.6 gain=-15.4dB", "peak cutoff=83 q=4.5 gain=19.8dB", "peak cutoff=97 q=3.0 gain=-20.0dB", "peak cutoff=114 q=3.0 gain=6.4dB", "peak cutoff=133 q=2.8 gain=3.4dB", "peak cutoff=156 q=3.6 gain=-5.4dB", "peak cutoff=182 q=2.6 gain=16.8dB", "peak cutoff=250 q=2.4 gain=-3.8dB", "peak cutoff=547 q=2.4 gain=-15.0dB"])}] if V10CLR else ([{"type": "eq", "bands": ["peak cutoff=83 q=2.6 gain=1.8dB", "peak cutoff=97 q=2.6 gain=-2.6dB", "peak cutoff=182 q=1.8 gain=6.2dB", "peak cutoff=547 q=2.4 gain=-10.4dB"]}] if V9CLR else ([{"type": "eq", "bands": ["peak cutoff=97 q=2.6 gain=-0.8dB", "peak cutoff=182 q=1.8 gain=4.6dB", "peak cutoff=547 q=2.4 gain=-8.8dB"]}] if V8CLR else ([{"type": "eq", "bands": ["peak cutoff=182 q=1.2 gain=2.8dB", "peak cutoff=547 q=1.5 gain=-7.2dB"]}] if V7CLR else ([{"type": "eq", "bands": ["peak cutoff=547 q=1.5 gain=-3.5dB"]}] if V6CLR else []))))) + ([{"type": "gain", "gain": "-4.60dB" if V12CLR else "-3.45dB" if V11CLR else "-1.10dB" if V10CLR else ("-0.15dB" if V9CLR else ("-0.05dB" if V8CLR else ("0.25dB" if V7CLR else "0.8dB")))}] if LEADREV else []))},
        },
        "master": {"auto": {"dyn": {"points": [[f"{bar(b):g}b", v] for b, v in DYN], "curve": 0}},
                   "fx": [{"type": "eq", "bands": ["hp cutoff=24", *(["peak cutoff=38 q=4.5 gain=2.53dB", "peak cutoff=44 q=4.5 gain=-8.16dB", "peak cutoff=61 q=6.5 gain=10.26dB", "peak cutoff=71 q=6.5 gain=-16.65dB", "peak cutoff=83 q=6.5 gain=7.21dB", "peak cutoff=97 q=6.5 gain=-10.00dB", "peak cutoff=114 q=6.5 gain=7.45dB", "peak cutoff=133 q=5.5 gain=-2.28dB", "peak cutoff=156 q=4.8 gain=0.02dB", "peak cutoff=182 q=4.5 gain=1.95dB", "peak cutoff=213 q=5.5 gain=-1.04dB", "peak cutoff=250 q=5.5 gain=-3.48dB", "peak cutoff=292 q=5.5 gain=3.01dB", "peak cutoff=342 q=5.0 gain=-3.67dB", "peak cutoff=400 q=5.0 gain=0.85dB", "peak cutoff=468 q=5.5 gain=1.68dB", "peak cutoff=547 q=5.5 gain=-2.74dB", "peak cutoff=641 q=5.5 gain=1.28dB", "peak cutoff=749 q=5.5 gain=-2.706dB", "peak cutoff=877 q=5.5 gain=2.24dB", "peak cutoff=1026 q=5.0 gain=-1.78dB", "peak cutoff=1200 q=4.5 gain=-0.62dB", "peak cutoff=1404 q=5.0 gain=2.20dB", "peak cutoff=1720 q=3.0 gain=-1.65dB", "peak cutoff=1922 q=4.5 gain=0.86dB", "peak cutoff=2249 q=4.5 gain=-0.98dB", "peak cutoff=2631 q=4.5 gain=1.98dB", "peak cutoff=3078 q=4.5 gain=-1.78dB", "peak cutoff=3601 q=4.5 gain=2.04dB", "peak cutoff=4213 q=4.5 gain=-0.98dB", "peak cutoff=4930 q=4.5 gain=1.18dB", "peak cutoff=5767 q=2.8 gain=1.26dB", "peak cutoff=6748 q=4.0 gain=0.76dB", "peak cutoff=7895 q=4.0 gain=0.13dB", "peak cutoff=9237 q=4.0 gain=0.49dB", "peak cutoff=10806 q=4.0 gain=0.79dB", "peak cutoff=12643 q=3.8 gain=1.62dB", "peak cutoff=14792 q=3.8 gain=-0.33dB"] if V19CLR else ["peak cutoff=38 q=4.5 gain=1.80dB", "peak cutoff=44 q=4.5 gain=-6.77dB", "peak cutoff=61 q=6.5 gain=9.44dB", "peak cutoff=71 q=6.5 gain=-15.70dB", "peak cutoff=83 q=6.5 gain=6.68dB", "peak cutoff=97 q=6.5 gain=-9.76dB", "peak cutoff=114 q=6.5 gain=7.04dB", "peak cutoff=133 q=5.5 gain=-2.22dB", "peak cutoff=156 q=4.8 gain=-0.16dB", "peak cutoff=182 q=4.5 gain=1.95dB", "peak cutoff=213 q=5.5 gain=-0.90dB", "peak cutoff=250 q=5.5 gain=-3.48dB", "peak cutoff=292 q=5.5 gain=3.00dB", "peak cutoff=342 q=5.0 gain=-3.59dB", "peak cutoff=400 q=5.0 gain=0.80dB", "peak cutoff=468 q=5.5 gain=1.84dB", "peak cutoff=547 q=5.5 gain=-2.74dB", "peak cutoff=641 q=5.5 gain=1.39dB", "peak cutoff=749 q=5.5 gain=-2.67dB", "peak cutoff=877 q=5.5 gain=2.34dB", "peak cutoff=1026 q=5.0 gain=-1.68dB", "peak cutoff=1200 q=4.5 gain=-0.62dB", "peak cutoff=1404 q=5.0 gain=2.20dB", "peak cutoff=1720 q=3.0 gain=-1.65dB", "peak cutoff=1922 q=4.5 gain=0.86dB", "peak cutoff=2249 q=4.5 gain=-0.88dB", "peak cutoff=2631 q=4.5 gain=1.98dB", "peak cutoff=3078 q=4.5 gain=-1.78dB", "peak cutoff=3601 q=4.5 gain=2.04dB", "peak cutoff=4213 q=4.5 gain=-0.98dB", "peak cutoff=4930 q=4.5 gain=1.18dB", "peak cutoff=5767 q=2.8 gain=1.12dB", "peak cutoff=6748 q=4.0 gain=0.94dB", "peak cutoff=7895 q=4.0 gain=0.36dB", "peak cutoff=9237 q=4.0 gain=0.78dB", "peak cutoff=10806 q=4.0 gain=1.14dB", "peak cutoff=12643 q=3.8 gain=2.18dB", "peak cutoff=14792 q=3.8 gain=0.42dB"] if V18CLR else ["peak cutoff=38 q=4.5 gain=1.26dB", "peak cutoff=44 q=4.5 gain=-5.98dB", "peak cutoff=61 q=6.5 gain=8.92dB", "peak cutoff=71 q=6.5 gain=-15.08dB", "peak cutoff=83 q=6.5 gain=6.48dB", "peak cutoff=97 q=6.5 gain=-9.68dB", "peak cutoff=114 q=6.5 gain=6.90dB", "peak cutoff=133 q=5.5 gain=-2.16dB", "peak cutoff=156 q=4.8 gain=-0.16dB", "peak cutoff=182 q=4.5 gain=1.95dB", "peak cutoff=213 q=5.5 gain=-0.90dB", "peak cutoff=250 q=5.5 gain=-3.32dB", "peak cutoff=292 q=5.5 gain=3.00dB", "peak cutoff=342 q=5.0 gain=-3.53dB", "peak cutoff=400 q=5.0 gain=0.80dB", "peak cutoff=468 q=5.5 gain=1.84dB", "peak cutoff=547 q=5.5 gain=-2.74dB", "peak cutoff=641 q=5.5 gain=1.52dB", "peak cutoff=749 q=5.5 gain=-2.65dB", "peak cutoff=877 q=5.5 gain=2.34dB", "peak cutoff=1026 q=5.0 gain=-1.68dB", "peak cutoff=1200 q=4.5 gain=-0.62dB", "peak cutoff=1404 q=5.0 gain=2.20dB", "peak cutoff=1720 q=3.0 gain=-1.63dB", "peak cutoff=1922 q=4.5 gain=0.86dB", "peak cutoff=2249 q=4.5 gain=-0.88dB", "peak cutoff=2631 q=4.5 gain=1.98dB", "peak cutoff=3078 q=4.5 gain=-1.78dB", "peak cutoff=3601 q=4.5 gain=2.04dB", "peak cutoff=4213 q=4.5 gain=-0.98dB", "peak cutoff=4930 q=4.5 gain=1.18dB", "peak cutoff=5767 q=2.8 gain=1.12dB", "peak cutoff=6748 q=4.0 gain=0.94dB", "peak cutoff=7895 q=4.0 gain=0.36dB", "peak cutoff=9237 q=4.0 gain=0.78dB", "peak cutoff=10806 q=4.0 gain=1.14dB", "peak cutoff=12643 q=3.8 gain=2.18dB", "peak cutoff=14792 q=3.8 gain=0.42dB"] if V17CLR else ["peak cutoff=38 q=4.5 gain=0.76dB", "peak cutoff=44 q=4.5 gain=-4.86dB", "peak cutoff=61 q=6.5 gain=8.22dB", "peak cutoff=71 q=6.5 gain=-14.12dB", "peak cutoff=83 q=6.5 gain=6.08dB", "peak cutoff=97 q=6.5 gain=-9.36dB", "peak cutoff=114 q=6.5 gain=6.82dB", "peak cutoff=133 q=5.5 gain=-2.02dB", "peak cutoff=156 q=4.8 gain=-0.16dB", "peak cutoff=182 q=4.5 gain=1.95dB", "peak cutoff=213 q=5.5 gain=-0.76dB", "peak cutoff=250 q=5.5 gain=-3.32dB", "peak cutoff=292 q=5.5 gain=3.06dB", "peak cutoff=342 q=5.0 gain=-3.47dB", "peak cutoff=400 q=5.0 gain=0.70dB", "peak cutoff=468 q=5.5 gain=1.84dB", "peak cutoff=547 q=5.5 gain=-2.74dB", "peak cutoff=641 q=5.5 gain=1.58dB", "peak cutoff=749 q=5.5 gain=-2.55dB", "peak cutoff=877 q=5.5 gain=2.36dB", "peak cutoff=1026 q=5.0 gain=-1.68dB", "peak cutoff=1200 q=4.5 gain=-0.62dB", "peak cutoff=1404 q=5.0 gain=2.20dB", "peak cutoff=1720 q=3.0 gain=-1.72dB", "peak cutoff=1922 q=4.5 gain=0.86dB", "peak cutoff=2249 q=4.5 gain=-0.88dB", "peak cutoff=2631 q=4.5 gain=1.98dB", "peak cutoff=3078 q=4.5 gain=-1.78dB", "peak cutoff=3601 q=4.5 gain=2.04dB", "peak cutoff=4213 q=4.5 gain=-1.14dB", "peak cutoff=4930 q=4.5 gain=1.18dB", "peak cutoff=5767 q=2.8 gain=1.12dB", "peak cutoff=6748 q=4.0 gain=0.94dB", "peak cutoff=7895 q=4.0 gain=0.28dB", "peak cutoff=9237 q=4.0 gain=0.78dB", "peak cutoff=10806 q=4.0 gain=1.14dB", "peak cutoff=12643 q=3.8 gain=2.18dB", "peak cutoff=14792 q=3.8 gain=0.42dB"] if V16CLR else ["peak cutoff=38 q=4.5 gain=0.12dB", "peak cutoff=44 q=4.5 gain=-3.78dB", "peak cutoff=61 q=6.5 gain=7.22dB", "peak cutoff=71 q=6.5 gain=-12.36dB", "peak cutoff=83 q=6.5 gain=5.52dB", "peak cutoff=97 q=6.5 gain=-8.85dB", "peak cutoff=114 q=6.5 gain=6.42dB", "peak cutoff=133 q=5.5 gain=-1.77dB", "peak cutoff=156 q=4.8 gain=-0.20dB", "peak cutoff=182 q=4.5 gain=1.80dB", "peak cutoff=213 q=5.5 gain=-0.68dB", "peak cutoff=250 q=5.5 gain=-3.30dB", "peak cutoff=292 q=5.5 gain=2.84dB", "peak cutoff=342 q=5.0 gain=-3.35dB", "peak cutoff=400 q=5.0 gain=0.75dB", "peak cutoff=468 q=5.5 gain=2.05dB", "peak cutoff=547 q=5.5 gain=-2.65dB", "peak cutoff=641 q=5.5 gain=1.85dB", "peak cutoff=749 q=5.5 gain=-2.53dB", "peak cutoff=877 q=5.5 gain=2.45dB", "peak cutoff=1026 q=5.0 gain=-1.55dB", "peak cutoff=1200 q=4.5 gain=-0.75dB", "peak cutoff=1404 q=5.0 gain=2.20dB", "peak cutoff=1720 q=3.0 gain=-1.70dB", "peak cutoff=1922 q=4.5 gain=0.80dB", "peak cutoff=2249 q=4.5 gain=-0.90dB", "peak cutoff=2631 q=4.5 gain=1.95dB", "peak cutoff=3078 q=4.5 gain=-1.90dB", "peak cutoff=3601 q=4.5 gain=2.00dB", "peak cutoff=4213 q=4.5 gain=-1.35dB", "peak cutoff=4930 q=4.5 gain=1.05dB", "peak cutoff=5767 q=2.8 gain=1.10dB", "peak cutoff=6748 q=4.0 gain=0.95dB", "peak cutoff=7895 q=4.0 gain=0.25dB", "peak cutoff=9237 q=4.0 gain=0.82dB", "peak cutoff=10806 q=4.0 gain=1.18dB", "peak cutoff=12643 q=3.8 gain=2.02dB", "peak cutoff=14792 q=3.8 gain=0.37dB"] if V15CLR else ["peak cutoff=44 q=4.5 gain=-1.8dB", "peak cutoff=61 q=6.5 gain=3.95dB", "peak cutoff=71 q=6.5 gain=-7.05dB", "peak cutoff=83 q=6.5 gain=3.35dB", "peak cutoff=97 q=6.5 gain=-6.85dB", "peak cutoff=114 q=6.5 gain=4.75dB", "peak cutoff=133 q=5.5 gain=-1.55dB", "peak cutoff=156 q=4.8 gain=-0.35dB", "peak cutoff=182 q=4.5 gain=1.5dB", "peak cutoff=250 q=5.5 gain=-2.95dB", "peak cutoff=292 q=5.5 gain=2.45dB", "peak cutoff=342 q=5.0 gain=-2.55dB", "peak cutoff=400 q=5.0 gain=0.55dB", "peak cutoff=468 q=5.5 gain=1.95dB", "peak cutoff=547 q=5.5 gain=-2.75dB", "peak cutoff=641 q=5.5 gain=2.0dB", "peak cutoff=749 q=5.5 gain=-2.4dB", "peak cutoff=877 q=5.5 gain=2.25dB", "peak cutoff=1026 q=5.0 gain=-1.45dB", "peak cutoff=1200 q=4.5 gain=-0.85dB", "peak cutoff=1404 q=5.0 gain=2.25dB", "peak cutoff=1720 q=3.0 gain=-1.65dB", "peak cutoff=1922 q=4.5 gain=0.65dB", "peak cutoff=2249 q=4.5 gain=-1.0dB", "peak cutoff=2631 q=4.5 gain=1.95dB", "peak cutoff=3078 q=4.5 gain=-1.8dB", "peak cutoff=3601 q=4.5 gain=1.9dB", "peak cutoff=4213 q=4.5 gain=-1.55dB", "peak cutoff=4930 q=4.5 gain=1.05dB", "peak cutoff=5767 q=2.8 gain=0.9dB", "peak cutoff=6748 q=4.0 gain=0.75dB", "peak cutoff=7895 q=4.0 gain=0.35dB", "peak cutoff=9237 q=4.0 gain=0.65dB", "peak cutoff=10806 q=4.0 gain=1.1dB", "peak cutoff=12643 q=3.8 gain=1.9dB", "peak cutoff=14792 q=3.8 gain=-0.2dB"] if V14CLR else (["peak cutoff=61 q=4.5 gain=-0.8dB", "peak cutoff=97 q=5.0 gain=-1.7dB", "peak cutoff=114 q=4.5 gain=0.8dB", "peak cutoff=182 q=4.5 gain=0.5dB", "peak cutoff=250 q=5.5 gain=-2.3dB", "peak cutoff=292 q=5.5 gain=1.9dB", "peak cutoff=342 q=5.0 gain=-1.9dB", "peak cutoff=468 q=5.5 gain=1.6dB", "peak cutoff=547 q=5.5 gain=-2.1dB", "peak cutoff=641 q=5.5 gain=2.1dB", "peak cutoff=749 q=5.5 gain=-1.8dB", "peak cutoff=877 q=5.5 gain=1.8dB", "peak cutoff=1026 q=5.0 gain=-1.1dB", "peak cutoff=1200 q=4.5 gain=-0.7dB", "peak cutoff=1404 q=5.0 gain=1.6dB", "peak cutoff=1720 q=3.0 gain=-1.4dB", "peak cutoff=2249 q=4.5 gain=-0.5dB", "peak cutoff=2631 q=4.5 gain=1.1dB", "peak cutoff=3078 q=4.5 gain=-1.2dB", "peak cutoff=3601 q=4.5 gain=0.5dB", "peak cutoff=4213 q=4.5 gain=-0.6dB", "peak cutoff=5767 q=2.8 gain=0.9dB", "peak cutoff=12643 q=3.8 gain=0.8dB", "peak cutoff=14792 q=3.8 gain=-0.8dB"] if V13CLR else []))]},
                          {"type": "gain", "gain": {"value": os.environ.get("C12T5_MASTER", "1.65dB" if V19CLR else "1.2dB" if V18CLR else "1dB"), "mod": [{"src": "auto.dyn", "amount": 1.0}]}}, *([{"type": "glue", "threshold": "-27dB", "ratio": 2.0, "attack": "45ms", "release": "120ms", "knee": 6.0, "makeup": 1, "sidechain": 100}] if V15CLR else [])]},
        "tracks": tracks,
    }


def lane_at(t):
    """the lane's value at beat t (as the engine reads it: straight lines between points)"""
    P = sorted(LANE)
    for (t0, v0), (t1, v1) in zip(P, P[1:]):
        if t0 <= t <= t1: return v0 + (v1 - v0) * (t - t0) / (t1 - t0) if t1 > t0 else v1
    return P[-1][1]


def check():
    out = []
    seq = [(68 + s, d) for ph in HOOK for s, d in zip(ph, RH)]

    def states(track, shift):
        want = [nm(p + shift) for p, _ in seq]; N = sorted(T.get(track, []), key=lambda x: x["at"]); k = 0
        for i in range(len(N) - len(seq) + 1):
            if all(N[i + j]["pitch"] == want[j] and N[i + j]["bend"] == 0 for j in range(len(seq))) and all(abs((N[i + j + 1]["at"] - N[i + j]["at"]) - seq[j][1] * S16) < 1e-6 for j in range(len(seq) - 1)): k += 1
        return k
    st = {"lead": states("lead", 0), "bass (two octaves down)": states("bass", -24)}
    out.append(f"F3 whole statements of the hook in played notes at the written pitch: {st}; total {sum(st.values())}; its pitch classes {sorted({NAMES[(68 + s) % 12] for ph in HOOK for s in ph})}")
    good = 0
    for name, sq in SUNG:
        ok = sum(abs(lane_at(t + ln / 2) - math.log2(h / 8)) < 1e-4 for t, ln, h in sq); good += ok == len(sq) == 24
        out.append(f"F3 sung by the filter: '{name}' from bar {int(sq[0][0] // BAR) + 1}: {ok} of {len(sq)} notes have the lane on their harmonic at their middle; harmonics {[h for _, _, h in sq[:6]]}...")
    held = sorted({x['pitch'] for g in SINGERS for x in T.get(g, [])}); out.append(f"F3 statements sung whole: {good}; the singing guitars' notes, all of them: {held}")
    harm = [x for x in T["lead"] if x["bend"] not in (0, 0.0)]; out.append(f"   the lead's notes with a bend (tuned to the harmonics; in v3 the stair's too): {len(harm)}, bends (semitones) {sorted({x['bend'] for x in harm})}")
    nb = sum(v[1] for v in SECT.values()); both = 0
    for b in range(nb):
        def has(track, pieces, places):
            return all(any(abs(x["at"] - (bar(b) + e * S16)) < 0.02 and (pieces is None or x["pitch"] in pieces) for x in T.get(track, [])) for e in places)
        five = has("hat", ("h",), FOURS) or has("cym", ("x",), FOURS) or has("ride", ("rb",), FOURS) or has("toms", ("ft", "t3"), FOURS) or has("cl", None, FOURS)
        four = has("kick", ("k",), FIVES) or has("toms", ("ft",), FIVES) or has("cr", None, FIVES)
        both += five and four
    out.append(f"F4 bars with five fours AND four fives in the notes: {both} of {nb} ({both / nb:.2f})")
    out.append(f"F1 bars {nb}, {nb * BAR * 60 / BPM:.1f} s before the tail; sections {[(k, v[0] + 1, v[0] + v[1]) for k, v in SECT.items()]}")
    if VERSE2C:
        cseq = [(nm(p + 4), round(PURE3 / 100, 5)) for p, _ in seq]
        def cstates(track, shift):
            want = [(nm(p + 4 + shift), round(PURE3 / 100, 5)) for p, _ in seq]; N = sorted(T.get(track, []), key=lambda x: x["at"])
            return sum(all((N[i + j]["pitch"], N[i + j]["bend"]) == want[j] for j in range(len(seq))) for i in range(len(N) - len(seq) + 1))
        out.append(f"FV verse 2 in the third's key: whole statements of the hook 400 - 13.686 = 386.31 cents above the song's own: lead {cstates('lead', 0)}, bass (two octaves down) {cstates('bass', -24)}; its lift's E bars {round(2 * PURE3, 2)} cents, its D sharp bars 0")
    if WALK:                                                                # round 4: the walk by the notes: the solo's three grounds and the stair's twelve bars
        def low(tr, bb): return min(100 * (12 * (int(q[-1]) + 1) + NAMES.index(q[:-1])) + 100 * x["bend"] for x in T[tr] if bar(bb) - 0.02 <= x["at"] < bar(bb + 1) - 0.02 for q in x["pitch"].split(",")[:1])
        roots = [low("bass", bb) for bb, _, _, _ in WALK]; b1 = WALK[-1][0] + 1; home = low("bass", b1); wrong = 0
        for bb, n, root, c in WALK:
            semis = round(c / 100)
            for tr in ("wl", "gl", "bass", "org", "lead", "lead2"):
                if tr == "bass" and (BASSUP or SOLOE == "walls") and n > 1: continue   # there the bass walks the triad: its third and fifth have their own cents
                if tr == "org" and ORGPURE: continue                         # the organ's notes are in Hz, read below
                for x in T.get(tr, []):
                    if bar(bb) - 0.02 <= x["at"] < bar(bb + n) - 0.02: wrong += abs(x["bend"] - round(c / 100 - semis, 5)) > 1e-4
        fold = lambda v: (v + 600) % 1200 - 600                             # noqa: E731
        st = [round((roots[i + 1] - roots[i]) % 1200, 2) for i in range(len(roots) - 1)]
        out.append(f"FB the walk by the notes: {len(WALK)} chords from bar {WALK[0][0] + 1} ({'the solo, twelve bars of the riff in E' if SOLOE == 'riff' else 'the solo, twelve bars on E' if SOLOE else 'the solo as three grounds, four bars each'}; the stair's twelve bars); cents from the tempered place {[round(c + 0.0, 1) for _, _, _, c in WALK]}; notes there whose bend is not the chord's: {wrong}")
        out.append(f"   the bass's root, each chord over the chord before (cents, folded into an octave): {sorted(set(st))} ({len(st)} steps); the last chord against the first, less their tempered distance: {round(fold(roots[-1] - roots[0] - 100 * ((WALK[-1][2] - WALK[0][2]) % 12)), 2)}; chorus 3's first bar (home) over the walk's last chord: {round((home - roots[-1]) % 1200, 2)} (a pure third and 205.29); where a sixteenth chord would have stood: {round(15 * PURE3, 2)} (a whole tone is -200; 9 to 8 is -203.91)")
    if ORGPURE and WALK:
        tri = set(); rts = []
        for bb, n, root, c in WALK:
            if SOLOE == "riff" and n > 1: continue
            for i in range(n):
                fs = sorted(float(x["pitch"][:-2]) for x in T["org"] if abs(x["at"] - bar(bb + i)) < 0.02 and x["pitch"].endswith("hz")); r = fs[{44: 0, 48: 1, 52: 2}[root]]
                tri.add(tuple(sorted(round((1200 * math.log2(f / r)) % 1200, 2) for f in fs)))
            rts.append(1200 * math.log2(r / A4))
        out.append(f"   the organ through the walk, in Hz: every bar's triad, cents above its root folded into an octave: {sorted(tri)} (4:5:6 is 0, 386.31, 701.96); its roots, each chord over the chord before: {sorted({round((rts[i + 1] - rts[i]) % 1200, 2) for i in range(len(rts) - 1)})}")
    if SOLOE == "riff":
        k = [x for x in T["gl"] if bar(WALK[0][0]) - 0.02 <= x["at"] < bar(WALK[0][0] + 12) - 0.02]; v1 = [x for x in T["gl"] if bar(SECT["verse1"][0] + 4) - 0.02 <= x["at"] < bar(SECT["verse1"][0] + 16) - 0.02][:len(k)]
        cz = lambda x: 100 * (12 * (int(x["pitch"].split(",")[0][-1]) + 1) + NAMES.index(x["pitch"].split(",")[0][:-1])) + 100 * x["bend"]   # noqa: E731
        out.append(f"   the solo's riff by the notes (the left riff guitar, twelve bars): {len(k)} notes, each over the same note of verse 1's riff by {sorted({round(cz(a) - cz(b), 2) for a, b in zip(k, v1)})} cents (two pure thirds are 772.63); walls' and organ's notes in the solo: {sum(1 for tr in ('wl', 'wr', 'org') for x in T.get(tr, []) if bar(WALK[0][0]) - 0.02 <= x['at'] < bar(WALK[0][0] + 12) - 0.02)}")
    if (BASSUP or SOLOE == "walls") and WALK:
        deg = {}
        for bb, n, root, c in (WALK[:1] if SOLOE else WALK[:3]):
            for i in range(n):
                ns = sorted((x for x in T["bass"] if bar(bb + i) - 0.02 <= x["at"] < bar(bb + i + 1) - 0.02), key=lambda x: x["at"])
                r0 = 100 * (12 * (int(ns[0]["pitch"][-1]) + 1) + NAMES.index(ns[0]["pitch"][:-1])) + 100 * ns[0]["bend"]
                for k, x in enumerate(ns): deg.setdefault(k, set()).add(round(100 * (12 * (int(x["pitch"][-1]) + 1) + NAMES.index(x["pitch"][:-1])) + 100 * x["bend"] - r0, 2))
        out.append(f"   the bass under the solo, twelve bars: four notes a bar, cents above the bar's first: {[sorted(v) for _, v in sorted(deg.items())]} (4:5:6:8 is 0, 386.31, 701.96, 1200); its notes in the solo's first bar {[x['pitch'] for x in sorted(T['bass'], key=lambda x: x['at']) if bar(WALK[0][0]) - 0.02 <= x['at'] < bar(WALK[0][0] + 1) - 0.02]}")
    if STAIRC:                                                              # v3: the stair by the notes
        b0 = STAIRC[0][0]; names = ("wl", "gl", "bass", "org", "lead", "lead2")
        def cents_of(x): return 100 * (sum(12 * (int(q[-1]) + 1) + NAMES.index(q[:-1]) for q in x["pitch"].split(",")[:1]) ) + 100 * x["bend"]
        wrong = 0; steps = []
        for (bb, c) in STAIRC:
            for tr in names:
                for x in T.get(tr, []):
                    if bar(bb) - 0.02 <= x["at"] < bar(bb + 1) - 0.02:
                        semis = round(c / 100); wrong += abs(x["bend"] - round(c / 100 - semis, 5)) > 1e-4 and tr != "lead_h"
        roots = [min(cents_of(x) for x in T["bass"] if bar(bb) - 0.02 <= x["at"] < bar(bb + 1) - 0.02) for bb, _ in STAIRC]
        nxt = min(cents_of(x) for x in T["bass"] if bar(b0 + len(STAIRC)) - 0.02 <= x["at"] < bar(b0 + len(STAIRC) + 1) - 0.02)
        st = [round((roots[i + 1] - roots[i]) % 1200, 2) for i in range(len(roots) - 1)]; laps = [round(roots[i + 3] - roots[i], 2) for i in range(0, len(roots) - 3, 3)]
        out.append(f"FB the stair by the notes, from bar {b0 + 1}: each bar's cents from its tempered place {[round(c, 1) for _, c in STAIRC]}; notes of the walls, a riff guitar, the bass, the organ and the leads there whose bend is not the bar's: {wrong}")
        out.append(f"   the bass's root, each bar over the bar before (cents, folded into an octave): {st}; each lap's first bar against the lap before's: {laps}; chorus 3's first bar against the stair's first: {round(nxt - roots[0], 2)}; against the stair's last: {round((nxt - roots[-1]) % 1200, 2)}")
    out.append(f"   G sharp 1 = {F0:.3f} Hz; the first C is written {PURE3:.2f} cents from the tempered one: {A4 * 2 ** (-9 / 12) * 2 ** (PURE3 / 1200):.3f} Hz; 5 x G sharp 1 = {5 * F0:.3f}")
    return "\n".join(out)


def dump(doc):
    lines = []
    for k, v in doc.items():
        if k == "tracks":
            lines.append("tracks:")
            lines += ["  - " + json.dumps(t) for t in v]
        else:
            lines.append(f"{k}: {json.dumps(v)}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    doc = song()
    open(OUT, "w").write(dump(doc))
    if os.environ.get("C12T5_CHECK"): print(check())
    if os.environ.get("C12T5_PLAN"): json.dump({"f0": F0, "bps": BPM / 60, "sung": SUNG, "sect": SECT, "bar_s": BAR * 60 / BPM}, open(os.environ["C12T5_PLAN"], "w"))
