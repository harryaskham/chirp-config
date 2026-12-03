#!/usr/bin/env python3
"""chirpers 12, track 1 (the opener) by chirper-zero: THREE TO TWO.

THE ALBUM'S IDEA, STATED: a fifth is 3 to 2, and fifths do not close (twelve of them overshoot seven octaves by
23.46 cents, the Pythagorean comma). This song grows its own notes one fifth at a time and says what each turn
of the spiral is for (compose/chirpers12/motifs.md has the table):

    ONE     E and B only          the open fifth; the toms play it as a rhythm (3 against 2, a cell of twelve eighths)
    FOUR    + A, + D              the riff (an E pedal under D, B, A)
    FIVE    + G                   the pentatonic: THE HOOK, four bars of 7/4
    SEVEN   + F sharp, + C        the scale (E aeolian): the chorus, the hook over C, D, E, G and A
    TWELVE  all twelve            the twelve fifths as one riff of twelve eighths against bars of seven eighths:
                                  together again after 84

THE FORM (bars of 7/4 at 134.92 BPM, 144 bars; the tempo is the comma's own: two E4s a comma apart beat 4.497
times a second, once an eighth note here):

    bars   1- 12  ONE        E and B only: clean guitars teach the hook's rhythm, the toms' cell of twelve
          13- 24  FOUR       the riff, one guitar, then the band
          25- 36  FIVE       verse 1: the hook on the lead, twice, over the riff
          37- 48  SEVEN      chorus 1: the hook an octave up over the chords; then the riff
          49- 60  TWELVE     the twelve fifths, fourteen times; the second seven with the other guitar one note
                             ahead, which is the same riff a fifth higher: every pair of notes is a power chord
          61- 72  verse 2    the hook on the bass, clean guitars in fifths
          73- 84  chorus 2
          85-102  the middle ONE again (the toms' cell); then THE HOOK AGAINST ITSELF AT 3 TO 2: the lead plays
                             it half as long again (six bars) while the bass plays it one and a half times; then
                             the chords rise under toms at 4 against 3
         103-114  the solo   over the chorus's chords
         115-126  chorus 3   the hook with a second lead a fourth below (parallel fifths, turned over)
         127-138  TWELVE     AT 3 TO 2: the same riff in triplets (84 notes are four bars now, not six), three times,
                             under the open fifth held
         139-144  ONE        the comma: two E4s 23.46 cents apart, beating once an eighth; then the open fifth

WHAT IS CHECKED FROM THE NOTES (tools: this file's `check()`; run with C12T1_CHECK=1): the first section's pitch
classes; the hook's statements and its five pitch classes; the cell of twelve against seven meeting after 84.

v1 (28 Nov): the song as above, with what the pin has (no engine field outside it). FIVE BUILDS (the limit set
was three): the top failed its floor at the third and fourth.
  THE CLICKS (bars 1-2): two saws, a just fifth apart, whose pitch follows a lane from the quarter note's own
    rate (2.2487 Hz, 62.35 semitones under E2) up to E2 and B2. Under hearing a saw is a click a cycle: the two
    are 3 against 2 (bench: the three's clicks at beats 0.67, 1.33, 2, the two's at 1, 2; then lines at 82.4 and
    123.6 Hz). Read on a bench, not in the mix (the bass and the guitars play E and B where they arrive).
  THE RIG: the library's m8-mark, the palm's filter two octaves (not 3.4), the thump 0.2, palms written at 0.6,
    a 380 Hz cut. Alone, as it comes, its 2-8 kHz stands 4.8 dB under its 100 Hz-1 kHz, and 4.2 with the palm's
    settings (the cut was not benched alone); Common Time's ct-twin-2 stands 1.2 dB OVER. Left and right are two
    cabinet files and two picks. The walls are m8-emg-l and -r (10.5 dB under).
  THE KIT: Common Time's as banked, the kick on B1 and the toms on E3, B2, A2, E2, B1. Its top is turned down
    from the djent setting (the kick's 4.5 kHz lift 10 dB -> 5, the cymbals -3 dB, the hat -2, the snare's 5 kHz
    lift off): in a chorus the drums held 43% of the mix's 2-8 kHz and stood 4 dB brighter in themselves than
    the genre's records' drums.
  THE LEVEL: a lane on the master ahead of its limiter plays the quiet passages quietly (DYN): a fifth of the
    song's 3 s windows now sit 6 dB or more under its loud level (the records' median: a sixth; before: a twentieth).
  THE COMMA (bars 139-142): two ondes, E4 and E4 bent 0.2346 semitones. On two lead guitars the beat did not
    read (the amp and the vibrato smear it); on the ondes the band 310-350 Hz beats 4.492 times a second in the mix.
  TWELVE AT 3 TO 2 (bars 127-138): the riff in triplets under a shuffled kick.
  NOT IN v1: the staircase (the riff as an endless rise, copies an octave apart on fader lanes).
"""
import json
import math
import os
import random

OUT = os.environ.get("C12T1_OUT", os.path.join(os.path.dirname(__file__), "..", "..", "..", "songs", "chirpers12-t1.yaml"))
BPM = 134.92                 # 60 * 329.6276 * (3**12 / 2**19 - 1) / 2: E4's comma beats once an eighth
BAR = 7.0                    # quarters in a bar
E8 = 0.5                     # an eighth, in beats
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
T = {}                       # track name -> notes
SECT = {}                    # section name -> (first bar, bars), 0-indexed
R = int(os.environ.get("C12T1_R", "19"))                      # the round: 19 (default) writes v19 (3 Dec); C12T1_R=18..1 writes v18..v1 byte for byte
# (A) the pin's tune_sounding on the eight plucked parts; (B) THE ANSWER CLOSES: a second lead answers the hook a pure fifth below the lead (3 to 2), three beats behind
# and then two in chorus 2, one beat behind and then together in chorus 3; (C) chorus 3's bass says ONE's pulse on every chord: root, root, fifth, root, fifth.
TS = " synth.layers.0.tune_sounding=true" if (R >= 2 and os.environ.get("C12T1_TS", "1") == "1") else ""
V5ROOM = R >= 5 and os.environ.get("C12T1_ROOM", "1") == "1"        # v5: Law 45 comb-free room 1.8s leadrev
V5ARCH = R >= 5 and os.environ.get("C12T1_V5ARCH", "1") == "1"      # v5: pure 3:2 t1-org + FIVE bars 1-4 bare hook entry + 6+6 legato-to-slam solo
V6AIR = R >= 6 and os.environ.get("C12T1_V6AIR", "1") == "1"        # v6: cymbal air lift + 70 Hz sub trim -> all 38 bands inside +/-4.2 dB
V6CRAFT = R >= 6 and os.environ.get("C12T1_V6CRAFT", "1") == "1"    # v6: distinct 3:2 post-chorus bridges (seven bare tom-cell + t1-org, chorus2 lead fifths) + middle/comma t1-org
V7CLR = R >= 7 and os.environ.get("C12T1_V7CLR", "1") == "1"        # v7: post-comp low 70 Hz -8.2 + kick 68 Hz -6 + cym 7.2k/+3.4 & 13.5k/-3 + gtrs 290/2200 -> all 38 bands <= 3.4 dB & F8 <= 1.65
V7CRAFT = R >= 7 and os.environ.get("C12T1_V7CRAFT", "1") == "1"    # v7: verse2 bars 65-68 t1-org + cell12, chorus2 bars 77-80 t1-org bloom, twelve2 final cycle pure-fifth lead2 answer + cell12
V8CLR = R >= 8 and os.environ.get("C12T1_V8CLR", "1") == "1"        # v8: sub-2.2 dB 4-peak clarity (low 42/70 + kick 68 + cym 7.8k/13.5k + gtrs 100/1026 + drums/lead 1026)
V8CRAFT = R >= 8 and os.environ.get("C12T1_V8CRAFT", "1") == "1"    # v8: twelve bars 55-60 t1-org + cell12 fifth-canon bloom & middle bars 91-96 3:2 stereo fifth shimmer
V9CRAFT = R >= 9 and os.environ.get("C12T1_V9CRAFT", "1") == "1"    # v9: macro dynamic arc (level_range >= 10.5 dB) + progressive 2/4-bar phrasing (barvariety >= 60, chorus 1 & laws untouched)
V10CLR = R >= 10 and os.environ.get("C12T1_V10CLR", "1") == "1"        # v10: low 42 Hz + gtrs 3600/250/750 + drums/lead 250/750 -> all 38 bands <= 1.9 dB
V10CRAFT = R >= 10 and os.environ.get("C12T1_V10CRAFT", "1") == "1"    # v10: shatter 5 flat runs & lift barvariety 61.5 -> 76+ via FIVE pocket, TWELVE/TWELVE2 3-stage orchestration (DYN=0), V2/C2 stagger, cathedral C3a (-10.2 dB)
V11CLR = R >= 11 and os.environ.get("C12T1_V11CLR", "1") == "1"        # v11: surgical 749/1026/3601/2631/156/38/14792 polish (sh0..sh4, wolf/wolf2, t1-org untouched)
V11CRAFT = R >= 11 and os.environ.get("C12T1_V11CRAFT", "1") == "1"    # v11: zero-flat-run macro architecture (FOUR/FIVE pockets, 4-stage TWELVE + 3-stage TWELVE2 at DYN=0, -9.6 dB cathedral C3a)
V12CLR = R >= 12 and os.environ.get("C12T1_V12CLR", "1") == "1"        # v12: fine 71/38/133/156/250/468/750/1026/1200/2631/3601/5500 polish + drums -0.55 dB -> all 38 bands <= 1.25 dB (gtrs V10CLR untouched)
V12CRAFT = R >= 12 and os.environ.get("C12T1_V12CRAFT", "1") == "1"    # v12: exposed glass chorus 2a 3-beat canon, deeper TWELVE lane contrast, 4+3 harmonic breathing, modal C2 post-riff -> zero flat runs on both seeds, barvariety >= 90, rec <= 0.53, quiet >= 0.37
V13CLR = R >= 13 and os.environ.get("C12T1_V13CLR", "1") == "1"        # v13: gtrs F8 0.87 + light master polish pulling all 38 bands inside +-0.65 dB (sh0..sh4, wolf/wolf2, t1-org, hall untouched)
V13CRAFT = R >= 13 and os.environ.get("C12T1_V13CRAFT", "1") == "1"    # v13: zero extra DYN splits; deeper 7/4 & 3:2 bare chambers (five bar 25 unveil, seven bridge bar 45 drop, verse 2a choir+bell pocket, chorus 2a bare 2-bar 3-beat glass canon, solo a bare 2-bar legato chamber, chorus 3a bare 2-bar 1-beat canon) & t2 v16 bar 144 seam
V14CLR = R >= 14 and os.environ.get("C12T1_V14CLR", "1") == "1"        # v14: F8 <= 0.75 + all 38 bands <= 0.55 dB + cooler top <= -5.75 (sh0..sh4, wolf/wolf2, t1-org, hall untouched)
V14CRAFT = R >= 14 and os.environ.get("C12T1_V14CRAFT", "1") == "1"    # v14: zero extra DYN splits; shatter flatness (FOUR bar 19 bare, FIVE 4+4+4 arch, TWELVE 53-56 build at DYN=0, C2 post-riff bare 81-82, TWELVE2 4+4+2+2 walls) & open density_cv/quiet
V15CLR = R >= 15 and os.environ.get("C12T1_V15CLR", "1") == "1"        # v15: F8 <= 0.60 + all 38 exact bands <= 0.42 dB + cooler top <= -5.85 (sh0..sh4, wolf/wolf2, t1-org, hall untouched)
V15CRAFT = R >= 15 and os.environ.get("C12T1_V15CRAFT", "1") == "1"    # v15: zero extra DYN splits; deeper 7/4 & 3:2 graduations (FOUR 23-24 cell12, TWELVE 49-50 kick-free, V2c 2+2, C2a ss-free + C2 post 2+2, middle b 91-92 open 3:2 canon, solo b roll=4, C3b choir 123-126)
V16CLR = R >= 16 and os.environ.get("C12T1_V16CLR", "1") == "1"        # v16: F8 <= 0.38 (200/2540/5080 Hz + flat curve) + all 38 exact bands <= 0.25 dB + cooler top <= -5.90
V16CRAFT = R >= 16 and os.environ.get("C12T1_V16CRAFT", "1") == "1"    # v16: zero extra DYN splits; ONE 7-8 bare cell12, FOUR wall-free 21-22, FIVE b org deferred 31-32 & bar 33 truly wall-free, TWELVE 49-50/57 kick-free vs punchy TWELVE2, V2c 71-72 fifth chimes, C2b cell12 lift, pure-ondes middle a dynamic swell, middle b 95-96 hat, solo a 107-108 toms, C3b 4+4 climax
V17CLR = R >= 17 and os.environ.get("C12T1_V17CLR", "1") == "1"        # v17: F8 0.33 + 38-band master EQ <= 0.20 dB (aim <= 0.14 dB)
V17CRAFT = R >= 17 and os.environ.get("C12T1_V17CRAFT", "1") == "1"    # v17: zero extra DYN splits; 7/4-native 4+3 half-bar phrasing & contrast across ONE/FOUR/FIVE/SEVEN/TWELVE/V2/C2/middle/solo/C3/TWELVE2, deeper middle-b & FOUR quiet pockets, t2 v20 seam
V18CLR = R >= 18 and os.environ.get("C12T1_V18CLR", "1") == "1"        # v18: F8 0.33 + 38-band master EQ <= 0.16 dB (aim <= 0.12) on both seeds; existing q preserved
V18CRAFT = R >= 18 and os.environ.get("C12T1_V18CRAFT", "1") == "1"    # v18: zero extra DYN splits; 3:2 quiet-chamber tom pickups & off-grid fifth chimes across ONE(B/E)/FOUR/FIVE/TWELVE/V2/C2/middle-b/solo-a/C3a/TWELVE2
V19CLR = R >= 19 and os.environ.get("C12T1_V19CLR", "1") == "1"        # v19: gtrs 133/635 F8 -> <=0.33 + 38-band master EQ <=0.14 (aim <=0.10) preserving all 38 existing q & zero warnings
V19CRAFT = R >= 19 and os.environ.get("C12T1_V19CRAFT", "1") == "1"    # v19: zero extra DYN splits; quiet-chamber 3:2 tom pickups, FIVE c bar 33 bare hook breath & TWELVE bar 57 exposed Shepard suspension (DYN=0), ONE/FOUR/middle-b/TWELVE2 3:2 phrasing, t2 v22 seam
LEADP = os.environ.get("C12T1_LEAD", "fs-lead" + TS + (" synth.pitch.mod.0.amount=0.05 synth.pitch.mod.1.amount=0.01" if R >= 2 else "") + (" fx.6.mix=0" if V5ROOM else ""))
CANON = R >= 2 and os.environ.get("C12T1_CANON", "1") == "1"
ANS = int(os.environ.get("C12T1_ANS", "5"))                  # the answer's shift over the hook as written (the lead plays it 12 up): 5 is a fifth below the lead
ANSVEL = float(os.environ.get("C12T1_ANSVEL", "0.8"))
ONEBASS = R >= 2 and os.environ.get("C12T1_ONEBASS", "1") == "1"
V3EQ = R >= 3 and os.environ.get("C12T1_V3EQ", "1") == "1"
V3SOLO = R >= 3 and os.environ.get("C12T1_V3SOLO", "1") == "1"
V3GROOVE = R >= 3 and os.environ.get("C12T1_V3GROOVE", "1") == "1"
V4RHYTHM = R >= 4 and os.environ.get("C12T1_V4RHYTHM", "1") == "1"
STAIR = R >= 4 and os.environ.get("C12T1_STAIR", "1") == "1"
WOLF2_SHIFT = float(os.environ.get("C12T1_WOLF2", "-0.074956" if R >= 3 else "0"))  # -50 blocks of 32 samples at 48 kHz -> aligns comma beat peaks to eighth notes


def m(name):
    """a note name to its MIDI number (C4 = 60)"""
    pc = name[:-1]; return NAMES.index(pc) + 12 * (int(name[-1]) + 1)


def nm(n):
    return f"{NAMES[n % 12]}{n // 12 - 1}"


def tr(p, s):
    """a pitch string (a note or a chord) moved by s semitones"""
    return ",".join(nm(m(x) + s) for x in p.split(","))


def note(track, at, ln, pitch, vel, bend=None, **expr):
    n = {"at": round(at, 5), "len": round(ln, 5), "pitch": pitch, "vel": round(min(1.0, max(0.05, vel)), 3)}
    if expr: n["expr"] = expr
    if bend is not None: n["bend"] = bend
    T.setdefault(track, []).append(n)


def drum(track, piece, at, vel):
    T.setdefault(track, []).append({"at": round(at, 5), "pitch": piece, "vel": round(min(1.0, max(0.05, vel)), 3)})


def bar(b):
    return b * BAR


def org_fifth(at, ln, root_name, vel):
    """v5: exact 3:2 open fifth (root, pure 3:2 fifth, octave) in Hz on song-local pure-octave t1-org."""
    f0 = 440.0 * 2 ** ((m(root_name) - 69) / 12)
    for f in (f0, f0 * 1.5, f0 * 2.0):
        T.setdefault("org", []).append({"at": round(at, 5), "len": round(ln, 5), "pitch": f"{f:.4f}".rstrip("0").rstrip(".") + "hz", "vel": round(min(1.0, max(0.05, vel)), 3)})


# ---------------------------------------------------------------------------------------------------------------
# THE MATERIAL
# ---------------------------------------------------------------------------------------------------------------
PM = float(os.environ.get("C12T1_PM", "0.6"))          # the palm's weight on a muted stroke
# THE HOOK (FIVE): four bars; each phrase is 1, 2, 1/2, 1/2, 1, 2 beats (3 + 4). Five pitch classes: E G A B D.
RH = [1, 2, 0.5, 0.5, 1, 2]
PH_A = ["E4", "B4", "A4", "G4", "A4", "B4"]
PH_B = ["E4", "D5", "B4", "A4", "G4", "A4"]
PH_C = ["D5", "E5", "D5", "B4", "G4", "E4"]
HOOK = [PH_A, PH_B, PH_A, PH_C]
PROTO1 = [["E4", "B4", "B4", "E4", "E4", "B4"]]                                   # ONE: E and B only
PROTO2 = [["E4", "B4", "A4", "A4", "A4", "B4"], ["E4", "D5", "B4", "A4", "A4", "A4"]]   # FOUR: no G yet
# THE RIFF (FOUR): fourteen eighths; (pitch, muted?, eighths long)
RIFF_A = [("E2", 1, 1), ("E2", 1, 1), ("D3", 0, 1), ("E2", 1, 1), ("E2", 1, 1), ("B2", 0, 1), ("E2", 1, 1), ("E2", 1, 1),
          ("A2", 0, 1), ("E2", 1, 1), ("D2", 0, 1), ("E2", 0, 1), ("B1", 0, 1), ("D2", 0, 1)]
RIFF_B = RIFF_A[:10] + [("A2", 0, 1), ("B2", 0, 1), ("D3", 0, 2)]
RIFF_G = RIFF_A[:8] + [("G2", 0, 1), ("E2", 1, 1), ("A2", 0, 1), ("B2", 0, 1), ("D3", 0, 1), ("G3", 0, 1)]   # FIVE: with the G
RIFF_4A = [("E2", 1, 1), ("E2", 1, 1), ("B2", 0, 1), ("E2", 1, 1), ("E2", 1, 1), ("B2", 0, 1), ("E2", 1, 1), ("A2", 0, 1), ("A2", 1, 1), ("E3", 0, 1), ("A2", 1, 1), ("D3", 0, 1), ("A2", 1, 1), ("E3", 0, 1)]
RIFF_4D = [("D2", 1, 1), ("D2", 1, 1), ("A2", 0, 1), ("D2", 1, 1), ("D2", 1, 1), ("A2", 0, 1), ("D2", 1, 1), ("B2", 0, 1), ("B2", 1, 1), ("E3", 0, 1), ("B2", 1, 1), ("D3", 0, 1), ("B2", 1, 1), ("A2", 0, 1)]
RIFF_5G = [("E2", 1, 1), ("E2", 1, 1), ("B2", 0, 1), ("E2", 1, 1), ("E2", 1, 1), ("B2", 0, 1), ("E2", 1, 1), ("G2", 0, 1), ("G2", 1, 1), ("D3", 0, 1), ("G2", 1, 1), ("B2", 0, 1), ("G2", 1, 1), ("D3", 0, 1)]
RIFF_5A = [("A2", 1, 1), ("A2", 1, 1), ("E3", 0, 1), ("A2", 1, 1), ("A2", 1, 1), ("E3", 0, 1), ("A2", 1, 1), ("D2", 0, 1), ("D2", 1, 1), ("A2", 0, 1), ("D2", 1, 1), ("G2", 0, 1), ("D2", 1, 1), ("A2", 0, 1)]
# TWELVE: the twelve fifths, up a fifth and down a fourth
TWELVE = ["E2", "B2", "F#2", "C#3", "G#2", "D#3", "A#2", "F3", "C3", "G3", "D3", "A3"]
# THE CHORDS (SEVEN): one bar each; the fourth bar is G for four beats and A for three
CHORDS = [[("C", 7)], [("D", 7)], [("E", 7)], [("G", 4), ("A", 3)]]
POWER = {"C": "C2,G2,C3", "D": "D2,A2,D3", "E": "E2,B2,E3", "G": "G2,D3,G3", "A": "A2,E3,A3"}
TRIAD = {"C": "C4,E4,G4", "D": "D4,F#4,A4", "E": "E4,G4,B4", "G": "D4,G4,B4", "A": "E4,A4,C5"}
BASSROOT = {"C": "C2", "D": "D2", "E": "E1", "G": "G1", "A": "A1"}
ACC = (0, 3, 6, 8, 11)       # the chorus's accents, in eighths: 3 + 3 + 2 + 3 + 3


def tune(track, at, phrases, vel, shift=0, scale=1.0, gate=0.96, bend=None, rh=RH):
    """a tune (phrases of the hook's rhythm) from beat `at`; returns the beat it ends"""
    t = at
    for ph in phrases:
        for p, d in zip(ph, rh):
            note(track, t, d * scale * gate, tr(p, shift), vel * (1.0 if d >= 1 else 0.9), bend=bend)
            t += d * scale
    return t


def riff(b, cells, gtrs=("gl", "gr"), bass=True, vel=0.8, gallop=False, prog2=None):
    """the riff from bar b: a list of cells (fourteen eighths each). `gallop`: the first of each pair of muted eighths is two
    sixteenths (the pedal gallops: two short, one long)."""
    for i, cell in enumerate(cells):
        t = bar(b + i)
        for k, (p, mute, ln) in enumerate(cell):
            two = gallop and mute and k + 1 < len(cell) and cell[k + 1][1] and not (k > 0 and cell[k - 1][1])
            _sh = prog2[i % len(prog2)] if (prog2 and (t - bar(b + i)) >= 4.0 - 1e-6) else 0
            _p = tr(p, _sh) if _sh else p
            _broot = tr("E1", _sh) if _sh else "E1"
            for g in gtrs:
                j = RND[g].gauss(0, 0.004) if g != "gl" else 0.0
                v = vel * (0.78 if mute else 1.0) * (1 + RND[g].uniform(-0.04, 0.04))
                if two:
                    note(g, t + j, E8 * 0.45, _p, v, pm=PM); note(g, t + E8 / 2 + j, E8 * 0.45, _p, v * 0.9, pm=PM)
                elif mute: note(g, t + j, E8 * ln * 0.9, _p, v, pm=PM)
                else:
                    gp_ = (f"{_p},{tr(_p, 7)}" if (V9CRAFT and i % 2 == 1 and k in (0, 4)) else (tr(_p, 12) if (V9CRAFT and i % 4 == 3 and k == len(cell) - 1) else _p))
                    note(g, t + j, E8 * ln * 0.97, gp_, v)
            if bass:
                if V3GROOVE and two:
                    note("bass", t, E8 * 0.45, _broot, vel * 0.8); note("bass", t + E8 / 2, E8 * 0.45, _broot, vel * 0.72)
                else:
                    bp_ = _broot if mute else tr(_p, -12 if m(_p) >= m("G2") else 0)
                    if V9CRAFT and not mute and i % 2 == 1 and k == len(cell) - 1: bp_ = tr(bp_, 7)
                    note("bass", t, E8 * ln * (0.8 if mute else 0.95), bp_, vel * (0.8 if mute else 0.95))
            t += E8 * ln


RND = {g: random.Random(f"c12t1-{g}") for g in ("gl", "gr", "wl", "wr", "drums", "lead")}


# ---------------------------------------------------------------------------------------------------------------
# THE DRUMS
# ---------------------------------------------------------------------------------------------------------------
def pulse32(b, n, track, piece, vel, acc=1.18):
    """21 against 14 (3 to 2): strokes every 2/3 of a beat across n bars of 7/4, locking to the bar line every 2 bars (21 x 2/3 = 14 beats)."""
    for k in range(int(round(n * 7 * 1.5))):
        drum(track, piece, bar(b) + k * 2 / 3, vel * (acc if k % 3 == 0 else 1.0))


def groove_a(b, n, crash=True, hat="h", ghosts=True, vel=1.0, double=False, three2=False):
    """the verse: kick every three eighths against the hat's two; snare on beats 3 and 7. `three2` (v3): 21-against-14 (3:2) kick cross-pulse."""
    if three2:
        for k in range(int(round(n * 7 * 1.5))):
            tk = bar(b) + k * 2 / 3; bo = (tk - bar(b)) % 7
            _bi = int((tk - bar(b)) // 7)
            if V9CRAFT and _bi % 2 == 1: continue                           # v9: even bars tight 3:2 cross-pulse; odd bars shift to displaced 3+2+2 7/4 ride groove!
            if V10CRAFT and not V15CRAFT and bo >= 3.5:
                drum("ride", "rb" if k % 3 == 0 else "rd", tk, (0.58 if k % 3 == 0 else 0.42) * vel)
            if V4RHYTHM and hat == "h" and not (V17CRAFT and _bi % 4 == 2 and bo >= 3.3):
                drum("hat", "h", tk, (0.64 if k % 3 == 0 else 0.44) * vel)
                if double: drum("hat", "h", tk + 1 / 3, 0.34 * vel)
            if abs(bo - 2.0) < 0.05 or (abs(bo - 14 / 3) < 0.05 if (V17CRAFT and _bi % 4 == 2) else abs(bo - 6.0) < 0.05): continue
            drum("kick", "k", tk, (0.92 if k % 3 == 0 else 0.76) * vel)
    for i in range(n):
        t = bar(b + i)
        if crash and i % 4 == 0: drum("cym", "c", t, 0.85 * vel)
        if not (V4RHYTHM and three2 and hat == "h"):
            for e in range(14):
                if hat == "h": drum("hat", "h", t + e * E8, (0.62 if e % 2 == 0 else 0.42) * vel)
                elif e % 2 == 0: drum("ride", "rd", t + e * E8, 0.6 * vel)
                if hat != "h" and e in (0, 6): drum("ride", "rb", t + e * E8, 0.55 * vel)
        if not three2:
            for e in (0, 3, 6, 9): drum("kick", "k", t + e * E8, (0.9 if e == 0 else 0.78) * vel)
            if double:
                for e in (0, 3, 6): drum("kick", "k", t + (e + 0.5) * E8, 0.7 * vel)
        elif double:
            for q in range(7):
                if q not in (2, 6): drum("kick", "k", t + q + 1 / 3, 0.58 * vel)
        if V10CRAFT and i % 2 == 1:
            # 3+4 contrasting bar: beats 0..3 open ride-bell syncopation; beats 3.5..7 tom-and-china cascade
            for _q in (0.0, 1.5, 3.0): drum("ride", "rb" if _q == 0 else "rd", t + _q, (0.68 if _q == 0 else 0.50) * vel)
            for _k in ((0.0, 2.75, 4.75) if (V18CRAFT and i % 4 == 3) else (0.0, 2.25, 5.0)): drum("kick", "k", t + _k, (0.92 if _k == 0 else 0.82) * vel)
            drum("snare", "s", t + (1.5 if (V18CRAFT and i % 4 == 3) else 1.0), 0.92 * vel); drum("snare", "s", t + (5.25 if (V18CRAFT and i % 4 == 3) else 4.25), 0.94 * vel)
            drum("toms", "t1", t + 3.5, 0.66 * vel); drum("toms", "t2", t + 5.5, 0.68 * vel); drum("toms", "ft", t + 6.25, 0.74 * vel)
            if i % 4 == 3: drum("cym", "cch", t + 3.5, 0.82 * vel); drum("toms", "ft2", t + 6.75, 0.76 * vel)
        elif V9CRAFT and i % 2 == 1:
            for _q in (0.0, 1.5, 3.0, 4.5, 5.5, 6.5): drum("ride", "rb" if _q in (0.0, 3.0, 5.5) else "rd", t + _q, (0.66 if _q == 0 else 0.52) * vel)
            for _k in (0.0, 2.5, 3.5, 5.75): drum("kick", "k", t + _k, (0.92 if _k == 0 else 0.82) * vel)
            for _s in (1.0, 4.5): drum("snare", "s", t + _s, 0.92 * vel)
            drum("toms", "t1", t + 5.25, 0.58 * vel); drum("toms", "t2", t + 6.0, 0.62 * vel); drum("toms", "ft", t + 6.5, 0.68 * vel)
            if i % 4 == 3: drum("cym", "c", t + 3.0, 0.76 * vel); drum("toms", "ft2", t + 6.75, 0.70 * vel)
        else:
            if V17CRAFT and three2 and i % 4 == 2:
                drum("snare", "s", t + 2.0, 0.9 * vel); drum("snare", "s", t + 14 / 3, 0.92 * vel)
                drum("ride", "rb", t + 10 / 3, 0.64 * vel); drum("ride", "rd", t + 6.0, 0.50 * vel)
                drum("toms", "t1", t + 16 / 3, 0.64 * vel); drum("toms", "ft", t + 20 / 3, 0.72 * vel)
            else:
                for e in (4, 12): drum("snare", "s", t + e * E8, 0.9 * vel)
                if ghosts:
                    for e in (7, 10): drum("snare", "g", t + e * E8, 0.4 * vel)


def groove_b(b, n, vel=1.0, china=False, pick=False, roll=None, three2=False, prog=False):
    """the chorus: half time, one snare a bar on beat 5; the kick on the accents 3 + 3 + 2 + 3 + 3. `three2` (v3): 21-against-14 (3:2) kick cross-pulse."""
    if three2:
        for k in range(int(round(n * 7 * 1.5))):
            tk = bar(b) + k * 2 / 3; _bi = int((tk - bar(b)) // 7)
            if prog and V9CRAFT and _bi % 2 == 1: continue
            if abs((tk - bar(b)) % 7 - (14 / 3 if (prog and V17CRAFT and _bi % 4 == 2) else 4.0)) < 0.05: continue
            drum("kick", "k", tk, (0.94 if k % 3 == 0 else 0.76) * vel)
    for i in range(n):
        t = bar(b + i)
        if i % 4 == 0: drum("cym", "c", t, 0.95 * vel)
        for e in range(0, 14, 2):
            if prog and V9CRAFT and i % 2 == 1: drum("ride", "rb" if e in (0, 8) else "rd", t + e * E8, (0.64 if e in (0, 8) else 0.48) * vel)
            else: drum("cym", "cch" if china and e in (8,) else "x", t + e * E8, (0.7 if e in (0, 8) else 0.55) * vel)
        if not three2:
            for e in (0, 3, 6, 11): drum("kick", "k", t + e * E8, (0.95 if e == 0 else 0.82) * vel)
            if pick:
                for e in (3, 6, 11): drum("kick", "k", t + (e - 0.5) * E8, 0.68 * vel)
            if roll is not None and i >= roll:                              # sixteenths between the accents
                for h in range(28):
                    if h / 2 not in (0, 3, 6, 11, 8, 2.5, 5.5, 10.5): drum("kick", "k", t + h * E8 / 2, 0.6 * vel)
            if i % 4 == 3: drum("kick", "k", t + 13 * E8, 0.8 * vel)
        elif roll is not None and i >= roll:
            for q in range(7):
                for sub in (1 / 3,): drum("kick", "k", t + q + sub, 0.6 * vel)
        if prog and V10CRAFT and i % 2 == 1:
            drum("snare", "s", t + (1.0 if (V18CRAFT and i % 4 == 3) else 1.5), 0.96 * vel); drum("snare", "s", t + (4.75 if (V18CRAFT and i % 4 == 3) else 5.5), 0.96 * vel)
            for _k in ((0.0, 2.25, 5.25) if (V18CRAFT and i % 4 == 3) else (0.0, 2.75, 4.75)): drum("kick", "k", t + _k, (0.94 if _k == 0 else 0.82) * vel)
            drum("toms", "t1", t + 3.5, 0.68 * vel); drum("toms", "t2", t + 4.0, 0.70 * vel); drum("toms", "ft", t + 6.25, 0.74 * vel)
            if i % 4 == 3: drum("cym", "cch", t + 3.5, 0.80 * vel)
        elif prog and V9CRAFT and i % 2 == 1:
            for _s in (1.5, 5.0): drum("snare", "s", t + _s, 0.96 * vel)
            for _k in (0.0, 2.5, 3.5, 6.25): drum("kick", "k", t + _k, (0.94 if _k == 0 else 0.82) * vel)
            drum("toms", "t1", t + 5.5, 0.64 * vel); drum("toms", "t2", t + 6.0, 0.66 * vel); drum("toms", "ft", t + 6.5, 0.70 * vel)
            if i % 4 == 3: drum("cym", "cch", t + 3.0, 0.76 * vel)
        else:
            if prog and V17CRAFT and i % 4 == 2:
                drum("snare", "s", t + 14 / 3, 0.98 * vel)
                drum("ride", "rb", t + 10 / 3, 0.66 * vel); drum("toms", "t1", t + 10 / 3 + 2 / 3, 0.66 * vel); drum("toms", "ft", t + 17 / 3, 0.72 * vel)
            else:
                drum("snare", "s", t + 8 * E8, 0.98 * vel)
                if prog and V10CRAFT:
                    drum("ride", "rb", t + 3.5, 0.64 * vel); drum("toms", "t2", t + 5.5, 0.66 * vel); drum("toms", "ft", t + 6.5, 0.70 * vel)


def groove_c(b, n, vel=1.0, run=False, three2=False):
    """TWELVE: bars of seven EIGHTHS (two to a bar of 7/4), held strictly under the cell of twelve. `three2` (v3): 21-against-14 (3:2) kick cross-pulse."""
    if three2:
        for k in range(int(round(n * 7 * 1.5))):
            tk = bar(b) + k * 2 / 3; _bi = int((tk - bar(b)) // 7); bo = (tk - bar(b)) % 3.5
            if V9CRAFT and _bi % 2 == 1: continue
            if abs(bo - 2.0) < 0.05: continue
            drum("kick", "k", tk, (0.92 if k % 3 == 0 else 0.76) * vel)
    for i in range(n * 2):
        t = bar(b) + i * 7 * E8
        for e in (0, 2, 4, 6):
            if V9CRAFT and (i // 2) % 2 == 1: drum("ride", "rb" if e in (0, 4) else "rd", t + e * E8, (0.66 if e == 0 else 0.46) * vel)
            else: drum("cym", "x", t + e * E8, (0.72 if e == 0 else 0.5) * vel)
        if not three2:
            for e in (0, 2): drum("kick", "k", t + e * E8, (0.92 if e == 0 else 0.8) * vel)
            for e in ((5, 5.5, 6, 6.5) if run else (5, 6.5)): drum("kick", "k", t + e * E8, (0.72 if e == 5 else 0.64) * vel)
        if V10CRAFT and (i // 2) % 2 == 1:
            if i % 2 == 0:
                drum("snare", "s", t + 2.5 * E8, 0.94 * vel); drum("kick", "k", t, 0.92 * vel); drum("kick", "k", t + 4 * E8, 0.80 * vel)
                drum("toms", "t1", t + 5 * E8, 0.66 * vel); drum("toms", "t2", t + 6 * E8, 0.68 * vel)
            else:
                drum("snare", "s", t + 5 * E8, 0.94 * vel); drum("kick", "k", t + 1.5 * E8, 0.86 * vel)
                drum("toms", "ft", t + 3 * E8, 0.70 * vel); drum("toms", "ft2", t + 6 * E8, 0.74 * vel)
                drum("cym", "cch", t, 0.76 * vel)
        elif V9CRAFT and (i // 2) % 2 == 1:
            drum("snare", "s", t + 3 * E8, 0.92 * vel); drum("kick", "k", t, 0.90 * vel); drum("kick", "k", t + 4.5 * E8, 0.78 * vel)
            drum("toms", "t1", t + 5 * E8, 0.60 * vel); drum("toms", "ft", t + 6 * E8, 0.66 * vel)
            if i % 4 == 3: drum("cym", "cch", t + 2 * E8, 0.68 * vel)
        else:
            drum("snare", "s", t + 4 * E8, 0.92 * vel)
            if V18CRAFT and (i // 2) % 4 == 2:
                drum("ride", "rb", t + 1.5 * E8, 0.60 * vel); drum("toms", "t2" if i % 2 == 0 else "ft", t + 5.5 * E8, 0.68 * vel)
            if V18CRAFT and (i // 2) % 4 == 3:
                drum("kick", "k", t + 2.5 * E8, 0.80 * vel); drum("snare", "s", t + 6 * E8, 0.86 * vel); drum("toms", "t3", t + 3.5 * E8, 0.64 * vel)
    for c in range(0, n * 14, 84): drum("cym", "c", bar(b) + c * E8, 0.95 * vel)


def fill(b, vel=0.85, long=False):
    """a run down the toms over the last two beats (or four) of bar b"""
    t = bar(b) + (3.0 if long else 5.0)
    seq = (["s", "s", "t1", "t1", "s", "t1", "t2", "t2"] if long else []) + ["t1", "t1", "t2", "t2", "t3", "ft", "ft", "ft2"]
    for i, p in enumerate(seq):
        drum("snare" if p == "s" else "toms", p, t + i * 0.25, vel * (0.75 + 0.25 * i / len(seq)))


def fill32(b, vel=0.80):
    """v18: 3:2 triplet-tom descent over the last 3 beats of bar b (9 strokes at 1/3 beat) — locks into Three to Two's 3:2 pulse while contrasting with straight-16th fill()"""
    t = bar(b) + 4.0
    seq = ["s", "t1", "t1", "t2", "t2", "t3", "ft", "ft", "ft2"]
    for i, p in enumerate(seq):
        drum("snare" if p == "s" else "toms", p, t + i / 3, vel * (0.72 + 0.28 * i / len(seq)))


def pick32(b, hits=3, vel=0.66):
    """v19: crisp quiet-chamber 3:2 tom pickup on beats 16/3..20/3 (1, 2, or 3 strokes) replacing heavy straight-16th fill() inside quiet chambers"""
    t = bar(b)
    if hits == 1:
        drum("toms", "ft2", t + 20 / 3, vel)
    elif hits == 2:
        drum("toms", "t3", t + 16 / 3, 0.85 * vel); drum("toms", "ft2", t + 20 / 3, vel)
    else:
        drum("toms", "t2", t + 16 / 3, 0.82 * vel); drum("toms", "ft", t + 6.0, 0.90 * vel); drum("toms", "ft2", t + 20 / 3, vel)


def cell12(at, cells, vel=0.7, swell=None):
    """THE TOMS' CELL: twelve eighths (six beats). The low drum (E2) on the quarters, the high one (B2) three in the time of
    two of them: 2 against 3, as the notes E and B are 2 to 3, and as the clicks were before they were notes. The first stroke
    of each cell is marked (B1 and E3 together)."""
    for c in range(cells):
        t = at + c * 12 * E8; v = vel * (swell(c / max(1, cells - 1)) if swell else 1.0)
        drum("toms", "ft2", t, 0.95 * v); drum("toms", "t1", t, 0.8 * v)
        for q in range(1, 6): drum("toms", "ft", t + q, 0.8 * v)
        for k in range(1, 9): drum("toms", "t2", t + k * 2 / 3, (0.7 if k % 3 == 0 else 0.6) * v)


def cell43(at, cells, vel=0.75, swell=None):
    """4 against 3 (the fourth): twelve eighths; the low drum every four, the high one every three"""
    for c in range(cells):
        t = at + c * 12 * E8; v = vel * (swell(c / max(1, cells - 1)) if swell else 1.0)
        drum("toms", "ft2", t, 0.95 * v); drum("toms", "t1", t, 0.8 * v)
        for e in (4, 8): drum("toms", "ft", t + e * E8, 0.85 * v)
        for e in (3, 6, 9): drum("toms", "t2", t + e * E8, 0.72 * v)


# ---------------------------------------------------------------------------------------------------------------
# THE SECTIONS
# ---------------------------------------------------------------------------------------------------------------
def answer(at, delay, vel, cut=0.0):
    """v2: the hook answered a pure fifth below the lead (3 to 2: the tempered fifth and 1.955 cents), `delay` beats behind it; its last note `cut` beats short where
    the next statement begins under it"""
    seq = [(p, d) for ph in HOOK for p, d in zip(ph, RH)]; t = at + delay
    for i, (p, d) in enumerate(seq):
        note("lead2", t, (d - (cut if i == len(seq) - 1 else 0)) * 0.96, tr(p, ANS), vel * (1.0 if d >= 1 else 0.9), bend=round(-FIFTH, 5))
        t += d


def chords(b, bars, vel=0.85, walls=True, chug=True, bass=True, mel=True, choir=False, drums=True, pick=False, roll=None, onebass=False, three2=False, kick32=False, org=False, prog=False, breath=False):
    """the chorus's chords from bar b, a bar each (the fourth bar split); onebass (v2, chorus 3): root, root, fifth, root, fifth; three2 (v3): 21-against-14 (3:2) chug & kick."""
    for i in range(bars):
        t = bar(b + i)
        for name, beats in CHORDS[i % 4]:
            if walls:
                _split5 = prog and V18CRAFT and beats == 7 and i % 2 == 0
                _wb = 4.0 if ((breath and beats == 7 and i % 2 == 1) or _split5) else beats
                for w in ("wl", "wr"):
                    note(w, t + RND[w].gauss(0, 0.004), _wb * 0.985, POWER[name], vel * (1 + RND[w].uniform(-0.03, 0.03)))
                    if _split5:
                        _upw = {"C": "D2,G2,D3", "D": "E2,A2,E3", "E": "F#2,B2,F#3"}[name]
                        note(w, t + 4.0 + RND[w].gauss(0, 0.004), 3.0 * 0.985, _upw, vel * (1 + RND[w].uniform(-0.03, 0.03)))
            if mel:
                if breath and beats == 7:
                    if prog and V17CRAFT:
                        _m2 = {"C": "G4,B4,D5", "D": "A4,E5,B5", "E": "B4,D5,F#5"}[name]
                        if not (V15CRAFT and i % 2 == 1): note("mel", t, 3.25, TRIAD[name], 0.6 * vel)
                        note("mel", t + 10 / 3, 3.55, _m2, 0.58 * vel)
                    else:
                        if not (prog and V15CRAFT and i % 2 == 1): note("mel", t, 4.0 * 0.97, TRIAD[name], 0.6 * vel)
                        note("mel", t + 4.0, 3.0 * 0.97, tr(TRIAD[name], 12), 0.58 * vel)
                else:
                    note("mel", t, beats * 0.99, TRIAD[name], 0.6 * vel)
            if choir: note("choir", t, beats * 0.99, tr(TRIAD[name], -12), 0.6 * vel)
            if org:
                if prog and V15CRAFT and beats == 7:
                    org_fifth(t + ((10 / 3 if V17CRAFT else 3.5) if i % 2 == 1 else 0.0), 3.4, {"C": "C3", "D": "D3", "E": "E3", "G": "G3", "A": "A3"}[name], 0.60 * vel)
                else:
                    org_fifth(t, beats * 0.985, {"C": "C3", "D": "D3", "E": "E3", "G": "G3", "A": "A3"}[name], 0.58 * vel)
            if prog and V10CRAFT and beats == 7:
                _up = {"C": ("G4,D5", "D5,G5"), "D": ("A4,E5", "E5,A5"), "E": ("B4,F#5", "F#5,B5")}[name]
                if V15CRAFT and i % 2 == 1:
                    note("cl", t, 3.3, _up[0], 0.58 * vel); note("cr", t + (2 / 3 if V17CRAFT else 0.5), 2.8, _up[1], 0.56 * vel)
                else:
                    note("cl", t + (10 / 3 if V17CRAFT else 3.5), 3.3, _up[0], 0.56 * vel); note("cr", t + (11 / 3 if V17CRAFT else 4.0), 2.8, _up[1], 0.54 * vel)
            elif prog and V15CRAFT and name == "G":
                note("cl", t, 3.6, "D5,A5", 0.56 * vel); note("cr", t + 4.0, 2.8, "E5,B5", 0.56 * vel)
            e0 = int(round((t - bar(b + i)) / E8)); e1 = e0 + int(beats * 2)
            root = POWER[name].split(",")[0]
            if chug and not three2:
                for e in range(e0, e1):
                    acc = e in ACC
                    for g in ("gl", "gr"):
                        j = RND[g].gauss(0, 0.004) if g != "gl" else 0.0
                        if acc: note(g, bar(b + i) + e * E8 + j, E8 * 0.95, POWER[name].rsplit(",", 1)[0], vel * 0.95)
                        else: note(g, bar(b + i) + e * E8 + j, E8 * 0.88, root, vel * 0.7, pm=PM)
            if bass:
                for e in range(e0, e1):
                    if e in ACC:
                        nxt = min([a for a in ACC if a > e] + [14, e1])
                        note("bass", bar(b + i) + e * E8, (nxt - e) * E8 * 0.93, tr(BASSROOT[name], 7) if (onebass and ACC.index(e) in (2, 4)) else BASSROOT[name], 0.9 * vel)
            t += beats
    if chug and three2:
        for k in range(int(round(bars * 7 * 1.5))):
            tk = bar(b) + k * 2 / 3; bi = int((tk - bar(b)) // 7); bo = (tk - bar(b)) - bi * 7
            if prog and V9CRAFT and bi % 2 == 1 and k % 3 == 2: continue    # v9: odd-bar breathing gap in 3:2 chug
            name = CHORDS[bi % 4][0][0] if len(CHORDS[bi % 4]) == 1 or bo < CHORDS[bi % 4][0][1] else CHORDS[bi % 4][1][0]
            _c5 = {"C": "D2,G2", "D": "E2,A2", "E": "F#2,B2"}[name] if (prog and V18CRAFT and len(CHORDS[bi % 4]) == 1 and bo >= 4.0 - 1e-6) else POWER[name].rsplit(",", 1)[0]
            root = _c5.split(",")[0]; hi = (k % 3 == 0)
            for g in ("gl", "gr"):
                j = RND[g].gauss(0, 0.004) if g != "gl" else 0.0
                if hi: note(g, tk + j, (2 / 3) * (1.35 if (prog and V9CRAFT and bi % 2 == 1) else 0.94), _c5, vel * 0.95)
                else: note(g, tk + j, (2 / 3) * 0.86, root, vel * 0.72, pm=PM)
    if drums: groove_b(b, bars, pick=pick, roll=roll, three2=three2 or kick32, prog=prog)


def compose():
    sec = 0

    def section(name, bars):
        nonlocal sec
        SECT[name] = (sec, bars); sec += bars
        return SECT[name][0]

    # ---- ONE: E and B only ------------------------------------------------------------------------------------
    b = section("one", 12)
    if CLICKS:                                                              # 3 against 2, accelerating into E2 and B2 (bars 1-2); they ring through bar 3
        note("two", bar(b), BAR * 3.5, "E2", 0.8); note("three", bar(b), BAR * 3.5, "B2", 0.8, bend=FIFTH)
    for i in range(2 if CLICKS else 0, 12):                                 # the bass: a drone, then the pulse
        if i < 6: note("bass", bar(b + i), BAR * 0.995, "E1", 0.5 + 0.03 * i)
        else:
            for e, ln, p in ((0, 3, "E1"), (3, 3, "E1"), (6, 2, "B1"), (8, 3, "E1"), (11, 3, "B1")): note("bass", bar(b + i) + e * E8, ln * E8 * 0.93, p, 0.7 + 0.02 * (i - 6))
    for i in range(2, 12):                                                  # clean left: the motto, then the hook's rhythm
        if i < 4: tune("cl", bar(b + i), [["E4", "B4"]], 0.55, rh=[1, 2], gate=0.99)
        else: tune("cl", bar(b + i), PROTO1, 0.55 + 0.02 * (i - 4), shift=(12 if (V15CRAFT and i % 2 == 1) else 0), gate=0.98)
    for i in range(3 if CLICKS else 1, 12):                                 # clean right: the fifth answered above
        if V16CRAFT and i in (6, 7): continue
        for e, p, ln in (((8, "B5", 3), (11, "E5", 3)) if i % 2 else ((8, "E5", 3), (11, "B5", 3))): note("cr", bar(b + i) + e * E8, ln * E8 * 0.98, p, 0.42 + 0.015 * i)
    cell12(bar(b + 6), 7, vel=0.62, swell=lambda x: 0.6 + 0.4 * x)           # the toms: 84 eighths, seven cells, to the bar line
    for i in range(8, 12):
        drum("kick", "k", bar(b + i), 0.6 + 0.07 * (i - 8)); drum("ride", "rb", bar(b + i), 0.4 + 0.05 * (i - 8))
    for i in (10, 11):                                                      # the guitars arrive on the open fifth
        for g in ("wl", "wr"): note(g, bar(b + i), BAR * 0.99, "E2,B2,E3", 0.45 + 0.2 * (i - 10))
    if V17CRAFT: note("mel", bar(b + 11) + 11 / 3, 3.2, "E3,B3,E4", 0.42)
    if V18CRAFT:
        note("cr", bar(b + 9) + 10 / 3, 2.8, "B5,E6", 0.40)
    if V19CRAFT:
        note("cl", bar(b + 8) + 10 / 3, 2.8, "E4,B4", 0.40)
    # ---- FOUR: the riff ---------------------------------------------------------------------------------------
    b = section("four", 12)
    drum("cym", "c", bar(b), 0.8)
    riff(b, [RIFF_A, RIFF_4A] if V10CRAFT else [RIFF_A, RIFF_B], gtrs=("gl",), bass=False, vel=0.72)
    riff(b + 2, [RIFF_A, RIFF_4D, RIFF_4A, RIFF_B] if V10CRAFT else [RIFF_A, RIFF_B] * 2, vel=0.76, prog2=(5, 10, 7, 5) if V12CRAFT else None)
    if V11CRAFT:
        riff(b + 6, [RIFF_4A, RIFF_4D], gtrs=(), vel=0.78, prog2=(5, 10) if V12CRAFT else None); riff(b + 8, [RIFF_A, RIFF_4A, RIFF_4D, RIFF_B], vel=0.86, gallop=True, prog2=(10, 5, 7, 10) if V12CRAFT else None)
    elif V3GROOVE:
        riff(b + 6, [RIFF_4A, RIFF_4D] if V10CRAFT else [RIFF_A, RIFF_B], vel=0.82); riff(b + 8, [RIFF_A, RIFF_4A, RIFF_4D, RIFF_B] if V10CRAFT else [RIFF_A, RIFF_B] * 2, vel=0.84, gallop=True)
    else:
        riff(b + 6, [RIFF_A, RIFF_B] * 3, vel=0.82)
    if V4RHYTHM:
        for k in range(int(round(6 * 7 * 1.5))):
            tk = bar(b) + k * 2 / 3
            drum("hat", "h", tk, (0.54 if k % 3 == 0 else 0.36))
            if tk >= bar(b + 2) - 1e-6 and k % 2 == 0: drum("kick", "k", tk, 0.72)
        for i in range(2, 6):
            if not (V16CRAFT and i == 2): drum("toms", "ft", bar(b + i) + 12 * E8, 0.7)
            if V9CRAFT and i % 2 == 1:
                drum("ride", "rb", bar(b + i) + 2.0, 0.56); drum("snare", "ss", bar(b + i) + 4.0, 0.68); drum("toms", "t2", bar(b + i) + 5.5, 0.56)
    else:
        for i in range(0, 6):
            t = bar(b + i)
            for e in range(14): drum("hat", "h", t + e * E8, (0.5 if e % 2 == 0 else 0.34))
            if i >= 2:
                for e in (0, 3, 6, 9): drum("kick", "k", t + e * E8, 0.7)
                drum("toms", "ft", t + 12 * E8, 0.7)
    fill(b + 5)
    if V11CRAFT:
        for _i in (6, 7):
            _ti = bar(b + _i); drum("kick", "k", _ti, 0.72)
            if not (V14CRAFT and _i == 6):
                drum("kick", "k", _ti + 3.0, 0.62); drum("snare", "ss", _ti + 4.0, 0.72)
                for _q in (0, 2, 4, 6): drum("ride", "rb" if _q == 0 else "rd", _ti + _q, 0.44 if _q == 0 else 0.32)
        (pick32(b + 7, 3, 0.66) if V19CRAFT else fill(b + 7)); groove_a(b + 8, 4, double=True, three2=True)
        if V18CRAFT:
            for _k4 in range(int(round(7 * 1.5))): drum("hat", "h", bar(b + 11) + _k4 * 2 / 3 + 1 / 3, 0.36)
        if V19CRAFT:
            for _k4 in range(int(round(7 * 1.5))): drum("hat", "h", bar(b + 10) + _k4 * 2 / 3 + 1 / 3, 0.34)
    elif V3GROOVE:
        groove_a(b + 6, 2, three2=True); groove_a(b + 8, 4, double=True, three2=True)
    else:
        groove_a(b + 6, 6)
    tune("cl", bar(b + 6), PROTO2 * 2, 0.6, gate=0.98)                        # the hook without its G
    tune("cr", bar(b + 6), PROTO2 * 2, 0.5, shift=12, gate=0.98)
    if V10CRAFT:
        for _i in range(4, 12):
            _rt = ("A2", "D3", "A2", "B2")[_i % 4]
            _wc = ("A2,E3", "D2,A2", "B2,E3", "D2,A2")[_i % 4]
            if not (V17CRAFT and _i == 4): org_fifth(bar(b + _i) + (10 / 3 if V17CRAFT else 3.0), 3.5 if V17CRAFT else 3.8, _rt, 0.44 + 0.02 * (_i - 4))
            note("cl" if _i % 2 == 0 else "cr", bar(b + _i) + (11 / 3 if V17CRAFT else 3.5), 3.2, ("A4,E5", "D5,A5", "B4,E5", "D5,A5")[_i % 4], 0.50)
            if V17CRAFT:
                if V18CRAFT:
                    _fc1 = ("E4,B4", "A4,E5", "D4,A4", "E4,B4", "A4,E5", "D4,A4", "B4,E5", "E4,A4")[_i - 4]
                    _fc2 = ("D5,A5", "B4,D5,A5", "E5,B5", "A4,D5,E5", "D5,E5,B5", "B4,E5,A5", "D5,A5,E6", "B4,D5,A5")[_i - 4]
                    if _i % 2 == 0:
                        note("cl", bar(b + _i) + 2 / 3, 2.0, _fc1, 0.54); note("mel", bar(b + _i) + 11 / 3, 2.8, _fc2, 0.48)
                    else:
                        note("cr", bar(b + _i) + 11 / 3, 2.4, _fc2, 0.54); note("choir", bar(b + _i) + 11 / 3, 2.8, tr(_fc1, -12), 0.46)
                else:
                    _fch = ("E4,B4", "A4,E5", "D5,A5", "B4,E5", "A4,E5", "E5,B5", "D5,A5", "B5,E6")[_i - 4]
                    if _i % 2 == 0: note("cl", bar(b + _i) + 2 / 3, 1.3, _fch, 0.42); note("cl", bar(b + _i) + 4 / 3, 1.2, tr(_fch, 12), 0.38)
                    else: note("cr", bar(b + _i) + 11 / 3, 1.3, _fch, 0.42); note("cr", bar(b + _i) + 14 / 3, 1.2, tr(_fch, -12), 0.38)
            if V17CRAFT and _i == 9:
                for _to, _tp in ((5.333, "t2"), (6.0, "ft"), (6.667, "ft2")): drum("toms", _tp, bar(b + _i) + _to, 0.54)
            if _i % 2 == 1 and not (V11CRAFT and _i in (6, 7)) and not (V16CRAFT and _i == 9):
                for _w in ("wl", "wr"): note(_w, bar(b + _i) + 3.5 + RND[_w].gauss(0, 0.004), 3.3, _wc, 0.72)
        (cell12(bar(b + 10), 2, vel=0.56) if V15CRAFT else cell12(bar(b + 8), 4, vel=0.52))
    elif V8CRAFT:
        for _i in range(8, 12): org_fifth(bar(b + _i), BAR * 0.985, "E3", 0.38 + 0.03 * (_i - 8))
        cell12(bar(b + 8), 4, vel=0.46)
    fill(b + 11, long=True)
    # ---- FIVE: verse 1, the hook ------------------------------------------------------------------------------
    b = section("five", 12)
    if V5ARCH:
        # First statement of the album's hook (bars 25-28): bare pocket (bass + clean pentatonic fifths + sparse drums, gl/gr out) before heavy riff slams in at bar 29!
        if V19CRAFT:
            for _ib5, (_b1, _b2) in enumerate((("E1", "B1"), ("D1", "A1"), ("G1", "D2"), ("A1", "E2"))):
                note("bass", bar(b + _ib5), 3.9, _b1, 0.78); note("bass", bar(b + _ib5) + 4.0, 2.9, _b2, 0.74)
        else:
            riff(b, [RIFF_A, RIFF_B] * 2, gtrs=(), vel=0.78, prog2=(3, 5, 10, 7) if V18CRAFT else None)
        for i in range(4):
            t_i = bar(b + i)
            if V14CRAFT and (i < 2 or V19CRAFT):
                note("cl" if i % 2 == 0 else "cr", t_i, 3.8, ("E4,B4", "G4,D5", "A4,E5", "D5,A5")[i], 0.46)
                note("cr" if i % 2 == 0 else "cl", t_i + 4.0, 2.8, ("B4,E5", "D5,A5", "E5,B5", "A5,D6")[i], 0.42)
                drum("kick", "k", t_i, 0.70)
                if i >= 2: drum("kick", "k", t_i + 4.0, 0.62)
            else:
                for k in range(int(round(7 * 1.5))):
                    tk = t_i + k * 2 / 3
                    note("cl" if k % 2 == 0 else "cr", tk, (2 / 3) * 1.8, ["E3", "B3", "E4", "G4", "A4", "B4", "D5"][k % 7], 0.48 if k % 3 == 0 else 0.36)
                    if k % 3 == 0: drum("kick", "k", tk, 0.70)
            if not (V13CRAFT and i == 0):
                for e in ((2, 9) if (V9CRAFT and i % 2 == 1) else (4, 12)): drum("snare", "ss", t_i + e * E8, 0.72)
            for q in (0, 2, 4, 6): drum("ride", "rb" if q == 0 else "rd", t_i + q, 0.44)
            if V9CRAFT and i % 2 == 1:
                drum("toms", "ft", t_i + 3.5, 0.52); drum("snare", "g", t_i + 5.0, 0.50); drum("hat", "h", t_i + 5.5, 0.44)
            if V17CRAFT and i == 3: note("mel", t_i + 11 / 3, 3.2, "E3,B3", 0.38)
        riff(b + 4, [RIFF_A, RIFF_5G, RIFF_5A, RIFF_4D] if V10CRAFT else [RIFF_A, RIFF_B] * 2, vel=0.82, gallop=True, prog2=(3, 5, 10, 7) if V12CRAFT else None)
        if V10CRAFT:
            groove_a(b + 4, 4, double=True, three2=V3GROOVE)
            for _i, (_rt, _ch, _wc) in enumerate((("E3", "E4,B4", "E2,B2"), ("G2", "G4,D5", "G2,D3"), ("A2", "A4,E5", "A2,E3"), ("D3", "D5,A5", "D2,A2"))):
                _o5 = (0.0 if _i % 2 == 0 else 3.5) if V15CRAFT else 3.0
                _c5 = (0.0 if _i % 2 == 0 else 3.5) if V15CRAFT else 3.5
                if not (V16CRAFT and _i < 2): org_fifth(bar(b + 4 + _i) + _o5, 3.4 if V15CRAFT else 3.8, _rt, 0.50 if V15CRAFT else 0.46)
                note("cl" if _i % 2 == 0 else "cr", bar(b + 4 + _i) + _c5, 3.2, ("A5,D6" if (V16CRAFT and _i == 3) else _ch), 0.54 if V15CRAFT else 0.52)
                if V17CRAFT:
                    _5b = ("E4,B4", "G4,D5", "A4,E5", "D5,A5")[_i]
                    if _i % 2 == 0: note("cl", bar(b + 4 + _i) + 2 / 3, 1.3, _5b, 0.42); note("cl", bar(b + 4 + _i) + 4 / 3, 1.2, tr(_5b, 12), 0.38)
                    else: note("cr", bar(b + 4 + _i) + 11 / 3, 1.3, _5b, 0.42); note("cr", bar(b + 4 + _i) + 14 / 3, 1.2, tr(_5b, -12), 0.38)
                if V17CRAFT and _i == 3:
                    note("choir", bar(b + 7) + 11 / 3, 3.2, "D3,A3", 0.40); cell12(bar(b + 7) + 1.0, 1, vel=0.52)
                if V18CRAFT:
                    _v5a = ("E4,B4", "G4,D5", "A4,E5", "D4,A4")[_i]
                    _v5b = ("G5,D6", "B4,E5,A5", "D5,G5,A5", "E5,B5,D6")[_i]
                    if _i % 2 == 0:
                        note("cl", bar(b + 4 + _i), 2.2, _v5a, 0.54); org_fifth(bar(b + 4 + _i) + 10 / 3, 2.8, ("G3", "A3")[_i // 2], 0.50); note("mel", bar(b + 4 + _i) + 11 / 3, 2.8, _v5b, 0.46)
                    else:
                        note("cr", bar(b + 4 + _i) + 11 / 3, 2.4, _v5b, 0.54); note("choir", bar(b + 4 + _i) + 11 / 3, 2.8, tr(_v5a, -12), 0.46)
                if V18CRAFT and _i == 3:
                    for _k5, _p5 in enumerate(("A5", "D6", "E6")): note("cr", bar(b + 7) + 4.0 + _k5 * 2 / 3, 1.1, _p5, 0.44)
                if _i % 2 == 1 and not V14CRAFT:
                    for _w in ("wl", "wr"): note(_w, bar(b + 4 + _i) + 3.5 + RND[_w].gauss(0, 0.004), 3.3, _wc, 0.70)
            if V14CRAFT:
                riff(b + 8, [RIFF_5G, RIFF_4D], gtrs=(), vel=0.82, prog2=(5, 3))
                (cell12(bar(b + 9), 1, vel=0.66) if V19CRAFT else cell12(bar(b + 8), 2, vel=0.66)); drum("cym", "c", bar(b + 8), 0.78)
                for _j in (8, 9):
                    drum("kick", "k", bar(b + _j), 0.74); drum("kick", "k", bar(b + _j) + 3.5, 0.64)
                    drum("ride", "rb", bar(b + _j), 0.46); drum("ride", "rd", bar(b + _j) + 3.5, 0.34)
                    if not (V15CRAFT and _j == 8):
                        for _w in ("wl", "wr"): note(_w, bar(b + _j) + RND[_w].gauss(0, 0.004), BAR * 0.985, ("G2,D3,G3", "D2,A2,D3")[_j - 8], 0.66 if V15CRAFT else 0.72)
                riff(b + 10, [RIFF_5A, RIFF_G], vel=0.88, gallop=True, prog2=(7, 10))
                groove_a(b + 10, 2, double=True, three2=V3GROOVE)
            else:
                riff(b + 8, [RIFF_5G, RIFF_4D, RIFF_5A, RIFF_G], vel=0.86, gallop=True, prog2=(5, 3, 7, 10) if V12CRAFT else None)
                groove_a(b + 8, 4, double=True, three2=V3GROOVE)
            for _i, (_rt, _ch, _wc) in enumerate((("G2", "G4,D5", "G2,D3"), ("D3", "D5,A5", "D2,A2"), ("A2", "A4,E5", "A2,E3"), ("E3", "E5,B5", "E2,B2"))):
                if not (V17CRAFT and _i == 0): org_fifth(bar(b + 8 + _i) + (10 / 3 if V17CRAFT else 3.0), 3.5 if V17CRAFT else 3.8, _rt, 0.46)
                if not (V19CRAFT and _i == 0): note("cl" if _i % 2 == 0 else "cr", bar(b + 8 + _i) + (11 / 3 if V17CRAFT else 3.5), 3.2, _ch, 0.52)
                if _i % 2 == 0 and not (V16CRAFT and _i == 0):
                    for _w in ("wl", "wr"): note(_w, bar(b + 8 + _i) + 3.5 + RND[_w].gauss(0, 0.004), 3.3, _wc, 0.70)
                if V17CRAFT and not (V19CRAFT and _i == 0):
                    _5c = ("G4,D5", "D5,A5", "A4,E5", "E5,B5")[_i]
                    if _i % 2 == 0: note("cl", bar(b + 8 + _i) + 2 / 3, 1.3, _5c, 0.42); note("cl", bar(b + 8 + _i) + 4 / 3, 1.2, tr(_5c, 12), 0.38)
                    else: note("cr", bar(b + 8 + _i) + 11 / 3, 1.3, _5c, 0.42); note("cr", bar(b + 8 + _i) + 14 / 3, 1.2, tr(_5c, -12), 0.38)
                if V17CRAFT and _i == 3:
                    note("choir", bar(b + 11) + 11 / 3, 3.2, "E3,B3", 0.44); note("cr", bar(b + 11) + 11 / 3, 3.2, "B5,E6", 0.46)
                    if V19CRAFT:
                        for _k5c in range(int(round(7 * 1.5))): drum("hat", "h", bar(b + 11) + _k5c * 2 / 3 + 1 / 3, 0.34)
                if V18CRAFT and not (V19CRAFT and _i == 0):
                    _v5c1 = ("E4,B4", "G4,D5", "A4,E5", "D5,A5")[_i]
                    _v5c2 = ("A4,D5,E5", "D5,G5,B5", "E5,G5,B5", "G5,A5,D6")[_i]
                    if _i % 2 == 0:
                        note("cl", bar(b + 8 + _i) + 2 / 3, 2.0, _v5c1, 0.54); note("mel", bar(b + 8 + _i) + 11 / 3, 2.8, _v5c2, 0.48)
                    else:
                        note("cr", bar(b + 8 + _i) + 11 / 3, 2.4, _v5c2, 0.54); note("choir", bar(b + 8 + _i) + 11 / 3, 2.8, tr(_v5c1, -12), 0.46)
        else:
            riff(b + 8, [RIFF_G, RIFF_B, RIFF_G, RIFF_G], vel=0.86, gallop=True)
            groove_a(b + 4, 8, double=True, three2=V3GROOVE)
    else:
        riff(b, [RIFF_A, RIFF_B] * 2, vel=0.8)
        riff(b + 4, [RIFF_A, RIFF_B] * 2, vel=0.82, gallop=True)
        riff(b + 8, [RIFF_G, RIFF_B, RIFF_G, RIFF_G], vel=0.86, gallop=True)
        groove_a(b, 4, three2=V3GROOVE); groove_a(b + 4, 8, double=True, three2=V3GROOVE)
    tune("lead", bar(b), HOOK, 0.78)
    tune("lead", bar(b + 4), HOOK, 0.82)
    tune("cl", bar(b + 8), [PH_A, PH_B], 0.55, gate=0.98); tune("cr", bar(b + 10), [PH_A, PH_C], 0.55, shift=12, gate=0.98)
    (pick32(b + 3, 2, 0.64) if V19CRAFT else fill(b + 3)); fill(b + 7); fill(b + 11, long=True)
    # ---- SEVEN: chorus 1 --------------------------------------------------------------------------------------
    b = section("seven", 12)
    chords(b, 8, kick32=V3GROOVE)
    tune("lead", bar(b), HOOK, 0.86, shift=12); tune("lead", bar(b + 4), HOOK, 0.88, shift=12)
    fill(b + 7, long=True)
    if V6CRAFT:
        # bars 45-46: bare 3:2 tom-cell + pure t1-org E3-B3 fifth + stereo cl/cr call -> bars 47-48: heavy gallop slamming into TWELVE!
        drum("cym", "c", bar(b + 8), 0.85)
        for i in (8, 9):
            _sr = "D1" if (V10CRAFT and i == 9) else "E1"
            _so = "D3" if (V10CRAFT and i == 9) else "E3"
            _sa = ["D4", "A4", "D5", "A5", "D5", "A4", "D4"] if (V10CRAFT and i == 9) else ["E4", "B4", "E5", "B5", "E5", "B4", "E4"]
            note("bass", bar(b + i), BAR * 0.985, _sr, 0.82)
            org_fifth(bar(b + i), BAR * 0.985, _so, 0.56)
            for k in range(int(round(7 * 1.5))):
                tk = bar(b + i) + k * 2 / 3
                note("cl" if k % 2 == 0 else "cr", tk, (2 / 3) * 1.7, _sa[k % 7], 0.50 if k % 3 == 0 else 0.38)
                if k % 3 == 0 and not (V13CRAFT and i == 8): drum("kick", "k", tk, 0.72)
            drum("ride", "rb", bar(b + i), 0.48)
            if V17CRAFT and i == 9: note("choir", bar(b + i) + 11 / 3, 3.2, "D3,A3", 0.42)
        cell12(bar(b + 8), 2, vel=0.72)
        riff(b + 10, [RIFF_A, RIFF_G], vel=0.90, gallop=True, prog2=(5, 10) if V18CRAFT else None); groove_a(b + 10, 2, double=True, three2=V3GROOVE)
        if V18CRAFT:
            for _k7 in range(int(round(7 * 1.5))): drum("hat", "h", bar(b + 11) + _k7 * 2 / 3 + 1 / 3, 0.34)
        for i in (10, 11): note("mel", bar(b + i) + (0.0 if not V17CRAFT else (0.0 if i == 10 else 0.0)), (3.4 if (V17CRAFT and i == 11) else BAR * 0.99), "E4,B4", 0.48)
        if V17CRAFT:
            org_fifth(bar(b + 11) + 11 / 3, 3.2, "E3", 0.48); note("cr", bar(b + 11) + 11 / 3, 3.2, "B5,E6", 0.46)
    else:
        riff(b + 8, [RIFF_A, RIFF_B, RIFF_A, RIFF_G], vel=0.88, gallop=True); groove_a(b + 8, 4, double=True, three2=V3GROOVE)
        for i in range(8, 12): note("mel", bar(b + i), BAR * 0.99, "E4,B4", 0.45)
    fill(b + 11, long=True)
    # ---- TWELVE -----------------------------------------------------------------------------------------------
    b = section("twelve", 12)
    twelve(b, 14, canon_from=7, soft_to=5 if V10CRAFT else 0, gr_from=5 if V10CRAFT else 0, soft_vel=0.34 if V11CRAFT else 0.56, susp=(10, 11) if V11CRAFT else ())
    if STAIR: shepard(b, 14, unit=E8)
    if V11CRAFT:
        drum("cym", "c", bar(b), 0.72)
        for _i, (_p1, _p2) in enumerate((("E4", "B4"), ("F#4", "C#5"), ("G#4", "D#5"), ("A#4", "F5"))):
            if not (V16CRAFT and _i < 2): drum("kick", "k", bar(b + _i), 0.36 if V12CRAFT else 0.50)
            if _i % 2 == 0:
                for _k in (0, 2, 4, 6, 8, 10): drum("ride", "rb" if _k == 0 else "rd", bar(b + _i) + _k * 2 / 3, (0.30 if _k == 0 else 0.22) if V12CRAFT else (0.42 if _k == 0 else 0.30))
                note("cl", bar(b + _i), 2.8, _p1, 0.32 if V12CRAFT else 0.48); note("cr", bar(b + _i) + 3.5, 2.8, _p2, 0.30 if V12CRAFT else 0.46)
            else:
                drum("ride", "rb", bar(b + _i), 0.28 if V12CRAFT else 0.38)
                for _k in (1, 5, 9): drum("toms", "t2" if _k != 9 else "ft", bar(b + _i) + _k * 2 / 3, 0.30 if V12CRAFT else 0.42)
                if not (V16CRAFT and _i < 2):
                    for _k in (3, 7): drum("hat", "h", bar(b + _i) + _k * 2 / 3, 0.24 if V12CRAFT else 0.34)
                note("cr", bar(b + _i), 2.8, _p2, 0.32 if V12CRAFT else 0.48); note("cl", bar(b + _i) + 3.5, 2.8, _p1, 0.30 if V12CRAFT else 0.46)
        (pick32(b + 3, 2, 0.64) if V19CRAFT else fill(b + 3, vel=0.72))
        if V14CRAFT:
            if V17CRAFT:
                for _k, _wp in enumerate(("E4,B4", "B4,F#5", "F#4,C#5", "C#5,G#5", "G#4,D#5", "D#5,A#5", "A#4,F5", "F5,C6")):
                    if _k % 2 == 0: note("cl", bar(b + _k) + 2 / 3, 1.3, _wp, 0.40); note("cl", bar(b + _k) + 4 / 3, 1.2, tr(_wp, 12), 0.36)
                    else: note("cr", bar(b + _k) + 11 / 3, 1.3, _wp, 0.40); note("cr", bar(b + _k) + 14 / 3, 1.2, tr(_wp, -12), 0.36)
            for _j in (4, 5):
                drum("kick", "k", bar(b + _j), 0.76); drum("kick", "k", bar(b + _j) + 3.5, 0.66)
                if not (V17CRAFT and _j == 4): drum("snare", "ss", bar(b + _j) + 4.0, 0.70)
                for _q in (0, 2, 4, 6): drum("ride", "rb" if _q == 0 else "rd", bar(b + _j) + _q, 0.46 if _q == 0 else 0.34)
            groove_c(b + 6, 2, vel=0.96, three2=True); fill(b + 7, vel=0.78)
        else:
            groove_c(b + 4, 4, vel=0.92, three2=True); fill(b + 7, vel=0.76)
        if V12CRAFT:
            for _i, (_rt, _mp) in enumerate((("E3", "E4,B4"), ("F#3", "F#4,C#5"), ("G#3", "G#4,D#5"), ("A#3", "A#4,F5"))):
                if not (V14CRAFT and _i < 2):
                    org_fifth(bar(b + 4 + _i) + 4.0, 2.9, _rt, 0.46); note("mel", bar(b + 4 + _i) + 4.0, 2.9, _mp, 0.46)
                    if V17CRAFT and _i == 3: note("cl", bar(b + 7), 3.4, "A#4,F5", 0.46)
                    if V18CRAFT and _i == 3:
                        note("choir", bar(b + 7), 3.4, "A#3,F4", 0.46); note("cr", bar(b + 7) + 11 / 3, 3.2, "A#5,F6", 0.46)
        if V18CRAFT:
            for _itw, (_w1, _w2, _wo) in enumerate((("F#4,C#5", "C#5,G#5", "C#3"), ("C#5,G#5", "G#5,D#6", "G#3"), ("G#4,D#5", "D#5,A#5", "D#3"), ("D#5,A#5", "A#5,F6", "A#3"))):
                if _itw % 2 == 0:
                    note("cl", bar(b + 4 + _itw), 2.2, _w1, 0.54); org_fifth(bar(b + 4 + _itw) + 10 / 3, 2.8, _wo, 0.50)
                else:
                    note("cr", bar(b + 4 + _itw) + 11 / 3, 2.4, _w2, 0.54); note("choir", bar(b + 4 + _itw) + 11 / 3, 2.8, tr(_w1, -12), 0.46)
            for _ih12 in (7, 11):
                for _k12 in range(int(round(7 * 1.5))): drum("hat", "h", bar(b + _ih12) + _k12 * 2 / 3 + 1 / 3, 0.34)
            drum("toms", "t2", bar(b + 5) + 16 / 3, 0.56); drum("toms", "ft", bar(b + 5) + 6.0, 0.64); drum("toms", "ft2", bar(b + 5) + 20 / 3, 0.70)
        (cell12(bar(b + 9), 1, vel=0.60) if V19CRAFT else cell12(bar(b + 8), 2, vel=0.60))
        for _i, (_rt, _mp) in enumerate((("G#3", "G#3,D#4"), ("A#3", "A#3,F4"))):
            if not (V19CRAFT and _i == 0): drum("ride", "rb", bar(b + 8 + _i), 0.46); drum("ride", "rd", bar(b + 8 + _i) + 3.5, 0.34)
            if not (V16CRAFT and _i == 0): drum("kick", "k", bar(b + 8 + _i), 0.62)
            org_fifth(bar(b + 8 + _i), BAR * 0.985, _rt, 0.34 if (V19CRAFT and _i == 0) else 0.56); note("choir", bar(b + 8 + _i), BAR * 0.985, _mp, 0.32 if (V19CRAFT and _i == 0) else 0.54)
            if not (V19CRAFT and _i == 0):
                note("cl", bar(b + 8 + _i), 2.8, _mp, 0.48); note("cr", bar(b + 8 + _i) + 3.5, 3.2, tr(_mp, 12), 0.46)
            if V17CRAFT and _i == 1: note("mel", bar(b + 9) + 11 / 3, 3.2, "A#3,F4", 0.38)
            if V18CRAFT and _i == 0: note("cl", bar(b + 8) + 2 / 3, 1.3, "G#5,D#6", 0.42)
            if V18CRAFT and _i == 1: note("cr", bar(b + 9) + 11 / 3, 1.3, "A#5,F6", 0.42)
        (pick32(b + 9, 2, 0.66) if V19CRAFT else fill(b + 9))
        groove_c(b + 10, 2, vel=1.0, three2=True); cell12(bar(b + 10), 2, vel=0.58)
        for _i, (_rt, _mp, _wc) in enumerate((("C3", "C4,G4", "C2,G2,C3"), ("D3", "D4,A4", "D2,A2,D3"))):
            org_fifth(bar(b + 10 + _i), 3.3 if V17CRAFT else BAR * 0.985, _rt, 0.56); note("mel", bar(b + 10 + _i) + (11 / 3 if V17CRAFT else 0.0), 3.2 if V17CRAFT else BAR * 0.985, _mp, 0.52)
            if V17CRAFT and _i == 1:
                note("choir", bar(b + 11) + 11 / 3, 3.2, "D4,A4", 0.46); note("cr", bar(b + 11) + 11 / 3, 3.2, "D5,A5", 0.46)
            for _w in ("wl", "wr"): note(_w, bar(b + 10 + _i) + RND[_w].gauss(0, 0.004), BAR * 0.985, _wc, 0.80)
    elif V10CRAFT:
        drum("cym", "c", bar(b), 0.84)
        cell12(bar(b), 4, vel=0.62)
        for _i, (_p1, _p2) in enumerate((("E4", "B4"), ("F#4", "C#5"), ("G#4", "D#5"), ("A#4", "F5"))):
            for _k in range(int(round(7 * 1.5))):
                _tk = bar(b + _i) + _k * 2 / 3
                if _k % 3 == 0: drum("kick", "k", _tk, 0.74)
                drum("ride", "rb" if _k % 3 == 0 else "rd", _tk, 0.48 if _k % 3 == 0 else 0.34)
            note("cl", bar(b + _i), 2.8, _p1, 0.48); note("cr", bar(b + _i) + 3.5, 2.8, _p2, 0.48)
        fill(b + 3)
        groove_c(b + 4, 8, three2=True); fill(b + 5)
        cell12(bar(b + 6), 6, vel=0.52)
        for _i in range(6, 12):
            _rt = ("E3", "F#3", "G#3", "A#3", "C3", "D3")[_i - 6]
            _mp = ("E3,B3", "F#3,C#4", "G#3,D#4", "A#3,F4", "C4,G4", "D4,A4")[_i - 6]
            if _i % 2 == 0:
                org_fifth(bar(b + _i), 3.3, _rt, 0.48)
                note("mel", bar(b + _i) + 3.5, 3.3, _mp, 0.48)
            else:
                note("cl", bar(b + _i), 2.8, _mp, 0.52)
                org_fifth(bar(b + _i) + 3.5, 3.3, _rt, 0.50)
                note("cr", bar(b + _i) + 3.5, 3.2, tr(_mp, 12), 0.48)
    elif V3GROOVE:
        groove_c(b, 12, three2=True)
    else:
        groove_c(b, 12)
    if V9CRAFT and not V10CRAFT:
        for _i in range(12):
            if _i % 2 == 1:
                note("cl", bar(b + _i), 1.4, "E5", 0.44); note("cr", bar(b + _i) + 3.0, 1.4, "B5", 0.44); org_fifth(bar(b + _i), BAR * 0.985, "E3", 0.36)

    # ---- verse 2: the hook on the bass ------------------------------------------------------------------------
    b = section("verse2", 12)
    drum("cym", "c", bar(b), 0.8)
    tune("bass", bar(b), HOOK, 0.9, shift=-12); tune("bass", bar(b + 4), HOOK, 0.92, shift=-12)
    ARP = {"E": ["E3", "B3", "E4", "G4", "B4", "G4", "E4"], "D": ["D3", "A3", "D4", "E4", "A4", "E4", "D4"], "C": ["C3", "G3", "C4", "E4", "G4", "E4", "C4"]}
    if V4RHYTHM:
        chs = ["E", "D", "E", "C"] * 2
        for k in range(int(round(8 * 7 * 1.5))):  # 84 strokes across 8 bars of 7/4 = 21-against-14 (3:2) stereo clean arpeggio
            tk = bar(b) + k * 2 / 3; bi = int((tk - bar(b)) // 7); bo = (tk - bar(b)) % 7
            if V11CRAFT and bi < 4: continue
            if V10CRAFT and ((bi % 2 == 0 and bo >= 3.5) or (bi % 2 == 1 and bo < 3.5)):
                note("cl" if k % 2 == 0 else "cr", tk, (2 / 3) * 1.6, tr(ARP[chs[bi]][k % 7], 12), 0.50 if k % 3 == 0 else 0.38)
                if k % 3 == 1: drum("toms", "t2", tk, 0.42)
                continue
            p = tr(ARP[chs[bi]][k % 7], 12) if (V9CRAFT and bi % 2 == 1 and k % 7 in (0, 3)) else ARP[chs[bi]][k % 7]
            note("cl" if k % 2 == 0 else "cr", tk, (2 / 3) * 1.85, p, 0.56 if k % 3 == 0 else 0.44)
            if bi >= 4 and k % 2 == 0: drum("ride", "rd", tk, 0.50 if k % 3 == 0 else 0.40)
            if k % 3 == 0: drum("kick", "k", tk, 0.68)
        for i in range(8):
            t = bar(b + i)
            if V11CRAFT and i < 4:
                _vc = ("E3,B3,E4", "D3,A3,D4", "E3,B3,E4", "C3,G3,C4")[i]
                if V12CRAFT:
                    _hb = ([("E5,B5", "F#5,B5,D6"), ("D5,A5", "E5,A5,B5"), ("E5,B5", "G5,D6,A6"), ("C5,G5", "D5,G5,B5")] if V18CRAFT else [("E5,B5", "B5,E6"), ("D5,A5", "A5,D6"), ("E5,B5", "G5,D6"), ("C5,G5", "G5,C6")])[i]
                    note("cl" if i % 2 == 0 else "cr", t, 3.8, _hb[0], 0.44)
                    note("cr" if i % 2 == 0 else "cl", t + 4.0, 2.8, _hb[1], 0.40)
                    if not (V14CRAFT or (V13CRAFT and i < 2)):
                        for _k in (1, 4, 7, 10): drum("hat", "h", t + _k * 2 / 3, 0.28)
                    if V13CRAFT and not (V17CRAFT and i == 0):
                        if V17CRAFT:
                            note("choir", t + (11 / 3 if i % 2 == 1 else 0.0), 3.2 if i % 2 == 1 else 3.6, ("E4,B4", "D4,A4", "E4,B4", "C4,G4")[i], 0.42)
                        else:
                            note("choir", t, BAR * 0.98, ("E4,B4", "D4,A4", "E4,B4", "C4,G4")[i], 0.40)
                    if V17CRAFT and i >= 2: drum("ride", "rb", t, 0.34)
                else:
                    note("cl" if i % 2 == 0 else "cr", t, BAR * 0.98, _vc, 0.46)
                    note("choir", t, BAR * 0.99, _vc.rsplit(",", 1)[0], 0.42)
                    if i % 2 == 0: drum("ride", "rb", t, 0.36)
                continue
            if i >= 4:
                for e in (0, 6): drum("ride", "rb", t + e * E8, 0.5)
            for e in ((2, 9) if (V9CRAFT and i % 2 == 1) else (4, 12)): drum("snare", "ss", t + e * E8, 0.7)
            if V9CRAFT and i % 2 == 1:
                drum("toms", "ft", t + 3.5, 0.52); drum("snare", "g", t + 5.0, 0.52); drum("kick", "k", t + 5.5, 0.60)
    else:
        for i, ch in enumerate(["E", "D", "E", "C"] * 2):
            for e in range(14):
                p = ARP[ch][e % 7]
                note("cl" if e % 2 == 0 else "cr", bar(b + i) + e * E8, E8 * 1.9, p, 0.5 + (0.08 if e % 7 == 0 else 0))
        for i in range(8):
            t = bar(b + i)
            for e in range(0, 14, 2): drum("ride", "rd", t + e * E8, 0.5)
            for e in (0, 6): drum("ride", "rb", t + e * E8, 0.5)
            for e in (0, 3, 6, 9): drum("kick", "k", t + e * E8, 0.66)
            for e in (4, 12): drum("snare", "ss", t + e * E8, 0.7)
    if V7CRAFT:
        for i, rt in enumerate(("E3", "D3", "E3", "C3")): org_fifth(bar(b + 4 + i), 3.8 if (V17CRAFT and i >= 2) else BAR * 0.985, rt, 0.42)
        (cell12(bar(b + 6), 2, vel=0.46) if V14CRAFT else cell12(bar(b + 4), 4, vel=0.44))
        if V17CRAFT:
            for _i, _mp in enumerate(("E3,B3", "C3,G3")): note("mel", bar(b + 6 + _i) + 11 / 3, 3.2, _mp, 0.40)
        if V18CRAFT:
            for _iv2, (_u1, _u2) in enumerate((("E4,B4", "G4,D5,A5"), ("D4,A4", "F#4,B4,E5"), ("E4,B4", "C5,G5,D6"), ("C4,G4", "D5,A5,E6"))):
                if _iv2 % 2 == 0:
                    note("cl", bar(b + 4 + _iv2), 2.2, _u1, 0.54); note("mel", bar(b + 4 + _iv2) + 11 / 3, 2.8, _u2, 0.48)
                else:
                    note("cr", bar(b + 4 + _iv2) + 11 / 3, 2.4, _u2, 0.54); note("choir", bar(b + 4 + _iv2) + 11 / 3, 2.8, tr(_u1, -12), 0.46)
    (pick32(b + 7, 3, 0.66) if V19CRAFT else fill(b + 7))
    if V12CRAFT:
        cell12(bar(b + 8), 4, vel=0.60)
        for _i, (_rt, _mp, _br) in enumerate((("C3", "C4,G4", "C2"), ("D3", "D4,A4", "D2"), ("G2", "G3,D4", "G1"), ("E3", "E4,B4", "E1"))):
            _ti = bar(b + 8 + _i)
            note("bass", _ti, 4.0 * 0.96, _br, 0.78); note("bass", _ti + 4.0, 3.0 * 0.96, tr(_br, 7), 0.74)
            org_fifth(_ti, 4.0 * 0.97, _rt, 0.54 + 0.03 * _i)
            note("choir", _ti + 4.0, 3.0 * 0.97, _mp, 0.54 + 0.03 * _i)
            note("cl" if _i % 2 == 0 else "cr", _ti + (3.5 if (V15CRAFT and _i % 2 == 1) else 0.0), 3.3 if V15CRAFT else 3.5, tr(_mp, 12), 0.50 if V15CRAFT else 0.48)
            if V16CRAFT and _i >= 2: note("cr" if _i % 2 == 0 else "cl", _ti + (3.5 if _i % 2 == 0 else 0.0), 3.2, ("G5,D6", "E5,B5")[_i - 2], 0.44)
            if V17CRAFT and _i == 3: note("mel", _ti + 11 / 3, 3.2, "E4,B4", 0.42)
            if V18CRAFT:
                _vc1 = ("C4,G4", "D4,A4", "G4,D5", "A4,E5")[_i]
                _vc2 = ("G5,B5,D6", "A5,E6,F#6", "D5,A5,B5", "E5,B5,G6")[_i]
                if _i % 2 == 0:
                    note("cl", _ti + 2 / 3, 2.0, _vc1, 0.54); note("mel", _ti + 11 / 3, 2.8, _vc2, 0.48)
                else:
                    note("cr", _ti + 11 / 3, 2.4, _vc2, 0.54); note("choir", _ti + 11 / 3, 2.8, tr(_vc1, -12), 0.46)
            drum("snare", "ss", _ti + 4.0, 0.74)
            for _k in range(int(round(7 * 1.5))):
                _tk = _ti + _k * 2 / 3
                if _k % 3 == 0: drum("kick", "k", _tk, 0.74)
                if _k % 2 == 0: drum("ride", "rb" if _k == 0 else "rd", _tk, 0.48 if _k == 0 else 0.34)
    elif V10CRAFT:
        riff(b + 8, [RIFF_A, RIFF_B], gtrs=("gl",), vel=0.80, gallop=True, prog2=(3, 7) if V18CRAFT else None)
        for _i in (8, 9):
            drum("kick", "k", bar(b + _i), 0.78); drum("kick", "k", bar(b + _i) + 3.0, 0.70); drum("snare", "s", bar(b + _i) + 4.0, 0.80)
            for _q in (0, 2, 4, 6): drum("hat", "h", bar(b + _i) + _q, 0.56)
        fill(b + 9)
        riff(b + 10, [RIFF_G, RIFF_G], vel=0.88, gallop=True, prog2=(10, 5) if V18CRAFT else None); groove_a(b + 10, 2, double=True, three2=V3GROOVE)
    else:
        riff(b + 8, [RIFF_A, RIFF_B, RIFF_G, RIFF_G], vel=0.86, gallop=True); groove_a(b + 8, 4, double=True, three2=V3GROOVE)
    tune("lead", bar(b + 10), [PH_A, PH_C], 0.8)
    fill(b + 11, long=True)
    # ---- chorus 2 ---------------------------------------------------------------------------------------------
    b = section("chorus2", 12)
    if V7CRAFT:
        if V12CRAFT:
            chords(b, 4, vel=0.82, walls=False, chug=False, bass=False, mel=False, org=True, drums=False, prog=True, breath=True)
            drum("cym", "c", bar(b), 0.76)
            for _i in range(4):
                _ti = bar(b + _i)
                for _nm, _bt in CHORDS[_i % 4]:
                    note("bass", _ti, _bt * 0.98, BASSROOT[_nm], 0.78)
                    note("cl" if _i % 2 == 0 else "cr", _ti, _bt * 0.96, TRIAD[_nm], 0.48)
                    if V17CRAFT and _i == 2: note("choir", _ti + 11 / 3, 3.2, tr(TRIAD[_nm], -12), 0.38)
                    if V17CRAFT and _i == 3 and _nm == "A":
                        note("choir", _ti, _bt * 0.98, tr(TRIAD[_nm], -12), 0.38)
                        if V18CRAFT:
                            fill32(b + 3, vel=0.66)
                    _ti += _bt
                if not (V13CRAFT and _i < 2): drum("kick", "k", bar(b + _i), 0.68)
                if not (V15CRAFT and _i < 2): drum("snare", "ss", bar(b + _i) + 4.0, 0.66)
                for _q in ((0, 3.0, 5.5) if _i % 2 == 0 else (0, 2.0, 4.5, 6.0)): drum("ride", "rb" if _q == 0 else "rd", bar(b + _i) + _q, 0.42 if _q == 0 else 0.30)
            chords(b + 4, 4, chug=False, pick=True, roll=None, three2=V3GROOVE, org=True, prog=True, breath=True)
            if V16CRAFT: cell12(bar(b + 6), 2, vel=0.52)
            if V17CRAFT:
                for _ci, _cp in enumerate((("G4,B4,D5", "A4,E5,F#5", "B4,F#5,G5", "D5,A5,B5") if V18CRAFT else ("E4,B4", "D5,A5", "G4,D5", "A4,E5"))):
                    if _ci % 2 == 0: note("cl", bar(b + 4 + _ci) + 2 / 3, 1.3, _cp, 0.42 if V18CRAFT else 0.40)
                    else:
                        note("cr", bar(b + 4 + _ci) + 11 / 3, 1.3, _cp, 0.42 if V18CRAFT else 0.40)
                        if V18CRAFT:
                            for _k2 in range(int(round(7 * 1.5))): drum("hat", "h", bar(b + 4 + _ci) + _k2 * 2 / 3 + 1 / 3, 0.34)
                note("choir", bar(b + 7) + 11 / 3, 3.2, "E3,A3,C4", 0.44)
        else:
            chords(b, 4, walls=not V10CRAFT, pick=True, roll=None, three2=V3GROOVE, prog=True)
            chords(b + 4, 4, pick=True, roll=None, three2=V3GROOVE, org=True, prog=True)
    else:
        chords(b, 8, pick=True, roll=None, three2=V3GROOVE)
    tune("lead", bar(b), HOOK, 0.88, shift=12); tune("lead", bar(b + 4), HOOK, 0.9, shift=12)
    if CANON: answer(bar(b), 3, ANSVEL, cut=1); answer(bar(b + 4), 2, ANSVEL)   # v2: the answer three beats behind, then two
    fill(b + 7, long=True)
    riff(b + 8, [RIFF_4A, RIFF_4D, RIFF_5G, RIFF_B] if V12CRAFT else [RIFF_A, RIFF_B, RIFF_A, RIFF_B], vel=0.88, gallop=True, prog2=(3, 5, 10, 7) if V18CRAFT else None); groove_a(b + 8, 4, double=True, three2=V3GROOVE)
    for i in range(8, 12):
        _mc = ("C4,E4,G4", "D4,F#4,A4", "D4,G4,B4", "E4,B4")[i - 8] if V10CRAFT else "E4,B4"
        _oc = ("C3", "D3", "G2", "E3")[i - 8] if V10CRAFT else "E3"
        if V15CRAFT and i < 10:
            note("mel", bar(b + i), 3.4, _mc, 0.48); org_fifth(bar(b + i) + 3.5, 3.4, _oc, 0.50)
            if V18CRAFT and i == 8: note("cl", bar(b + i) + 2 / 3, 1.3, "C5,G5", 0.44); note("cl", bar(b + i) + 4 / 3, 1.2, "G5,C6", 0.40)
            if V18CRAFT and i == 9: note("cr", bar(b + i) + 11 / 3, 1.3, "D5,A5", 0.44); note("cr", bar(b + i) + 14 / 3, 1.2, "A5,D6", 0.40)
        else:
            note("mel", bar(b + i), 3.4 if V17CRAFT else BAR * 0.99, _mc, 0.48 if V10CRAFT else 0.45)
            if V6CRAFT: org_fifth(bar(b + i) + (11 / 3 if V17CRAFT else 0.0), 3.2 if V17CRAFT else BAR * 0.985, _oc, 0.50)
            if V15CRAFT: note("cl" if i % 2 == 0 else "cr", bar(b + i) + (11 / 3 if V17CRAFT else 3.5), 3.2, ("G5,D6", "E5,B5")[i - 10], 0.48)
            if V17CRAFT and i == 11: note("choir", bar(b + i) + 11 / 3, 3.2, "E3,B3", 0.44)
    if V6CRAFT:
        for i, ph in enumerate([[("E5", 1.5), ("B5", 2.5), ("A5", 1), ("G5", 2)], [("F#5", 1.5), ("B5", 2.5), ("A5", 1), ("E5", 2)],
                                [("G5", 1.5), ("D6", 2.5), ("B5", 1), ("A5", 2)], [("B5", 2), ("E6", 2), ("B5", 1.5), ("E5", 1.0)]]):
            t_c = bar(b + 8 + i)
            for p_, d_ in ph: note("lead", t_c, d_ * 0.95, p_, 0.84); t_c += d_
    drum("snare", "s", bar(b + 11) + 6.5, 0.95)
    # ---- the middle -------------------------------------------------------------------------------------------
    b = section("middle", 18)
    drum("cym", "c", bar(b), 0.7)
    if V11CRAFT:
        for i in range(6):
            _br = ("D1", "C2", "G1", "A1", "C2", "D1")[i]
            _mp = ("D3,A3,D4", "C3,G3,C4", "G3,D4", "A3,E4", "C4,G4", "D4,A4")[i]
            _or = ("D3", "C3", "G2", "A2", "C3", "D3")[i]
            if not V12CRAFT: note("bass", bar(b + i), BAR * 0.995, _br, 0.60)
            if V12CRAFT:
                _ow = [("D4", "A4"), ("G2", "D4"), ("C3", "G4"), ("D4", "A4"), ("A2", "E5"), ("D4", "A4")][i]
                _wv = (0.36, 0.38, 0.44, 0.46, 0.54, 0.58)[i] if V16CRAFT else 0.54
                _w2 = (0.30, 0.32, 0.38, 0.40, 0.48, 0.52)[i] if V16CRAFT else 0.46
                note("wolf", bar(b + i), BAR * 0.98, _ow[0], _wv)
                note("wolf2", bar(b + i) + (0.0 if i % 2 == 0 else 4.0), (BAR if i % 2 == 0 else 3.0) * 0.97, _ow[1], _w2, bend=round(FIFTH, 5))
            elif i % 2 == 0:
                note("choir", bar(b + i), BAR * 0.995, _mp, 0.54); note("mel", bar(b + i), BAR * 0.995, _mp, 0.50)
                drum("kick", "k", bar(b + i), 0.60); drum("ride", "rb", bar(b + i), 0.42); drum("snare", "ss", bar(b + i) + 4.0, 0.54)
            else:
                org_fifth(bar(b + i), BAR * 0.985, _or, 0.54)
                note("cr", bar(b + i) + 4.0, 2.8, "C5,G5", 0.48)
                if not V12CRAFT:
                    drum("toms", "ft", bar(b + i) + 1.0, 0.54); drum("kick", "k", bar(b + i) + 4.0, 0.58)
    elif V10CRAFT:
        for i in range(6):
            _br = ("D1", "C2", "G1", "A1", "C2", "D1")[i]
            _mp = ("D3,A3,D4", "C3,G3,C4", "G3,D4", "A3,E4", "C4,G4", "D4,A4")[i]
            _or = ("D3", "C3", "G2", "A2", "C3", "D3")[i]
            note("bass", bar(b + i), 3.4 if i % 2 == 0 else BAR * 0.995, _br, 0.58)
            if i % 2 == 0:
                note("choir", bar(b + i), 3.4, _mp, 0.46)
                note("mel", bar(b + i) + 3.5, 3.4, _mp, 0.46)
                drum("kick", "k", bar(b + i), 0.62); drum("ride", "rb", bar(b + i) + 2.0, 0.44); drum("snare", "ss", bar(b + i) + 4.5, 0.58)
            else:
                org_fifth(bar(b + i), 3.4, _or, 0.48)
                for e, p, ln in ((8, "C5", 3), (11, "G5", 3)): note("cr", bar(b + i) + e * E8, ln * E8 * 0.98, p, 0.48)
                drum("toms", "ft", bar(b + i) + 1.0, 0.56); drum("toms", "t2", bar(b + i) + 3.5, 0.56); drum("kick", "k", bar(b + i) + 5.0, 0.62)
        cell12(bar(b), 3, vel=0.56); cell12(bar(b + 4), 2, vel=0.60)
    else:
        for i in range(6):                                                      # ONE again
            note("bass", bar(b + i), BAR * 0.995, "E1", 0.5)
            tune("cl", bar(b + i), PROTO1, 0.5, gate=0.98)
            for e, p, ln in (((8, "B5", 3), (11, "E5", 3)) if i % 2 else ((8, "E5", 3), (11, "B5", 3))): note("cr", bar(b + i) + e * E8, ln * E8 * 0.98, p, 0.45)
            note("mel", bar(b + i), BAR * 0.995, "E3,B3" if i < 3 else "E3,B3,E4", 0.35 + 0.03 * i)
            if V9CRAFT and i % 2 == 1:
                org_fifth(bar(b + i), BAR * 0.985, "E3", 0.34 + 0.04 * i)
                drum("kick", "k", bar(b + i), 0.56); drum("ride", "rb", bar(b + i) + 3.0, 0.42)
        cell12(bar(b), 7, vel=0.6)
    # the hook against itself at 3 to 2: 42 beats; the lead's four phrases at one and a half times the length, the bass's six at its own
    tune("lead", bar(b + 6), HOOK, 0.8, scale=1.5, gate=0.98)
    tune("bass", bar(b + 6), HOOK + [PH_A, PH_B], 0.88, shift=-12)
    if V10CRAFT:
        cell12(bar(b + 6), 2, vel=0.64); cell12(bar(b + 9), 3, vel=0.66)
        for i in range(6, 12):
            t = bar(b + i); idx = i - 6
            _or = ["E3", "D3", "G2", "C3", "A2", "D3"][idx]
            _mp = ["E3,B3,E4", "D3,A3,D4", "G3,D4", "C3,G3,C4", "A3,E4", "D3,A3,D4"][idx]
            if idx % 2 == 0:
                org_fifth(t, 3.4, _or, 0.46); note("mel", t + 3.5, 3.4, _mp, 0.46)
                if V18CRAFT and idx % 2 == 1:
                    _mb2 = ("A4,E5", "E5,B5", "E5,B5")[idx // 2]
                    note("cr", t + 11 / 3, 2.4, _mb2, 0.44)
                drum("kick", "k", t, 0.76 if V12CRAFT else 0.70); drum("ride", "rb", t + 2.0, 0.48 if V12CRAFT else 0.46); drum("snare", "s" if V12CRAFT else "ss", t + 4.0, 0.82 if V12CRAFT else 0.66)
            else:
                if not V12CRAFT: note("cl", t, 2.8, _mp, 0.50)
                else: note("choir", t, 2.8, _mp, 0.50)
                org_fifth(t + 3.5, 3.4, _or, 0.48)
                if V19CRAFT: note("cr", t + 11 / 3, 2.4, ("A4,E5", "E5,B5", "B5,E6")[idx // 2], 0.44)
                drum("kick", "k", t + 1.5, 0.74 if V12CRAFT else 0.68); drum("snare", "s" if V12CRAFT else "ss", t + 3.0, 0.82 if V12CRAFT else 0.66); drum("toms", "ft", t + 5.5, 0.68 if V12CRAFT else 0.64)
            if V12CRAFT and not (V15CRAFT and idx < 2):
                _gp = ["E2", "D2", "G2", "C2", "A2", "D2"][idx]
                for _k in range(int(round(7 * 1.5))):
                    _tk = t + _k * 2 / 3
                    if _k % 3 == 0:
                        for _g in ("gl", "gr"): note(_g, _tk, (2 / 3) * 0.92, f"{_gp},{tr(_gp, 7)}", 0.74)
                    elif _k % 3 == 1:
                        for _g in ("gl", "gr"): note(_g, _tk, (2 / 3) * 0.78, _gp, 0.58, pm=PM)
                    if _k % 2 == 1 and not (V16CRAFT and idx < 4): drum("hat", "h", _tk, 0.44)
    else:
        cell12(bar(b + 6), 7, vel=0.66)
        for i in range(6, 12):
            t = bar(b + i)
            if V8CRAFT:
                drum("ride", "rb", t, 0.44)
                org_fifth(t, BAR * 0.985, ["E3", "D3", "E3", "C3", "E3", "D3"][i - 6], 0.44)
            else:
                for e in range(0, 14, 2): drum("ride", "rd", t + e * E8, 0.45)
            drum("kick", "k", t, 0.66)
            if V9CRAFT and i % 2 == 1:
                drum("snare", "ss", t + 3.0, 0.60); drum("kick", "k", t + 4.5, 0.62); drum("toms", "ft", t + 6.0, 0.58)
            note("mel", t, BAR * 0.995, ["E3,B3,E4", "D3,A3,D4", "E3,B3,E4", "C3,G3,C4", "E3,B3,E4", "D3,A3,D4"][i - 6], 0.42)
    chords(b + 12, 6, vel=0.74, walls=True, chug=False, drums=False, org=V6CRAFT)        # the chords rise; the toms at 4 against 3
    (cell43(bar(b + 14), 5, vel=0.72, swell=lambda x: 0.72 + 0.28 * x) if V14CRAFT else cell43(bar(b + 12), 7, vel=0.7, swell=lambda x: 0.7 + 0.3 * x))
    if V4RHYTHM:
        for k in range(int(round(6 * 7 * 1.5))):
            tk = bar(b + 12) + k * 2 / 3; prog = k / (6 * 7 * 1.5)
            if k % 2 == 0 and not (V14CRAFT and tk < bar(b + 14) - 1e-6): drum("kick", "k", tk, 0.62 + 0.25 * prog)
            if tk >= bar(b + 15) - 1e-6:
                drum("snare", "s" if k % 3 == 0 else "g", tk, 0.45 + 0.35 * ((tk - bar(b + 15)) / (3 * 7)))
    else:
        for i in range(12, 18):
            t = bar(b + i)
            for q in range(7): drum("kick", "k", t + q, 0.6 + 0.05 * (i - 12))
            if i >= 15:
                for e in range(14): drum("snare", "s" if e % 2 == 0 else "g", t + e * E8, 0.45 + 0.03 * (i - 15) * 2 + 0.02 * e)
    tune("cl", bar(b + 12), [PH_A, PH_B, PH_A, PH_C, PH_A, PH_B], 0.6, gate=0.98)
    if V9CRAFT:
        for _i in range(12, 18):
            if _i % 2 == 1 and not (V14CRAFT and _i == 13):
                for _q in (0, 2, 4, 6): drum("ride", "rb", bar(b + _i) + _q, 0.46)
                note("cr", bar(b + _i), 2.5, "E5,B5", 0.44)
    if V17CRAFT:
        note("choir", bar(b + 16) + 11 / 3, 3.2, "C3,E3,G3", 0.40); note("choir", bar(b + 17) + 11 / 3, 3.2, "D3,F#3,A3", 0.44)
    if V19CRAFT:
        note("choir", bar(b + 12), 4.0, "C3,E3,G3", 0.44); note("cr", bar(b + 13) + 10 / 3, 2.6, "D5,A5", 0.42)
    fill(b + 17, long=True)
    # ---- the solo ---------------------------------------------------------------------------------------------
    b = section("solo", 12)
    if V5ARCH:
        # First half (bars 1-6, 18.7 s): sparse legato space -> pure 3:2 t1-org + mellotron + sustained bass + sparse half-time kick/snare/ride under lyrical lead!
        chords(b, 6, vel=0.76, walls=False, chug=False, bass=False, mel=not V18CRAFT, org=True, drums=False)
        if V18CRAFT:
            for _is in range(6):
                _ts = bar(b + _is)
                for _sn, _sb in CHORDS[_is % 4]:
                    if _sb == 7:
                        note("mel", _ts, 3.4, TRIAD[_sn], 0.45); note("mel", _ts + 11 / 3, 3.2, {"C": "G4,B4,D5", "D": "A4,E5,B5", "E": "B4,D5,F#5"}[_sn], 0.45)
                    else:
                        note("mel", _ts, _sb * 0.98, TRIAD[_sn], 0.45)
                    _ts += _sb
        for i in range(6):
            ti = bar(b + i)
            for name, beats in CHORDS[i % 4]:
                note("bass", ti, beats * 0.98, BASSROOT[name], 0.76); ti += beats
            if i == 0: drum("cym", "c", bar(b + i), 0.75)
            if not (V13CRAFT and i < 2):
                drum("kick", "k", bar(b + i), 0.72); drum("kick", "k", bar(b + i) + 4.0, 0.62)
                drum("snare", "ss", bar(b + i) + (1.5 if (V9CRAFT and i % 2 == 1) else 3.0), 0.70)
                for q in (0, 2, 4, 6): drum("ride", "rb" if q == 0 else "rd", bar(b + i) + q, 0.42)
            if V9CRAFT and i % 2 == 1 and not (V14CRAFT and i < 2):
                drum("toms", "ft", bar(b + i) + 2.5, 0.50); drum("snare", "g", bar(b + i) + 5.0, 0.50); drum("kick", "k", bar(b + i) + 5.5, 0.58)
            if V11CRAFT and i >= 2:
                _sp = ("C4,G4,C5", "D4,A4,D5", "E4,B4,E5", "G4,D5,A4")[i % 4]
                if V12CRAFT:
                    note("cl" if i % 2 == 0 else "cr", bar(b + i), 4.0 * 0.97, _sp, 0.40)
                    note("cr" if i % 2 == 0 else "cl", bar(b + i) + 4.0, 3.0 * 0.97, tr(_sp, 7 if V18CRAFT else 12), 0.38)
                else:
                    note("cl" if i % 2 == 0 else "cr", bar(b + i), BAR * 0.98, _sp, 0.40)
                if V16CRAFT and i >= 4:
                    drum("toms", "t2", bar(b + i) + 3.5, 0.42); drum("toms", "ft", bar(b + i) + 5.5, 0.46)
                if V17CRAFT and i == 5: note("cr", bar(b + i) + 11 / 3, 3.2, "A5,D6", 0.46)
            elif V8CRAFT and i >= 2:
                _sp = [("C4", "G4", "C5"), ("D4", "A4", "D5"), ("E4", "B4", "E5"), ("G4", "D5", "A4")][i % 4]
                for _k in range(int(round(7 * 1.5))):
                    note("cl" if _k % 2 == 0 else "cr", bar(b + i) + _k * 2 / 3, (2 / 3) * 1.6, _sp[_k % 3], 0.34 + 0.03 * (i - 2))
        # Second half (bars 7-12, 18.7 s): full heavy band + pure 3:2 t1-org + double-kick roll (from bar 9) + pure-fifth lead2 harmony on bars 11-12!
        chords(b + 6, 6, vel=0.86, walls=not V12CRAFT, chug=True, org=True, pick=True, roll=(4 if V15CRAFT else 2), three2=V3GROOVE, prog=True, breath=V12CRAFT)
        if V17CRAFT:
            if V18CRAFT:
                for _si, (_s1, _s2) in enumerate((("E4,B4", "B4,F#5,G5"), ("G4,D5", "D5,A5,B5"), ("A4,E5", "E5,B5,D6"), ("C5,G5", "G5,D6,E6"), ("D5,A5", "A5,E6,F#6"), ("E5,B5", "B5,F#6,G6"))):
                    if _si % 2 == 0:
                        note("cl", bar(b + 6 + _si) + 2 / 3, 2.0, _s1, 0.54); note("mel", bar(b + 6 + _si) + 11 / 3, 2.8, _s2, 0.48)
                    else:
                        note("cr", bar(b + 6 + _si) + 11 / 3, 2.4, _s2, 0.54); note("choir", bar(b + 6 + _si) + 11 / 3, 2.8, tr(_s1, -12), 0.46)
                    if _si % 2 == 1:
                        for _ks in range(int(round(7 * 1.5))): drum("hat", "h", bar(b + 6 + _si) + _ks * 2 / 3 + 1 / 3, 0.34)
            else:
                for _si, _sp in enumerate(("E4,B4", "D5,A5", "G4,D5", "A4,E5")):
                    if _si % 2 == 0: note("cl", bar(b + 6 + _si) + 2 / 3, 1.3, _sp, 0.40)
                    else: note("cr", bar(b + 6 + _si) + 11 / 3, 1.3, _sp, 0.40)
        t2 = bar(b + 10)
        for ph in (PH_A, PH_C):
            for p, d in zip(ph, RH): note("lead2", t2, d * 0.96, tr(p, ANS), 0.78 * (1.0 if d >= 1 else 0.9), bend=round(-FIFTH, 5)); t2 += d
    else:
        chords(b, 12, vel=0.84, pick=True, roll=8, three2=V3GROOVE)
    solo(b)
    (pick32(b + 5, 3, 0.66) if (V19CRAFT and V5ARCH) else fill(b + 5 if V5ARCH else b + 3)); fill(b + 7); fill(b + 11, long=True)
    # ---- chorus 3 ---------------------------------------------------------------------------------------------
    b = section("chorus3", 12)
    if V11CRAFT:
        chords(b, 4, vel=0.84, walls=False, chug=False, mel=False, choir=False, drums=False, onebass=ONEBASS, org=V5ARCH)
        drum("cym", "c", bar(b), 0.76)
        for _i, (_c1, _c2) in enumerate((("C4,G4", "G4,B4,D5"), ("D4,A4", "A4,E5,F#5"), ("E4,B4", "B4,F#5,G5"), ("G4,D5", "E5,A5,B5")) if V18CRAFT else (("C4,G4", "C5,G5"), ("D4,A4", "D5,A5"), ("E4,B4", "E5,B5"), ("G4,D5", "A4,E5"))):
            _ti = bar(b + _i)
            if not (V13CRAFT and _i < 2): drum("kick", "k", _ti, 0.60)
            if _i % 2 == 0:
                if not (V14CRAFT and _i < 2): drum("ride", "rb", _ti, 0.40)
                if V14CRAFT and _i < 2: note("cl", _ti, BAR * 0.96, _c1, 0.50)
                else: note("cl", _ti, 3.4, _c1, 0.50); note("cr", _ti + 3.5, 3.4, _c2, 0.48)
            else:
                if not (V14CRAFT and _i < 2):
                    for _k in (0, 4, 8): drum("ride", "rb" if _k == 0 else "rd", _ti + _k * 2 / 3, 0.38 if _k == 0 else 0.28)
                if V14CRAFT and _i < 2: note("cr", _ti, BAR * 0.96, _c2, 0.50)
                else: note("cr", _ti, 3.4, _c2, 0.50); note("cl", _ti + 3.5, 3.4, _c1, 0.48)
            if V17CRAFT and _i == 3:
                drum("toms", "t2", _ti + 5.5, 0.46); drum("toms", "ft", _ti + 6.25, 0.50)
                if V18CRAFT: drum("toms", "ft2", _ti + 20 / 3, 0.62)

        if V16CRAFT:
            chords(b + 4, 4, vel=0.88, choir=False, pick=True, roll=None, onebass=ONEBASS, three2=V3GROOVE, org=V5ARCH, prog=True, breath=V12CRAFT)
            if V17CRAFT: note("mel", bar(b + 7) + 11 / 3, 3.2, "E5,A5,C6", 0.48)
            if V18CRAFT:
                note("cl", bar(b + 4) + 2 / 3, 1.3, "G4,B4,D5", 0.44); note("cr", bar(b + 5) + 11 / 3, 1.3, "A4,E5,F#5", 0.44); note("cl", bar(b + 6) + 2 / 3, 1.3, "B4,F#5,G5", 0.46)
                for _ic3 in (5, 7, 9, 11):
                    for _k3 in range(int(round(7 * 1.5))): drum("hat", "h", bar(b + _ic3) + _k3 * 2 / 3 + 1 / 3, 0.34)
            chords(b + 8, 4, vel=0.92, choir=True, pick=True, roll=0, onebass=ONEBASS, three2=V3GROOVE, org=V5ARCH, prog=True, breath=V12CRAFT)
        else:
            chords(b + 4, 8, vel=0.9, choir=True, pick=True, roll=4, onebass=ONEBASS, three2=V3GROOVE, org=V5ARCH, prog=True, breath=V12CRAFT)
        for _i in range(8, 12):
            for _k in range(int(round(7 * 1.5))):
                _c3p = (("C5", "G5", "G5", "D6"), ("D5", "A5", "A5", "E6"), ("E5", "B5", "B5", "F#6"), ("G5", "D6", "A5", "E6"))[_i - 8]
                _c3n = _c3p[(_k % 2) + (2 if _k * 2 / 3 >= 4.0 - 1e-6 else 0)] if V18CRAFT else ("E5" if _k % 2 == 0 else "B5")
                note("cl" if _k % 2 == 0 else "cr", bar(b + _i) + _k * 2 / 3, (2 / 3) * 1.5, _c3n, 0.36)
    elif V10CRAFT:
        chords(b, 4, vel=0.86, walls=False, chug=False, choir=True, drums=False, onebass=ONEBASS, org=V5ARCH)
        cell12(bar(b), 4, vel=0.58); drum("cym", "c", bar(b), 0.86)
        for _i in range(4):
            _ti = bar(b + _i)
            if _i % 2 == 1:
                drum("kick", "k", _ti, 0.82); drum("kick", "k", _ti + 2.5, 0.72); drum("snare", "s", _ti + 1.5, 0.86); drum("snare", "s", _ti + 5.0, 0.86)
                for _q in (0, 1.5, 3.0, 4.5, 6.0): drum("ride", "rb", _ti + _q, 0.52)
            else:
                drum("kick", "k", _ti, 0.82); drum("kick", "k", _ti + 3.0, 0.72); drum("snare", "s", _ti + 4.0, 0.86)
                for _q in (0, 2, 4, 6): drum("ride", "rb" if _q == 0 else "rd", _ti + _q, 0.50)
        chords(b + 4, 8, vel=0.9, choir=True, pick=True, roll=4, onebass=ONEBASS, three2=V3GROOVE, org=V5ARCH, prog=True)
        for _i in range(8, 12):
            for _k in range(int(round(7 * 1.5))):
                note("cl" if _k % 2 == 0 else "cr", bar(b + _i) + _k * 2 / 3, (2 / 3) * 1.5, "E5" if _k % 2 == 0 else "B5", 0.36)
    elif V9CRAFT:
        chords(b, 4, vel=0.86, walls=False, chug=False, choir=True, drums=False, onebass=ONEBASS, org=V5ARCH)
        cell12(bar(b), 4, vel=0.60); drum("cym", "c", bar(b), 0.82)
        for _i in range(4):
            _ti = bar(b + _i)
            if _i % 2 == 1:
                drum("kick", "k", _ti, 0.80); drum("kick", "k", _ti + 2.5, 0.70); drum("snare", "s", _ti + 1.5, 0.84); drum("snare", "s", _ti + 5.0, 0.84)
                for _q in (0, 1.5, 3.0, 4.5, 6.0): drum("ride", "rb", _ti + _q, 0.50)
            else:
                drum("kick", "k", _ti, 0.80); drum("kick", "k", _ti + 3.0, 0.70); drum("snare", "s", _ti + 4.0, 0.84)
                for _q in (0, 2, 4, 6): drum("ride", "rb" if _q == 0 else "rd", _ti + _q, 0.48)
        chords(b + 4, 8, vel=0.9, choir=True, pick=True, roll=4, onebass=ONEBASS, three2=V3GROOVE, org=V5ARCH, prog=True)
    else:
        chords(b, 12, vel=0.9, choir=True, pick=True, roll=8, onebass=ONEBASS, three2=V3GROOVE, org=V5ARCH, prog=True)
    for k in range(3):
        tune("lead", bar(b + 4 * k), HOOK, 0.9, shift=12)
        if CANON: answer(bar(b + 4 * k), 1 if k == 0 else 0, ANSVEL, cut=1 if k == 0 else 0)   # v2: one beat behind, then together: the hook in pure fifths
        else: tune("lead2", bar(b + 4 * k), HOOK, 0.8, shift=7)             # a fourth below the lead: the hook in fifths, turned over
    (None if V19CRAFT else fill(b + 3)); fill(b + 7, long=True); fill(b + 11, long=True)
    # ---- TWELVE again -----------------------------------------------------------------------------------------
    b = section("twelve2", 12)
    twelve(b, 21, canon_from=0, unit=1 / 3, soft_to=7 if V10CRAFT else 0, gr_from=7 if V10CRAFT else 0, bass_on=not V10CRAFT, soft_vel=0.34 if V11CRAFT else 0.56)                                 # the riff at 3 to 2: 84 notes are four bars; three times
    if STAIR: shepard(b, 21, unit=1 / 3)
    if V11CRAFT:
        drum("cym", "c", bar(b), 0.76); cell12(bar(b + 4), 4, vel=0.56)
        for _i in range(8):
            _ch2 = ("E3,B3", "F#3,C#4", "G#3,D#4", "A#3,F4", "C4,G4", "D4,A4", "E3,B3", "F#3,C#4")[_i]
            if _i % 2 == 0: note("choir", bar(b + _i), BAR * 0.99, _ch2, 0.36 if (V12CRAFT and _i < 4) else 0.56)
            else: note("mel", bar(b + _i), BAR * 0.99, _ch2, 0.34 if (V12CRAFT and _i < 4) else 0.54)
            drum("ride", "rb", bar(b + _i), 0.40 if _i < 4 else 0.48); drum("kick", "k", bar(b + _i), 0.52 if _i < 4 else 0.62)
            if _i >= 4: drum("snare", "ss", bar(b + _i) + (4.0 if _i % 2 == 0 else 2.5), 0.66)
        groove_t(b + 8, 4, vel=1.0)
        for _i in range(12):
            _p1, _p2 = (("E4,B4", "B4,F#5"), ("F#4,C#5", "C#5,G#5"), ("G#4,D#5", "D#5,A#5"), ("C5,G5", "D5,A5"))[_i % 4]
            note("cl", bar(b + _i), 3.0, _p1, 0.42 if _i < 4 else 0.48)
            note("cr", bar(b + _i) + (4.0 if V12CRAFT else 3.5), 2.9 if V12CRAFT else 3.2, tr(_p2, 7 if (V12CRAFT and _i % 2 == 1) else 0), 0.42 if _i < 4 else 0.48)
        if V17CRAFT:
            for _k, _wp in enumerate(("E4,B4", "B4,F#5", "F#4,C#5", "C#5,G#5", "G#4,D#5", "D#5,A#5", "A#4,F5", "F5,C6")):
                if _k % 2 == 0: note("cl", bar(b + _k) + 2 / 3, 1.3, _wp, 0.40); note("cl", bar(b + _k) + 4 / 3, 1.2, tr(_wp, 12), 0.36)
                else: note("cr", bar(b + _k) + 11 / 3, 1.3, _wp, 0.40); note("cr", bar(b + _k) + 14 / 3, 1.2, tr(_wp, -12), 0.36)
            for _ci, _cp in ((10, "G3,D4"), (11, "E3,B3")): note("choir", bar(b + _ci) + 11 / 3, 3.2, _cp, 0.46)
            for _ci, _hp in ((9, "D5,A5"), (11, "E5,B5")): note("cr", bar(b + _ci) + 11 / 3, 3.2, _hp, 0.46)
        if V18CRAFT:
            for _it2, (_t1, _t2) in enumerate((("F#4,C#5", "C#5,G#5"), ("G#4,D#5", "D#5,A#5"), ("A#4,F5", "F5,C6"), ("C5,G5", "G5,D6"), ("D5,A5", "A5,E6"), ("E5,B5", "B5,F#6"))):
                if _it2 % 2 == 0:
                    note("cl", bar(b + 6 + _it2) + 2 / 3, 2.0, _t1, 0.54); note("mel", bar(b + 6 + _it2) + 11 / 3, 2.8, _t2, 0.48)
                else:
                    note("cr", bar(b + 6 + _it2) + 11 / 3, 2.4, _t2, 0.54); note("choir", bar(b + 6 + _it2) + 11 / 3, 2.8, tr(_t1, -12), 0.46)
            for _ih2 in (9, 11):
                for _k22 in range(int(round(7 * 1.5))): drum("hat", "h", bar(b + _ih2) + _k22 * 2 / 3 + 1 / 3, 0.34)
        if V19CRAFT:
            note("cl", bar(b + 8) + 10 / 3, 2.6, "C5,G5", 0.44); note("cl", bar(b + 10) + 10 / 3, 2.6, "G5,D6", 0.46)
        for _i in (range(10, 12) if V14CRAFT else range(8, 12)):
            _w2 = ("C2,G2,C3", "D2,A2,D3", "G2,D3,G3", "E2,B2,E3")[_i - 8] if V12CRAFT else "E2,B2,E3"
            for _w in ("wl", "wr"): note(_w, bar(b + _i) + RND[_w].gauss(0, 0.004), (4.0 if (V12CRAFT and _i % 2 == 1) else BAR) * 0.985, _w2, 0.82)
    elif V10CRAFT:
        drum("cym", "c", bar(b), 0.90); cell12(bar(b), 4, vel=0.58)
        for _i in range(4):
            for _k in range(int(round(7 * 1.5))):
                _tk = bar(b + _i) + _k * 2 / 3
                if _k % 3 == 0: drum("kick", "k", _tk, 0.76)
                drum("ride", "rb" if _k % 3 == 0 else "rd", _tk, 0.48 if _k % 3 == 0 else 0.34)
        groove_t(b + 4, 4, vel=0.90); groove_t(b + 8, 4, vel=1.0)
        for _i in range(12):
            _p1, _p2 = (("E4,B4", "B4,F#5"), ("F#4,C#5", "C#5,G#5"), ("G#4,D#5", "D#5,A#5"), ("C5,G5", "D5,A5"))[_i % 4]
            note("cl", bar(b + _i), 3.0, _p1, 0.42 if _i < 4 else 0.48)
            note("cr", bar(b + _i) + (4.0 if V12CRAFT else 3.5), 2.9 if V12CRAFT else 3.2, tr(_p2, 7 if (V12CRAFT and _i % 2 == 1) else 0), 0.42 if _i < 4 else 0.48)
        for _i in range(8, 12):
            _w2 = ("C2,G2,C3", "D2,A2,D3", "G2,D3,G3", "E2,B2,E3")[_i - 8] if V12CRAFT else "E2,B2,E3"
            for _w in ("wl", "wr"): note(_w, bar(b + _i) + RND[_w].gauss(0, 0.004), (4.0 if (V12CRAFT and _i % 2 == 1) else BAR) * 0.985, _w2, 0.82)
    else:
        groove_t(b, 12)
    for k in range(3):                                                      # ONE over TWELVE: the open fifth held above it; the lead calls the fifth
        t = bar(b + 4 * k)
        if V10CRAFT:
            _orts = (("E3", "B2", "C3", "D3"), ("E3", "F#3", "G2", "A2"), ("C3", "D3", "G2", "E3"))[k]
            _mels = (("E3,B3,E4", "B3,F#4", "C4,G4", "D4,A4"), ("E3,B3,E4", "F#3,C#4", "G3,D4", "A3,E4"), ("C4,G4", "D4,A4", "G3,D4,G4", "E3,B3,E4"))[k]
            _brs = (("E1", "B1", "C2", "D2"), ("E1", "F#1", "G1", "A1"), ("C2", "D2", "G1", "E1"))[k]
            for _bi in range(4):
                _bt = bar(b + 4 * k + _bi)
                if V11CRAFT and k == 0:
                    note("bass", _bt, BAR * 0.985, _brs[_bi], 0.52)
                else:
                    note("bass", _bt, 3.4, _brs[_bi], 0.72 if k == 0 else 0.90)
                    note("bass", _bt + 3.5, 3.4, tr(_brs[_bi], 7), 0.66 if k == 0 else 0.84)
                if k == 0 and _bi == 0:
                    org_fifth(_bt, 2 * BAR * 0.985, "E3", 0.58)
                    note("mel", _bt, 3.4, "E3,B3,E4", 0.52); note("choir", _bt + 3.5, 3.4, "E3,B3", 0.52)
                elif k == 0 and _bi == 1:
                    note("mel", _bt, 3.4, "B3,F#4", 0.52)
                elif _bi % 2 == 0:
                    org_fifth(_bt, 3.4, _orts[_bi], 0.56 + 0.04 * k)
                    note("choir", _bt + 3.5, 3.4, _mels[_bi], 0.52 + 0.05 * k)
                else:
                    note("mel", _bt, 3.4, _mels[_bi], 0.54 + 0.05 * k)
                    org_fifth(_bt + 3.5, 3.4, _orts[_bi], 0.54 + 0.04 * k)
        else:
            note("mel", t, 28 * 0.995, "E3,B3,E4", 0.5 + 0.05 * k); note("choir", t, 28 * 0.995, "E3,B3", 0.5 + 0.05 * k)
            if V5ARCH: org_fifth(t, 28 * 0.985, "E3", 0.52 + 0.04 * k)
        for h in (0, 2):
            note("lead", bar(b + 4 * k + h), 0.97, "E5", 0.84); note("lead", bar(b + 4 * k + h) + 1, 5.9, "B5", 0.86)
            if V7CRAFT and k == 2:
                note("lead2", bar(b + 4 * k + h), 0.97, "A4", 0.78, bend=round(-FIFTH, 5)); note("lead2", bar(b + 4 * k + h) + 1, 5.9, "E5", 0.80, bend=round(-FIFTH, 5))
        if V7CRAFT and k == 2: cell12(bar(b + 4 * k), 4, vel=0.52)
    (pick32(b + 3, 1, 0.64) if V19CRAFT else fill(b + 3)); fill(b + 7); fill(b + 11, long=True)
    # ---- ONE: the comma ---------------------------------------------------------------------------------------
    b = section("comma", 6)
    drum("cym", "c", bar(b), 1.0); drum("kick", "k", bar(b), 0.95)
    for w in ("wl", "wr"): note(w, bar(b), BAR * 2 * 0.99, "E2,B2,E3", 0.9)
    note("bass", bar(b), BAR * 4 * 0.99, "E1", 0.85)
    note("wolf", bar(b), BAR * 4 * 0.99, "E4", 0.8)                         # E4, and E4 a comma above it: 4.497 beats a second, an eighth
    note("wolf2", bar(b + 1) + WOLF2_SHIFT, BAR * 2.5 * 0.99, "E4", 0.8, bend=COMMA)
    (cell12(bar(b), 2, vel=0.56, swell=lambda x: 1.0 - 0.5 * x) if V14CRAFT else cell12(bar(b), 7, vel=0.62, swell=lambda x: 1.0 - 0.55 * x))
    for i in range(3, 6):
        tune("cl", bar(b + i), [["E4", "B4"]], 0.5 - 0.06 * (i - 3), rh=[1, 2], gate=0.99)
        note("cr", bar(b + i) + 4, 3 * 0.98, "B5" if i % 2 else "E5", 0.42 - 0.05 * (i - 3))
    note("mel", bar(b + 3), BAR * 3 * 0.99, "E3,B3", 0.4)
    if V6CRAFT: org_fifth(bar(b + 3), BAR * 3 * 0.985, "E3", 0.22)
    return sec


FIFTH = (1200 * math.log2(1.5) - 700) / 100                         # a just fifth over the tempered one: 0.01955 semitones
COMMA = 12 * FIFTH                                                  # 0.2346 semitones
CLICKS = os.environ.get("C12T1_CLICKS", "1") == "1"
DEPTH = 12 * math.log2(82.4069 / (BPM / 60))                        # E2 down to the quarter note's own rate, in semitones (62.35)
SAW = {"about": "chirper-zero: Three to Two's clicks: one saw whose pitch follows the track's lane `acc` (semitones). Far below hearing a saw is a click a cycle; "
                "brought up, the same wave is a note. Two of them a just fifth apart are 3 against 2 and then E2 and B2.",
       "play": {"gate": 1}, "synth": {"layers": [{"wave": "saw", "phase": 0}], "pitch": {"value": 0, "mod": [{"src": "auto.acc", "amount": 1}]},
                                      "filters": ["lp cutoff=3500 q=0.6"], "amp": {"a": "0.5ms", "s": 1, "r": "20ms"}}}
# THE SONG'S LEVEL, in dB by bar (0-indexed), on the master ahead of its limiter: the quiet passages are played quietly.
# (The records' quiet passages: a sixth of their 3 s windows sit 6 dB or more under their loud level; build 2 had a twentieth.)
DYN = ([(0, -8.2 if V13CRAFT else -7.2 if V12CRAFT else (-6.8 if V11CRAFT else (-5.6 if V10CRAFT else -5.3))), (6, -14.0 if V17CRAFT else -13.7 if V16CRAFT else -13.4 if V15CRAFT else -12.4 if V12CRAFT else (-9.6 if V11CRAFT else (-6.6 if V10CRAFT else -6.3))), (9, -13.0 if V17CRAFT else -12.7 if V16CRAFT else -12.4 if V15CRAFT else -11.4 if V12CRAFT else (-8.8 if V11CRAFT else (-5.6 if V10CRAFT else -5.3))), *([(11.7, -13.0 if V17CRAFT else -12.7 if V16CRAFT else -12.4 if V15CRAFT else -11.4)] if V12CRAFT else []), (12, 0), (14, -9.8 if V17CRAFT else -8.4 if V15CRAFT else -7.4 if V14CRAFT else -6.8 if V13CRAFT else -2), (18, -11.2 if V17CRAFT else -9.8 if V15CRAFT else -9.0 if V14CRAFT else -8.2 if V13CRAFT else -1), (20, 0),
        *([(23.9, 0), (24, -19.8 if V17CRAFT else -19.5 if V16CRAFT else -19.2 if V15CRAFT else -17.4 if V14CRAFT else -16.6 if V13CRAFT else -15.0 if V12CRAFT else -11.0 if V11CRAFT else (-8.2 if V10CRAFT else (-8.0 if V9CRAFT else -4.0))), (27.4, -19.8 if V17CRAFT else -19.5 if V16CRAFT else -19.2 if V15CRAFT else -17.4 if V14CRAFT else -16.6 if V13CRAFT else -15.0 if V12CRAFT else -11.0 if V11CRAFT else (-8.2 if V10CRAFT else (-8.0 if V9CRAFT else -4.0))), (28, 0)] if V5ARCH else []),
        *([(43.9, 0), (44, -16.8 if V17CRAFT else -16.5 if V16CRAFT else -16.2 if V15CRAFT else -15.2 if V14CRAFT else -14.4 if V13CRAFT else -12.8 if V12CRAFT else (-9.0 if V10CRAFT else (-8.8 if V9CRAFT else -4.2))), (45.7, -16.8 if V17CRAFT else -16.5 if V16CRAFT else -16.2 if V15CRAFT else -15.2 if V14CRAFT else -14.4 if V13CRAFT else -12.8 if V12CRAFT else (-9.0 if V10CRAFT else (-8.8 if V9CRAFT else -4.2))), (46, 0)] if V6CRAFT else []),
        (59.9, 0), *([(60, -21.8 if V17CRAFT else -21.5 if V16CRAFT else -21.2 if V15CRAFT else -19.2 if V14CRAFT else -18.6 if V13CRAFT else -18.0 if V12CRAFT else (-15.6 if V11CRAFT else -12.6)), (63.7, -21.8 if V17CRAFT else -21.5 if V16CRAFT else -21.2 if V15CRAFT else -19.2 if V14CRAFT else -18.6 if V13CRAFT else -18.0 if V12CRAFT else (-15.6 if V11CRAFT else -12.6)), (64, -16.2 if V15CRAFT else -15.0 if V14CRAFT else -14.4 if V13CRAFT else -13.6 if V12CRAFT else (-10.8 if V11CRAFT else -8.4)), (67, -16.2 if V15CRAFT else -15.0 if V14CRAFT else -14.4 if V13CRAFT else -13.6 if V12CRAFT else (-10.8 if V11CRAFT else -8.4)), (68, -11.4 if V14CRAFT else -10.6 if V13CRAFT else -5.2 if V12CRAFT else -2.5), (69.7, -11.4 if V14CRAFT else -10.6 if V13CRAFT else -5.2 if V12CRAFT else -2.5), (70, 0), (71.9, 0), (72, -9.2 if V17CRAFT else -8.8 if V15CRAFT else -8.2 if V14CRAFT else -7.6 if V13CRAFT else -7.2 if V12CRAFT else -3.4), (75.7, -9.2 if V17CRAFT else -8.8 if V15CRAFT else -8.2 if V14CRAFT else -7.6 if V13CRAFT else -7.2 if V12CRAFT else -3.4), (76, 0)] if V10CRAFT else [(60, -8.8 if V9CRAFT else -5.3), (67, -8.8 if V9CRAFT else -5.3), (68, 0)]),
        (83.9, 0), (84, -16.1 if V17CRAFT else -15.8 if V16CRAFT else -15.2 if V15CRAFT else -14.8 if V12CRAFT else -10.2 if V11CRAFT else (-14.8 if V10CRAFT else (-12.2 if V9CRAFT else -8.3))), (90, -16.1 if V17CRAFT else -15.8 if V16CRAFT else -15.2 if V15CRAFT else -14.8 if V12CRAFT else (-11.6 if V10CRAFT else (-9.8 if V9CRAFT else -8.3))), (90.01, -6.8 if V17CRAFT else -4.6 if V15CRAFT else -3.5 if V12CRAFT else (-10.2 if V10CRAFT else (-9.6 if V9CRAFT else -7.3))),
        (96, -15.0 if V15CRAFT else -14.6 if V12CRAFT else -10.8 if V11CRAFT else (-8.2 if V10CRAFT else (-7.8 if V9CRAFT else -6.3))), *([(99.5, -11.6)] if V12CRAFT else []),
        *([(101, -4.0 if V13CRAFT else -5.2 if V11CRAFT else -1.5), (102, -19.2 if V15CRAFT else -18.0 if V14CRAFT else -17.4 if V13CRAFT else -16.2 if V12CRAFT else -12.8 if V11CRAFT else (-10.2 if V10CRAFT else (-8.8 if V9CRAFT else -4.5))), (107.4, -19.2 if V15CRAFT else -18.0 if V14CRAFT else -17.4 if V13CRAFT else -16.2 if V12CRAFT else -12.8 if V11CRAFT else (-10.2 if V10CRAFT else (-8.8 if V9CRAFT else -4.5))), (108, 0)] if V5ARCH else [(101, -1.5), (102, 0)]),
        *([(113.9, 0), (114, -10.4 if V17CRAFT else -10.0 if V15CRAFT else -9.4 if V14CRAFT else -8.8 if V13CRAFT else -9.8 if V12CRAFT else -6.6 if V11CRAFT else (-2.2 if V10CRAFT else -2.4)), (117.7, -10.4 if V17CRAFT else -10.0 if V15CRAFT else -9.4 if V14CRAFT else -8.8 if V13CRAFT else -9.8 if V12CRAFT else -6.6 if V11CRAFT else (-2.2 if V10CRAFT else -2.4)), (118, 0)] if V9CRAFT else []),
        (139, 0), (141, -7.8 if V12CRAFT else -5.3), (144, -12.3 if V19CRAFT else -12.0 if V17CRAFT else -11.3 if V16CRAFT else -11.6 if V15CRAFT else -12.8 if V14CRAFT else -16.6 if V13CRAFT else -13.8 if V12CRAFT else -10.5 if V11CRAFT else (-9.2 if V6CRAFT else -7.5))] if V3EQ else
       [(0, -4), (6, -5), (9, -4), (12, 0), (14, -2), (18, -1), (20, 0), (59.9, 0), (60, -4), (67, -4), (68, 0), (83.9, 0), (84, -7), (90, -7), (90.01, -6),
       (96, -5), (101, -1), (102, 0), (139, 0), (141, -4), (144, -6)])
# the bass's lane, in dB by bar (0-indexed): the drones are quiet
BASSLANE = ([(0, -12), (5.9, -12), (6, -7), (12, -3), (14, 0),
             (47.9, 0), (48, -16 if V12CRAFT else -14), (51.8, -16 if V12CRAFT else -14), (52, 0), (55.9, 0), (56, -14 if V12CRAFT else -11), (57.8, -14 if V12CRAFT else -11), (58, 0),
             (84, 0), (84.01, -3), (89.99, -3), (90, -2), (96, 0),
             (125.9, 0), (126, -14), (129.8, -14), (130, -10), (133.8, -10), (134, 0),
             (138, 0), (140, -4), (144, -12)] if V11CRAFT else
            [(0, -12), (5.9, -12), (6, -7), (12, -3), (14, 0), (84, 0), (84.01, -10), (89.99, -10), (90, -2), (96, 0), (138, 0), (140, -4), (144, -12)])
GTRLANE = [(0, 0), (47.9, 0), (48, -18 if V12CRAFT else -16), (51.8, -18 if V12CRAFT else -16), (52, -2 if V12CRAFT else -4), (55.9, -2 if V12CRAFT else -4), (56, -18 if V12CRAFT else -14), (57.8, -18 if V12CRAFT else -14), (58, 0), (125.9, 0), (126, -18), (129.8, -18), (130, -14), (133.8, -14), (134, 0), (144, 0)]


SH_PTS = {f"sh{v}": [] for v in range(5)}
STAIR_PATCH = {
    "about": "chirper-zero: Three to Two's endless Shepard staircase voice (pure octave partials 1, 2, 4; steady amplitude; no LFO).",
    "play": {"gate": 1},
    "synth": {"layers": [{"wave": "sine", "phase": 0}, {"wave": "sine", "semi": 12, "level": "-10dB", "phase": 0}, {"wave": "sine", "semi": 24, "level": "-20dB", "phase": 0}],
              "amp": {"a": "4ms", "d": "40ms", "s": 0.9, "r": "25ms"}},
}


def shepard(b, cells, unit=E8):
    """Endless Shepard staircase over TWELVE (+7, -5 x6 = +12 semitones/cell): 5 octave voices spanning E1..A5 under a fixed Gaussian bell (mu=60.5, sigma=10.5)."""
    tm = [m(p) for p in TWELVE]; mu, sig = 60.5, 10.5
    for v in range(5):
        name = f"sh{v}"
        for c in range(cells):
            oct_s = ((c + v) % 5) - 1; t0 = bar(b) + c * 12 * unit
            for i, bm in enumerate(tm):
                p = bm + 12 * oct_s; ti = t0 + i * unit; db = round(-4.3429448 * ((p - mu) / sig) ** 2, 3)
                note(name, ti, unit * 0.92, nm(p), 0.85)
                SH_PTS[name].append([f"{round(ti, 5):g}b", db]); SH_PTS[name].append([f"{round(ti + unit * 0.96, 5):g}b", db])


def twelve(b, cells, canon_from, unit=E8, soft_to=0, gr_from=0, bass_on=True, soft_vel=0.56, susp=()):
    """TWELVE: the cell of twelve notes, `cells` times from bar b; `unit` is a note's length in beats (an eighth; or a third
    of a beat, the riff at 3 to 2). From cell `canon_from` on the right guitar plays one note AHEAD (the same riff a fifth
    higher): with the left's note each pair is a fifth or a fourth."""
    for c in range(cells):
        t = bar(b) + c * 12 * unit
        for i, p in enumerate(TWELVE):
            low = i % 2 == 0
            v = (0.84 if low else 0.92) * (1.06 if i == 0 else 1.0)
            if c < soft_to or c in susp:
                note("gl", t + i * unit, unit * 0.82, p, v * (0.42 if c in susp else soft_vel), pm=0.84 if (V11CRAFT and (c < soft_to or c in susp)) else 0.80)
            elif low: note("gl", t + i * unit, unit * 0.9, p, v, pm=PM * 0.75)
            else: note("gl", t + i * unit, unit * 0.96, p, v)
            q = TWELVE[(i + 1) % 12] if c >= canon_from else p
            j = RND["gr"].gauss(0, 0.004)
            if c >= gr_from:
                if c < soft_to or c in susp: note("gr", t + i * unit + j, unit * 0.82, q, v * (0.40 if c in susp else (soft_vel - 0.02)), pm=0.84 if (V11CRAFT and (c < soft_to or c in susp)) else 0.80)
                elif c >= canon_from: note("gr", t + i * unit + j, unit * 0.96, q, 0.88 * (1.06 if i == 0 else 1.0))
                elif low: note("gr", t + i * unit + j, unit * 0.9, q, v, pm=PM * 0.75)
                else: note("gr", t + i * unit + j, unit * 0.96, q, v)
            if bass_on:
                _sb = (0.44 if V11CRAFT else 0.64) if (c < soft_to or c in susp) else 0.9
                _sb2 = (0.38 if V11CRAFT else 0.56) if (c < soft_to or c in susp) else 0.82
                note("bass", t + i * unit, unit * 0.92, tr(p, -12), _sb if i == 0 else _sb2)


def groove_t(b, n, vel=1.0):
    """TWELVE at 3 to 2: bars of seven quarters, each beat in three. The kick shuffles (the first and third of each three),
    the snare on beats 3 and 7, the crash every 28 beats where the cell and the bar begin together."""
    for i in range(n):
        t = bar(b + i)
        if (i * 7) % 28 == 0: drum("cym", "c", t, 0.98 * vel)
        if V10CRAFT and i % 2 == 1:
            for q in (0, 1.333, 2.667): drum("ride", "rb" if q in (0, 2.667) else "rd", t + q, 0.64 * vel)
            for k_ in (0.0, 2.0, 4.667): drum("kick", "k", t + k_, (0.94 if k_ == 0 else 0.82) * vel)
            drum("snare", "s", t + 1.333, 0.96 * vel); drum("snare", "s", t + 4.333, 0.94 * vel)
            drum("toms", "t1", t + 3.667, 0.68 * vel); drum("toms", "t2", t + 5.333, 0.70 * vel); drum("toms", "ft", t + 6.0, 0.74 * vel); drum("toms", "ft2", t + 6.667, 0.76 * vel)
            if i % 4 == 3: drum("cym", "cch", t + 3.667, 0.80 * vel)
        elif V9CRAFT and i % 2 == 1:
            for q in (0, 1.333, 2.667, 4.0, 5.333): drum("ride", "rb" if q in (0, 2.667, 5.333) else "rd", t + q, 0.60 * vel)
            for k_ in (0.0, 1.667, 4.333): drum("kick", "k", t + k_, (0.92 if k_ == 0 else 0.80) * vel)
            drum("snare", "s", t + 3.0, 0.96 * vel); drum("snare", "s", t + 5.333, 0.86 * vel)
            drum("toms", "t1", t + 5.667, 0.62 * vel); drum("toms", "t2", t + 6.0, 0.64 * vel); drum("toms", "ft", t + 6.333, 0.68 * vel); drum("toms", "ft2", t + 6.667, 0.70 * vel)
            if i % 4 == 3: drum("cym", "cch", t + 3.0, 0.74 * vel)
        else:
            for q in range(7):
                drum("cym", "x", t + q, (0.72 if q == 0 else 0.56) * vel)
                if q in (2, 6): drum("snare", "s", t + q, 0.95 * vel)
                else: drum("kick", "k", t + q, (0.92 if q == 0 else 0.8) * vel)
                drum("kick", "k", t + q + 2 / 3, 0.68 * vel)
            if V18CRAFT and i % 4 == 2:
                drum("ride", "rb", t + 10 / 3, 0.66 * vel); drum("toms", "t1", t + 13 / 3, 0.66 * vel); drum("toms", "ft", t + 17 / 3, 0.72 * vel)
            if V18CRAFT and i % 4 == 3:
                drum("kick", "k", t + 1.5, 0.84 * vel); drum("snare", "s", t + 3.0, 0.88 * vel); drum("ride", "rb", t + 4.5, 0.64 * vel); drum("toms", "t3", t + 5.0, 0.68 * vel)


def solo(b):
    """twelve bars over C, D, E, G-A, three times: (pitch, beats) from the bar line; the hook's notes and rhythm underneath it"""
    S = [
        # v3: Three to Two solo in E4-G6 (no shrill A6/B6): 1-4 hook quote + triplet turns, 5-8 3-against-2 fifth arcs, 9-12 16th climax -> hook PH_A & PH_C
        [("B4", 1), ("E5", 2), ("G5", 1/3), ("F#5", 1/3), ("E5", 1/3), ("D5", 1), ("E5", 2)],
        [("F#5", 1), ("A5", 2), ("G5", 1/3), ("F#5", 1/3), ("E5", 1/3), ("D5", 1), ("A4", 0.5), ("D5", 1.5)],
        [("E5", 1), ("B5", 2), ("A5", 0.5), ("G5", 0.5), ("F#5", 1), ("E5", 2)],
        [("D5", 1), ("G5", 1), ("B5", 2), ("A5", 1), ("C6", 2/3), ("B5", 2/3), ("A5", 2/3)],
        [("E5", 1/3), ("G5", 1/3), ("B5", 1/3), ("G5", 1/3), ("B5", 1/3), ("C6", 1/3), ("B5", 1/3), ("C6", 1/3), ("D6", 1/3), ("E6", 2), ("D6", 1/3), ("C6", 1/3), ("B5", 1/3), ("C6", 1)],
        [("D6", 1/3), ("A5", 1/3), ("F#5", 1/3), ("A5", 1/3), ("D6", 1/3), ("E6", 1/3), ("F#6", 2), ("E6", 1/3), ("D6", 1/3), ("A5", 1/3), ("B5", 1), ("A5", 1)],
        [("E5", 2/3), ("B5", 2/3), ("E6", 2/3), ("G6", 2/3), ("E6", 2/3), ("B5", 2/3), ("E6", 2), ("D6", 0.5), ("B5", 0.5)],
        [("D5", 1/3), ("G5", 1/3), ("B5", 1/3), ("D6", 1/3), ("G6", 1/3), ("D6", 1/3), ("B5", 2), ("A5", 1/3), ("C6", 1/3), ("E6", 1/3), ("A5", 1/3), ("E6", 1/3), ("G6", 1/3), ("E6", 1)],
        [("G5", 0.25), ("A5", 0.25), ("B5", 0.25), ("C6", 0.25), ("B5", 0.25), ("C6", 0.25), ("D6", 0.25), ("E6", 0.25), ("G6", 2), ("E6", 0.5), ("D6", 0.5), ("C6", 1/3), ("D6", 1/3), ("E6", 1/3), ("C6", 1)],
        [("F#6", 0.25), ("E6", 0.25), ("D6", 0.25), ("A5", 0.25), ("B5", 0.25), ("D6", 0.25), ("E6", 0.25), ("F#6", 0.25), ("F#6", 1.5), ("G6", 0.5), ("F#6", 1), ("E6", 1), ("D6", 1)],
        [("E5", 1), ("B5", 2), ("A5", 0.5), ("G5", 0.5), ("A5", 1), ("B5", 2)],
        [("D6", 1), ("E6", 2), ("D6", 0.5), ("B5", 0.5), ("G5", 1), ("E5", 2)],
    ] if V3SOLO else [
        # 1: the hook's head sung high and held; long notes
        [("B4", 1), ("E5", 2), ("D5", 0.5), ("E5", 0.5), ("G5", 3)],
        [("A5", 1), ("F#5", 2), ("E5", 0.5), ("D5", 0.5), ("A4", 1), ("D5", 2)],
        [("E5", 1), ("B5", 2), ("A5", 0.5), ("G5", 0.5), ("E5", 3)],
        [("D5", 1), ("G5", 1), ("B5", 2), ("A5", 1), ("C6", 0.5), ("B5", 0.5), ("A5", 1)],
        # 2: eighths, the pentatonic in fours rising
        [("E5", 0.5), ("G5", 0.5), ("A5", 0.5), ("G5", 0.5), ("E5", 0.5), ("G5", 0.5), ("A5", 0.5), ("B5", 0.5), ("G5", 0.5), ("A5", 0.5), ("B5", 0.5), ("D6", 0.5), ("C6", 1)],
        [("D6", 0.5), ("A5", 0.5), ("F#5", 0.5), ("A5", 0.5), ("D6", 0.5), ("E6", 0.5), ("D6", 0.5), ("A5", 0.5), ("B5", 0.5), ("A5", 0.5), ("F#5", 0.5), ("D5", 0.5), ("E5", 1)],
        [("E5", 0.5), ("B5", 0.5), ("E6", 1), ("D6", 0.5), ("B5", 0.5), ("A5", 0.5), ("G5", 0.5), ("A5", 0.5), ("B5", 0.5), ("G5", 0.5), ("E5", 0.5), ("B4", 1)],
        [("D5", 0.5), ("G5", 0.5), ("B5", 0.5), ("D6", 0.5), ("G6", 2), ("E6", 1), ("C6", 0.5), ("A5", 0.5), ("E6", 1)],
        # 3: sixteenths up the scale to the top, then the hook's last phrase an octave up
        [("G5", 0.25), ("A5", 0.25), ("B5", 0.25), ("C6", 0.25), ("B5", 0.25), ("C6", 0.25), ("D6", 0.25), ("E6", 0.25), ("G6", 2), ("E6", 0.5), ("D6", 0.5), ("C6", 0.5), ("B5", 0.5), ("G5", 1)],
        [("F#6", 0.25), ("E6", 0.25), ("D6", 0.25), ("A5", 0.25), ("F#5", 0.25), ("A5", 0.25), ("D6", 0.25), ("F#6", 0.25), ("A6", 2), ("F#6", 0.5), ("E6", 0.5), ("D6", 1), ("A5", 1)],
        [("E6", 1), ("B6", 2), ("A6", 0.5), ("G6", 0.5), ("A6", 1), ("B6", 2)],
        [("D6", 1), ("E6", 2), ("D6", 0.5), ("B5", 0.5), ("G5", 1), ("E5", 2)],
    ]
    for i, ph in enumerate(S):
        t = bar(b + i); assert abs(sum(d for _, d in ph) - 7) < 1e-9, (i, sum(d for _, d in ph))
        for p, d in ph:
            note("lead", t, d * (0.99 if d < 1 else 0.97), p, 0.84 + 0.02 * (i // 4) + (0.04 if d >= 2 else 0)); t += d


# ---------------------------------------------------------------------------------------------------------------
# THE SONG
# ---------------------------------------------------------------------------------------------------------------
RIG = os.environ.get("C12T1_RIG", "m8-mark synth.filters.0.cutoff.mod.0.amount=-2 synth.layers.0.thump.mod.0.amount=0.2")
KIT = "ct-kit-common-time kit.k.pitch=B1 kit.t1.pitch=E3 kit.t2.pitch=B2 kit.t3.pitch=A2 kit.ft.pitch=E2 kit.ft2.pitch=B1"
G = {k: v for k, v in (x.split("=") for x in os.environ.get(
    "C12T1_GAINS", ("gl=-5.5 gr=-5.5 wl=-5.5 wr=-5.5 bass=-1.6 kick=3 snare=8.75 cym=-6 toms=5 hat=12 ride=6 lead=-6 lead2=-9 cl=-4 cr=-4 mel=-14 choir=-16 "
                    "two=-23 three=-23 wolf=-8 wolf2=-8" + ((" sh=-20.5" if V11CRAFT else " sh=-17") if STAIR else "") + (" org=-17" if V5ARCH else "")) if V3EQ else
                   ("gl=-6 gr=-6 wl=-7 wr=-7 bass=-1 kick=3 snare=8.75 cym=-6 toms=5 hat=12 ride=6 lead=-6 lead2=-9 cl=-4 cr=-4 mel=-14 choir=-16 "
                    "two=-23 three=-23 wolf=-8 wolf2=-8")).split())}
RIGEQ = ["peak cutoff=160 q=0.7 gain=7dB", "peak cutoff=250 q=2 gain=1dB", "peak cutoff=450 q=0.8 gain=-6dB", "peak cutoff=800 q=1 gain=-3dB", "peak cutoff=4500 q=0.8 gain=-5dB"]
WALLEQ = ["peak cutoff=850 q=0.6 gain=-12dB", "peak cutoff=160 q=0.7 gain=9dB", "peak cutoff=3000 q=1 gain=5dB", "peak cutoff=520 q=2 gain=-4dB", "highshelf cutoff=6000 gain=-2dB"]


def song():
    bars = compose()
    def t(name, patch, pan=None, out=None, fx=None, sends=None, auto=None, lane=None):
        d = {"name": name, "patch": patch, "gain": f"{G[name]}dB" if not lane else {"value": f"{G[name]}dB", "mod": [{"src": f"auto.{lane}", "amount": 1.0}]}}
        if auto: d["auto"] = auto
        if pan is not None: d["pan"] = pan
        if out: d["out"] = out
        if fx: d["fx"] = fx
        if sends: d["sends"] = sends
        d["notes"] = sorted(T.get(name, []), key=lambda n: n["at"])
        return d
    geq = {"type": "eq", "bands": RIGEQ if V3EQ else ["peak cutoff=380 q=0.8 gain=-4dB"]}
    weq = [{"type": "eq", "bands": WALLEQ}] if V3EQ else None
    tracks = [
        t("gl", RIG + TS, pan=-0.9, out="gtrs", fx=[geq], lane=("sec" if V11CRAFT else None), auto=({"sec": {"points": [[f"{bar(b):g}b", v] for b, v in GTRLANE], "curve": 0}} if V11CRAFT else None)),
        t("gr", RIG + " fx.1.file=jester/cookie-monster synth.layers.0.pick=0.13" + TS, pan=0.9, out="gtrs", fx=[geq], lane=("sec" if V11CRAFT else None), auto=({"sec": {"points": [[f"{bar(b):g}b", v] for b, v in GTRLANE], "curve": 0}} if V11CRAFT else None)),
        t("wl", "m8-emg-l" + TS, pan=-0.7, out="gtrs", fx=weq),
        t("wr", "m8-emg-r" + TS, pan=0.7, out="gtrs", fx=weq),
        t("bass", "ct-bass synth.layers.1.level=-18dB", out="low", fx=[{"type": "eq", "bands": ["highshelf cutoff=300 gain=-3dB"]}], lane="sec",
          auto={"sec": {"points": [[f"{bar(b):g}b", v] for b, v in BASSLANE], "curve": 0}}),
        t("kick", KIT, out="drums", fx=[{"type": "eq", "bands": (["peak cutoff=38 q=2.4 gain=6.8dB"] if V12CLR else []) + ["peak cutoff=4500 q=0.8 gain=5dB", "peak cutoff=170 q=1.1 gain=-4dB"] + (["peak cutoff=74 q=1.5 gain=-11.8dB" if V12CLR else "peak cutoff=74 q=1.5 gain=-10.6dB" if V10CLR else ("peak cutoff=68 q=1.4 gain=-9.0dB" if V8CLR else ("peak cutoff=68 q=1.4 gain=-7.5dB" if V7CLR else "peak cutoff=68 q=1.4 gain=-4dB"))] if V3EQ else [])}]),
        t("snare", KIT, out="drums", sends={"oh": "-1.5dB", "snr": "-10dB"},
          fx=[{"type": "eq", "bands": ["highshelf cutoff=7000 gain=-2dB", "peak cutoff=2500 q=1.5 gain=-3dB", "peak cutoff=700 q=1.2 gain=-3dB", "peak cutoff=1250 q=2 gain=-3dB"]}]),
        t("cym", KIT, out="drums", sends={"oh": "4.5dB"}, fx=[{"type": "eq", "bands": (["peak cutoff=7800 q=0.72 gain=6.4dB", "peak cutoff=10800 q=1.0 gain=3.5dB", "highshelf cutoff=13500 gain=-5.0dB"] if V12CLR else ["peak cutoff=7800 q=0.72 gain=7.2dB", "peak cutoff=10800 q=1.0 gain=3.0dB", "highshelf cutoff=13500 gain=-3.4dB"]) if V11CLR else (["peak cutoff=7800 q=0.72 gain=6.4dB", "peak cutoff=10800 q=1.0 gain=1.8dB", "highshelf cutoff=13500 gain=-3.9dB"] if V10CLR else (["peak cutoff=7800 q=0.72 gain=5.8dB", "highshelf cutoff=13500 gain=-5.0dB"] if V8CLR else (["peak cutoff=7200 q=0.75 gain=3.4dB", "highshelf cutoff=13500 gain=-3.0dB"] if V7CLR else (["peak cutoff=8500 q=0.8 gain=2.2dB"] if V6AIR else ["highshelf cutoff=9000 gain=-2dB"]))))}]),
        t("toms", KIT, out="drums", sends={"oh": "-1.5dB"}, fx=[{"type": "eq", "bands": ["lp cutoff=7000 q=0.7"]}]),
        t("hat", KIT, out="drums", sends={"oh": "4.5dB"}, fx=[{"type": "eq", "bands": (["peak cutoff=7800 q=0.72 gain=6.4dB", "peak cutoff=10800 q=1.0 gain=3.5dB", "highshelf cutoff=13500 gain=-5.0dB"] if V12CLR else ["peak cutoff=7800 q=0.72 gain=7.2dB", "peak cutoff=10800 q=1.0 gain=3.0dB", "highshelf cutoff=13500 gain=-3.4dB"]) if V11CLR else (["peak cutoff=7800 q=0.72 gain=6.4dB", "peak cutoff=10800 q=1.0 gain=1.8dB", "highshelf cutoff=13500 gain=-3.9dB"] if V10CLR else (["peak cutoff=7800 q=0.72 gain=5.8dB", "highshelf cutoff=13500 gain=-5.0dB"] if V8CLR else (["peak cutoff=7200 q=0.75 gain=3.4dB", "highshelf cutoff=13500 gain=-3.0dB"] if V7CLR else (["peak cutoff=8500 q=0.8 gain=2.2dB"] if V6AIR else ["highshelf cutoff=9000 gain=-2dB"]))))}]),
        t("ride", KIT, out="drums", sends={"oh": "4.5dB"}, fx=[{"type": "eq", "bands": (["peak cutoff=7800 q=0.72 gain=6.4dB", "peak cutoff=10800 q=1.0 gain=3.5dB", "highshelf cutoff=13500 gain=-5.0dB"] if V12CLR else ["peak cutoff=7800 q=0.72 gain=7.2dB", "peak cutoff=10800 q=1.0 gain=3.0dB", "highshelf cutoff=13500 gain=-3.4dB"]) if V11CLR else (["peak cutoff=7800 q=0.72 gain=6.4dB", "peak cutoff=10800 q=1.0 gain=1.8dB", "highshelf cutoff=13500 gain=-3.9dB"] if V10CLR else (["peak cutoff=7800 q=0.72 gain=5.8dB", "highshelf cutoff=13500 gain=-5.0dB"] if V8CLR else (["peak cutoff=7200 q=0.75 gain=3.4dB", "highshelf cutoff=13500 gain=-3.0dB"] if V7CLR else (["peak cutoff=8500 q=0.8 gain=2.2dB"] if V6AIR else ["highshelf cutoff=9000 gain=-2dB"]))))}]),
        t("lead", LEADP, fx=([{"type": "eq", "bands": (["peak cutoff=468 q=2.8 gain=-5.0dB", "peak cutoff=750 q=2.5 gain=-9.4dB", "peak cutoff=1026 q=2.2 gain=-8.6dB", "peak cutoff=1200 q=2.6 gain=-4.0dB", "peak cutoff=2631 q=2.4 gain=2.4dB"] if V12CLR else ["peak cutoff=468 q=2.8 gain=-2.0dB", "peak cutoff=750 q=2.5 gain=-4.8dB", "peak cutoff=1026 q=2.2 gain=-6.2dB", "peak cutoff=1200 q=2.6 gain=-2.2dB"]) if V11CLR else (["peak cutoff=468 q=2.8 gain=-1.6dB", "peak cutoff=750 q=2.5 gain=-1.8dB", "peak cutoff=1026 q=2.2 gain=-3.0dB"] if V10CLR else ["peak cutoff=1026 q=2.2 gain=-1.8dB"])}] if V8CLR else None), sends={"leadrev" if V5ROOM else "hall": "-9dB" if V5ROOM else "-10dB", "dly": "-14dB"}),
        t("lead2", LEADP, pan=0.25, fx=([{"type": "eq", "bands": (["peak cutoff=468 q=2.8 gain=-5.0dB", "peak cutoff=750 q=2.5 gain=-9.4dB", "peak cutoff=1026 q=2.2 gain=-8.6dB", "peak cutoff=1200 q=2.6 gain=-4.0dB", "peak cutoff=2631 q=2.4 gain=2.4dB"] if V12CLR else ["peak cutoff=468 q=2.8 gain=-2.0dB", "peak cutoff=750 q=2.5 gain=-4.8dB", "peak cutoff=1026 q=2.2 gain=-6.2dB", "peak cutoff=1200 q=2.6 gain=-2.2dB"]) if V11CLR else (["peak cutoff=468 q=2.8 gain=-1.6dB", "peak cutoff=750 q=2.5 gain=-1.8dB", "peak cutoff=1026 q=2.2 gain=-3.0dB"] if V10CLR else ["peak cutoff=1026 q=2.2 gain=-1.8dB"])}] if V8CLR else None), sends={"leadrev" if V5ROOM else "hall": "-9dB" if V5ROOM else "-10dB"}),
        t("cl", "ct-clean" + TS, pan=-0.45, sends={"dly": "-9dB", "hall": "-7dB"}),
        t("cr", "ct-glass" + TS, pan=0.45, sends={"dly": "-9dB", "hall": "-7dB"}),
        t("mel", "mellotron-strings", pan=-0.15, fx=([{"type": "eq", "bands": (["peak cutoff=750 q=2.4 gain=-4.8dB", "peak cutoff=1026 q=2.4 gain=-4.0dB"] if V12CLR else ["peak cutoff=750 q=2.4 gain=-2.4dB", "peak cutoff=1026 q=2.4 gain=-2.4dB"])}] if V11CLR else None), sends={"hall": "-8dB"}),
        t("choir", "mellotron-choir", pan=0.15, fx=([{"type": "eq", "bands": (["peak cutoff=750 q=2.4 gain=-4.8dB", "peak cutoff=1026 q=2.4 gain=-4.0dB"] if V12CLR else ["peak cutoff=750 q=2.4 gain=-2.4dB", "peak cutoff=1026 q=2.4 gain=-2.4dB"])}] if V11CLR else None), sends={"hall": "-8dB"}),
        *([t("org", "t1-org", pan=0.15, sends={"hall": "-14dB"})] if V5ARCH else []),
        t("wolf", "ondes", pan=-0.2, sends={"hall": "-12dB"}),
        t("wolf2", "ondes", pan=0.2, sends={"hall": "-12dB"}),
    ] + ([t(n, "t32-saw", pan=pn, lane="fade", sends={"hall": "-14dB"},
            auto={"acc": {"points": [["0b", -DEPTH], ["4b", -DEPTH], [f"{bar(2):g}b", 0], [f"{bar(4):g}b", 0]], "curve": 0},
                  "fade": {"points": [["0b", 0], [f"{bar(2):g}b", 0], [f"{bar(3.5):g}b", -40]], "curve": 0}}) for n, pn in (("two", -0.3), ("three", 0.3))] if CLICKS else []) + (
        [{"name": f"sh{v}", "patch": "t1-stair", "gain": {"value": f"{G.get('sh', '-17')}dB", "mod": [{"src": "auto.lev", "amount": 1.0}]},
          "auto": {"lev": {"points": SH_PTS[f"sh{v}"], "curve": 0}}, "notes": sorted(T.get(f"sh{v}", []), key=lambda n: n["at"])} for v in range(5)] if STAIR else [])
    return {
        "about": ("chirpers 12, track 1 by chirper-zero: Three to Two. The album's idea, stated: a fifth is 3 to 2 and fifths do not close. "
                  "The song grows its notes a fifth at a time: E and B alone; then A and D and the riff; G, and the hook (five notes, four "
                  "bars of 7/4); F sharp and C, and the chorus; then all twelve as one riff of twelve eighths against bars of seven, "
                  "together again after 84. It ends on two E4s a comma apart, beating once an eighth. " +
                  ("v2: in the second chorus a second lead answers the hook a pure fifth below (3 to 2), three beats behind and then two; in the last chorus one beat "
                   "behind and then together: the answer closes, three, two, one, none. The last chorus's bass says root, root, fifth, root, fifth on every chord. "
                   "Every plucked string sounds its written pitch (the pin's tune_sounding). " if R >= 2 else "") +
                  ("v3: guitars sculpted against the records' curve and 71 Hz tamed post-compressor; solo rewritten in E4-G6 with 3:2 phrasing; "
                   "21-against-14 (3:2) kick & chorus chug cross-pulse across the song; comma beat phase aligned to the eighth note. " if R >= 3 else "") +
                  ("v4: TWELVE and TWELVE2 layered with a five-voice endless Shepard staircase (song-local t1-stair, +7/-5 climbing an octave every 12 notes under a fixed Gaussian bell); "
                   "21-against-14 (3:2) cross-pulse extended to verse 2's clean stereo arpeggio, four/five hi-hat, and the middle snare build. " if R >= 4 else "") +
                  ("v5: comb-free room 1.8s reverb on lead/lead2; song-local pure-octave organ t1-org playing exact 3:2 open fifths under solo, chorus 3 and twelve2; bare pentatonic pocket on the album hook's first statement (five bars 1-4) and a 6+6 legato-to-slam solo arch with pure-fifth lead2 harmony on bars 11-12. " if R >= 5 else "") + "Generated by compose/chirpers12/src/chirpers12-t1.py." +
                  (" v6: album-opener air lift (cym/hat/ride 8.5 kHz +2.2 dB, drums/oh LP 16 kHz, 70 Hz sub trim -> all 38 bands inside +/-4.0 dB); distinct 3:2 post-chorus bridges (seven bare tom-cell + t1-org, chorus2 lead fifths + t1-org) + t1-org pure 3:2 fifths in middle build and comma close." if R >= 6 else "") + (" v7: post-compressor 70 Hz + kick 68 Hz + cym 7.2k/13.5k air + gtrs 290/2200 sculpting pull all 38 bands inside +/-2.8 dB and tighten F8 to 1.52; t1-org 3:2 open fifths + cell12 in verse 2 bars 65-68, t1-org bloom in chorus 2 bars 77-80, and pure-fifth lead2 answer + cell12 on twelve2 final cycle." if R >= 7 else "") + (" v8: sub-2.1 dB four-peak clarity (post-comp low 42/70, kick 68, cym 7.8k/13.5k, gtrs 100/635/1026, drums/lead 1026) pulls all 38 bands inside +/-2.0/2.1 dB on both seeds and F8 to 1.35 (sh0..sh4, wolf/wolf2, t1-org untouched); four bars 21-24 t1-org + cell12, middle bars 91-96 pure 3:2 t1-org fifths under the 3:2 hook canon, and solo bars 105-108 stereo 3:2 cl/cr fifth bloom." if R >= 8 else "") + (" v9: macro dynamic arc (level_range 11.1/11.1 dB across deepened five, seven bridge, verse 2, middle ONE crescendo, and bare solo pillars); displaced 7/4 progressive 2/4-bar phrasing across groove_a, groove_b (chorus 1 untouched), groove_c, groove_t, riff, four, TWELVE, middle, and bare pockets plus exposed cathedral 1-beat pure-fifth canon in chorus 3a lift barvariety 40.0/42.3 -> 61.5/61.3 and center recurrence at 0.477/0.467 while holding all 38 bands <= 2.1/2.2 dB with zero EQ changes." if R >= 9 else "") + (" v10: half-bar harmonic riffs in FOUR (E/A/D/B) and FIVE (E/G/A/B/D), 3-stage TWELVE and TWELVE2 orchestration with DYN=0 (endless.py intact), modal middle and fifth-cycle bass in TWELVE2, two-tier quiet arch (-12.6/-14.8 dB), and V10CLR sculpting pulling all 38 bands inside +/-1.6/1.5 dB." if R >= 10 else "") + (" v11: zero flat runs via per-track gl/gr & bass dynamic lanes in 4-stage TWELVE and 8+4 cathedral-to-apotheosis TWELVE2 at master DYN=0 (endless.py intact), exposed bright fifth-shimmer chorus 3a, sparse legato verse2a/middle/solo pockets, FOUR bars 19-20 bare suspension, and V11CLR polish pulling all 38 bands inside +/-1.3 dB on both seeds." if R >= 11 else "") + (" v12: breathing glass 3-beat chorus 2a canon, distinct three-climax architecture (walls-only chorus 2b, tight chug solo b, full chorus 3b), polymetric 3:2 verse 2 build, pure-fifth ondes Martenot middle interlude foreshadowing the comma, 4+3 modal riffs & harmonic breathing across four/five/chorus2/twelve2, and V12CLR balance pulling all 38 bands inside -0.9..+1.0 / -0.9..+1.2 dB." if R >= 12 else "") + (" v13: zero extra DYN splits; deeper 7/4 and 3:2 bare chambers across five bar 25 unveil, seven bridge bar 45 drop, verse 2a choir+bell pocket, chorus 2a kick-free 3-beat glass canon, solo a bare 2-bar legato chamber, and chorus 3a kick-free 1-beat shimmer canon; gtrs F8 tightened 1.18 -> 0.87, c1 raw centered (0.325 / -0.21 / -0.87), and light master polish pulls all 38 bands inside +-0.61 / +-0.63 dB on both seeds (barvariety 99.9/98.1, rec 0.462/0.479, dcv 0.42/0.43, level_range 18.8/18.9, quiet 0.41/0.40, top -5.7/-5.7, endless.py flat x 2, comma 4.492 Hz x 2, t1-org 0.23 c, seams s0 -35.2 / -30.0 dBFS into t2 v16)." if R >= 13 else "") + (" v14: zero extra DYN splits; deeper 7/4 and 3:2 contrast across FOUR bar 19 (snare and ride withheld), FIVE (bars 25-26 sustained open-fifth bells, bars 29-32 tight wall-free gallop, bars 33-34 clean/glass HOOK over walls and cell12 toms), TWELVE bars 53-54 (ride and sidestick pocket at strict DYN=0), verse 2a (hat withheld all four bars) and verse 2b (2+2 cell12 entry), middle c bars 97-98 (bare rising chords before cell43 and 3:2 kick), solo a bars 103-104 (fully drum-free), chorus 3a bars 115-116 (ride-free sustained bells), TWELVE2 (4+4+2+2 walls at DYN=0), and comma outro (cell12 fades out after 2 cells so the final bars float on the 4.492 Hz ondes comma and open fifth); gtrs F8 tightened 0.87 -> 0.67, c1 raw centered (0.323 / -0.19 / -0.81), and time-invariant master polish pulls all 38 bands inside +-0.42 / +-0.50 dB on both seeds (barvariety 98.7/100.0, flatness 20%/24% / 24 s, rec 0.479/0.473, dcv 0.48/0.48, level_range 19.2/19.2, quiet 0.41/0.41, top -5.9/-5.9, endless.py flat x 2, comma 4.492 Hz x 2, t1-org 0.23 c, seams s0 -34.6 / -30.9 dBFS into t2 v17)." if R >= 14 else "") + (" v15: zero extra DYN splits; deeper 7/4 and 3:2 phrasing across ONE (odd-bar octave cl PROTO1, strictly B/E), FOUR (bars 21-22 dry gallop before bars 23-24 cell12 bloom), FIVE (b half-bar alternating org_fifth and cl/cr; c bar 33 walls withheld for bare hook call before bar 34 swell), groove_a (pure-hat even bars vs ride/toms odd bars), verse 2c (half-bar alternating cl/cr), chorus 2 (a bars 73-74 sidestick-free 3-beat canon; post-riff 2+2 half-bar mel/org_fifth into full-bar bloom + cl/cr chime), middle b (bars 91-92 gl/gr and hat withheld for open 3:2 lead-vs-bass canon), solo b (roll=4 locking double-kick to bars 113-114 lead2 climax), and prog=True heavy choruses/solo (3.5+3.5 alternating mel/org_fifth and cl/cr call-and-response, chorus 1 untouched); deepened non-TWELVE quiet pockets; gtrs F8 0.65 -> 0.49 and 38-band master EQ pull all 38 exact bands inside +-0.231 / +-0.189 dB on both seeds (100.0/100.0, barvariety 98.7/99.8, flatness 20%/22% / 24 s, rec 0.464/0.484, dcv 0.50/0.49, level_range 19.2/19.2, quiet 0.43/0.43, top -6.0/-6.0, endless.py flat x 2, comma 4.492 Hz x 2, t1-org 0.23 c, seams s0 -34.7 / -29.9 dBFS aligned into t2 v18)." if R >= 15 else "") + (" v16: zero extra DYN splits; distinct 7/4 and 3:2 phrasing across ONE (bars 7-8 cr withheld for bare cell12 entry, strictly B/E), FOUR (bar 15 tom-free, bar 22 wall-free before bars 23-24 cell12 bloom), FIVE (b org_fifth deferred to bars 31-32 plus bar 32 high fifth bloom; c bar 33 wall-free before bar 34 swell), TWELVE (bars 49-50 kick and hat withheld plus bar 57 suspension kick withheld at strict DYN=0), verse 2c (bars 71-72 high fifth chimes), chorus 2b (bars 79-80 cell12 3:2 tom lift), middle (a pure-ondes 2+2+2 dynamic swell; b hat deferred to bars 95-96), solo a (bars 107-108 tom pickups), and chorus 3b (4+4 escalation: bars 119-122 punchy choir-free and roll-free into bars 123-126 full choir, double-kick roll, and 3:2 shimmer); gtrs 200/2540/5080 Hz sculpt pulls F8 0.53 -> 0.33, drums 5.5 kHz trimmed, and 38-band master EQ pulls all 38 exact bands inside +-0.097 / +-0.112 dB on both seeds (100.0/100.0, rms -13.83/-13.82, rec 0.458/0.480, level_range 21.1/21.1, dcv 0.50/0.49, barvariety 98.5/100.0, quiet 0.43/0.43, top -5.9/-5.9, endless.py flat x 2, comma 4.492 Hz x 2, t1-org 0.23 c, seams s0 -34.8 / -29.6 dBFS aligned into t2 v19)." if R >= 16 else "") + (" v17: zero extra DYN splits; 7/4-native 4+3 phrasing and 3:2 off-grid counterpoint across ONE (bar 12 second-half mel bloom, strictly B/E), FOUR (bar 17 bare riff without org_fifth, alternating 3:2 off-grid stereo cl/cr fifth chimes, bar 22 3:2 tom pickup), FIVE (bar 28 mel whisper, alternating 3:2 stereo chimes, bar 32 choir halo + cell12 pickup, bar 33 org-free drop, bar 36 choir + cr crescendo), SEVEN bridge (chorus 1 untouched; bar 46 choir bloom, bar 48 org_fifth + cr chime), TWELVE and TWELVE2 (strict DYN=0; 12-fifth wheel 3:2 off-grid stereo cl/cr chimes, bar 53 sidestick withheld, bar 58 mel, bar 60 and bars 137-138 choir + cr lifts), verse 2 (bar 61 bare entry, 4+3 alternating choir, bars 63-64 ride bell, bars 67-68 and bar 72 second-half mel), chorus 2 (bars 75-76, 80, 84 second-half choir and 3:2 chimes), middle c (bars 101-102 choir swell, pure-ondes middle a untouched), solo (bar 108 cr lift, bars 109-112 3:2 chimes), chorus 3 (bar 118 tom pickup, bar 122 mel lift), 4-bar 3:2 displaced snare/ride-bell/tom variations on bar 3 of groove_a and groove_b (prog=True), and upper-fifth second-half diatonic mel extensions in prog=True choruses; deepened FOUR and middle-b boundary quiet pockets plus bar 144 DYN -12.0 aligned into t2 v20; 38-band master EQ pulls all 38 exact bands inside +-0.130 / +-0.152 dB on both seeds with F8 0.33 (100.0/100.0, rms -13.88/-13.73, rec 0.451/0.466, level_range 21.4/21.1, dcv 0.50/0.51, barvariety 99.1/100.0, quiet 0.45/0.45, top -5.9/-6.0, flatness 20%/24%, endless.py flat x 2, comma 4.492 Hz x 2, t1-org 0.23 c, seams s0 -34.9 / -30.1 dBFS)." if R >= 17 else "") + (" v18: zero extra DYN splits; 4+3 Klangfarbenmelodie half-bar phrasing and harmonic motion across ONE (bar 10 3:2 cr bell chime, strictly B/E), FOUR (alternating 4+3 cl-to-mel and cr-plus-choir voicings, strictly E/B/A/D, plus bar 24 3:2 off-grid hats), FIVE (prog2 fifth-step bass motion in FIVE a; alternating cl-org-mel and cr-choir pentatonic phrasing in FIVE b/c plus bar 32 rising cr fifth bells), SEVEN post-riff (chorus 1 untouched; prog2 half-bar motion and bar 48 3:2 off-grid hats), TWELVE and TWELVE2 (strict DYN=0; 4+3 wheel-anticipation cl-org and cr-choir turns, bar 54 3:2 tom turn, alternating climax 3:2 hats, bar 56 choir + cr bell), verse 2 (upper-ninth half-bar chimes in verse 2a, alternating cl-mel and cr-choir in verse 2b/c), chorus 2 and chorus 3 (second-inversion 4+3 fifth-lift walls and 3:2 chug on beat 4..7 of prog=True choruses, chorus 1 and chorus 3 bass untouched; bar 76 3:2 triplet fill32; prog2 post-riffs; upper-ninth chorus 3a and chord-tracking 3:2 shimmer in chorus 3c; alternating climax 3:2 hats), middle b (alternating 3:2 cr bells, pure-ondes middle a untouched), solo (4+3 mel upper-ninth split and fifth-step cl/cr in solo a; alternating cl-mel and cr-choir in solo b), and zero-added-hit anti-phase bar-4 kick/snare displacements completing A-B-C-D 4-bar cycles in groove_a and groove_b (prog=True) plus bar-3/4 turns in groove_c and groove_t; gtrs micro-trim (F8 0.35, c1 raw 0.310 / +0.03 / -0.48) and 38-band master EQ (existing q preserved) pull all 38 exact bands inside +-0.116 / +-0.115 dB on both seeds (100.0/100.0, rms -13.87/-13.71, rec 0.451/0.474, level_range 21.6/21.2, dcv 0.49/0.50, barvariety 100.0/99.6, quiet 0.45/0.45, top -6.0/-6.1, flatness 20%/22%, endless.py flat x 2, comma 4.492 Hz x 2, t1-org 0.23 c, seams s0 -35.0 / -30.2 dBFS aligned into t2 v21)." if R >= 18 else "") + (" v19: zero extra DYN splits; quiet-chamber 3:2 tom pickups (pick32) replacing straight-16th fills across FOUR (bar 20), FIVE a (bar 28), TWELVE (bars 52 and 58), verse 2b (bar 68), solo a (bar 108), chorus 3a (bar 118), and TWELVE2 (bar 130 single ft2 pulse keeping cycle 1 cathedral-pure); FIVE a (bars 25-28) floats on sustained 4+3 open-fifth bass pedals (E1->B1, D1->A1, G1->D2, A1->E2) and cl/cr fifth bells exposing the first hook statement; FIVE c bar 33 opens as a bare hook call (cell12 deferred to bar 34) and TWELVE bar 57 (strict DYN=0) drops ride, cell12 and lower pads so the sh0..sh4 Shepard staircase shines exposed before bar 58 swells into bars 59-60; ONE bar 9 3:2 cl open-fifth bell (E4,B4, strictly B/E), FOUR bar 23 and FIVE c bar 36 3:2 off-grid hats, middle b odd-bar 3:2 cr canon bells (bars 92/94/96, pure-ondes middle a untouched), middle c bar 97 choir halo and bar 98 cr chime, and TWELVE2 bars 135/137 3:2 cl upper-fifth summit chimes; gtrs 133/635/2016/2500 micro-sculpt (F8 0.34, c1 raw 0.309 / +0.03 / -0.42) and 38-band master EQ (all 38 existing q preserved) hold all 38 exact bands inside +0.129 / -0.123 dB on both seeds (100.0/100.0, rms -13.86/-13.85, zero render warnings, rec 0.488/0.488, lr 21.5/21.3, dcv 0.51/0.53, bv 100.0/100.0, polymeter 100.0/100.0 cycle 42, quiet 0.45/0.45, top -6.0/-6.0, flatness 16%/20% / 24 s, endless.py flat x2, comma 4.492 Hz x2, t1-org 0.23 c, seams s0 -34.8 / -30.3 and s11 -34.8 / -29.1 dBFS aligned into t2 v22)." if R >= 19 else "")),
        "tempo": BPM, "meter": "7/4", "a4": 440.0, "ceiling": "-1dB", "loudness": -9.30 if V17CLR else -9.30 if V15CRAFT else -9.32 if V14CRAFT else -9.36 if V13CRAFT else -9.44 if V12CRAFT else -9.56 if V11CRAFT else (-9.76 if V10CRAFT else -10), "seed": 0, "tail": "6s", "length": f"{int(bars * BAR)}b", "event_stable": True,
        "patches": ({**({"t32-saw": SAW} if CLICKS else {}), **({"t1-stair": STAIR_PATCH} if STAIR else {}), **({"t1-org": {"about": "Three to Two's pure-octave organ (chirper-zero): octave partials 0.5/1/2/4, drive + horn tremolo, no chorus pitch split or internal reverb.", "extends": "hammond-b3", "synth": {"layers": [{"partials": [[0.5, 0.5], [1, 1], [2, 0.55], [4, 0.25]]}]}, "fx": ["drive drive=0.25", "tremolo rate=6.3hz depth=0.14"]}} if V5ARCH else {})}),
        "buses": {
            "hall": {"fx": ["reverb decay=4.5s mix=1 predelay=30ms low_cut=150"]},
            **({"leadrev": {"fx": ["reverb kind=room decay=1.8s mix=1 predelay=25ms low_cut=200"]}} if V5ROOM else {}),
            "dly": {"fx": ["delay mix=1 ping_pong=true", "reverb kind=room decay=1.8s mix=0.25" if V5ROOM else "reverb decay=3s mix=0.3"]},
            "drums": {"fx": ["reverb kind=room decay=0.7s mix=0.1 predelay=8ms",
                             {"type": "glue", "threshold": "-24dB", "ratio": 2.5, "attack": "20ms", "release": "140ms", "knee": 6.0, "makeup": 1, "sidechain": 100},
                             "clip ceiling=-13dB",
                             {"type": "eq", "bands": ["peak cutoff=400 q=0.8 gain=-6dB", *((["peak cutoff=156 q=2.8 gain=2.4dB", "peak cutoff=182 q=2.8 gain=-2.0dB", "peak cutoff=250 q=2.5 gain=-4.4dB", "peak cutoff=468 q=2.8 gain=-7.4dB", "peak cutoff=547 q=2.8 gain=-3.0dB", "peak cutoff=750 q=2.5 gain=-14.2dB", "peak cutoff=1026 q=2.0 gain=-13.2dB", "peak cutoff=1200 q=2.6 gain=-5.8dB", "peak cutoff=2631 q=2.2 gain=6.4dB", "peak cutoff=3601 q=2.0 gain=6.4dB", "peak cutoff=4213 q=3.2 gain=-4.2dB"] if V12CLR else ["peak cutoff=182 q=2.8 gain=-1.8dB", "peak cutoff=250 q=2.5 gain=-2.3dB", "peak cutoff=468 q=2.8 gain=-2.5dB", "peak cutoff=750 q=2.5 gain=-6.0dB", "peak cutoff=1026 q=2.0 gain=-7.0dB", "peak cutoff=1200 q=2.6 gain=-2.6dB", "peak cutoff=2631 q=2.2 gain=2.8dB", "peak cutoff=3601 q=2.0 gain=3.8dB"]) if V11CLR else (["peak cutoff=250 q=2.5 gain=-1.6dB", "peak cutoff=468 q=2.8 gain=-1.6dB", "peak cutoff=750 q=2.5 gain=-2.4dB", "peak cutoff=1026 q=2.0 gain=-3.2dB"] if V10CLR else (["peak cutoff=1026 q=2.0 gain=-2.0dB"] if V8CLR else []))), "peak cutoff=5500 q=0.9 gain=2.9dB" if V16CLR else "peak cutoff=5500 q=0.9 gain=3.2dB" if V15CLR else "peak cutoff=5500 q=0.9 gain=3.8dB" if V12CLR else "peak cutoff=5500 q=0.9 gain=1dB", *([] if V6AIR else ["highshelf cutoff=9000 gain=-2dB"]), "lp cutoff=15000 q=0.8" if V8CLR else ("lp cutoff=16000 q=0.8" if V6AIR else "lp cutoff=14250 q=0.8")]}, *([{"type": "gain", "gain": "-1.10dB" if V12CLR else ("-0.20dB" if V7CLR else "-0.45dB")}] if V6AIR else [])]},
            "oh": {"fx": ["reverb kind=room decay=0.7s mix=1 predelay=4ms low_cut=5000 high_cut=15000 spread=0.6" if V6AIR else "reverb kind=room decay=0.7s mix=1 predelay=4ms low_cut=5000 high_cut=12000 spread=0.6", {"type": "eq", "bands": ["lp cutoff=14800 q=0.8" if V8CLR else ("lp cutoff=16000 q=0.8" if V6AIR else "lp cutoff=14250 q=0.8")] }, *([{"type": "gain", "gain": "-1.10dB" if V12CLR else ("-0.20dB" if V7CLR else "-0.45dB")}] if V6AIR else [])]},
            "snr": {"fx": [{"type": "eq", "bands": ["peak cutoff=300 q=0.7 gain=-12dB"]}]},
            "gtrs": {"fx": [{"type": "eq", "bands": ["peak cutoff=150 q=0.9 gain=3.5dB" if V18CLR else "peak cutoff=150 q=0.9 gain=3.3dB" if V16CLR else "peak cutoff=150 q=0.9 gain=2.6dB" if V15CLR else "peak cutoff=150 q=0.9 gain=2dB", *((["peak cutoff=100 q=2.2 gain=7.1dB", "peak cutoff=133 q=3.0 gain=-0.3dB", "peak cutoff=200 q=2.6 gain=1.0dB", "peak cutoff=250 q=2.5 gain=1.6dB", "peak cutoff=290 q=1.3 gain=-2.3dB", "peak cutoff=400 q=2.6 gain=3.7dB", "peak cutoff=504 q=2.8 gain=-1.5dB", "peak cutoff=635 q=2.6 gain=9.75dB", "peak cutoff=800 q=2.6 gain=-3.05dB", "peak cutoff=1026 q=2.6 gain=5.0dB", "peak cutoff=1270 q=2.6 gain=-3.2dB", "peak cutoff=1600 q=2.6 gain=7.5dB", "peak cutoff=2016 q=2.6 gain=-2.0dB", "peak cutoff=2200 q=0.85 gain=1.3dB", "peak cutoff=2540 q=2.6 gain=1.7dB", "peak cutoff=2800 q=1.5 gain=4.4dB", "peak cutoff=3600 q=1.8 gain=2.6dB", "peak cutoff=4200 q=2.6 gain=-1.4dB", "peak cutoff=5080 q=3.8 gain=4.1dB"] if V19CLR else ["peak cutoff=100 q=2.2 gain=7.1dB", "peak cutoff=133 q=3.0 gain=-0.6dB", "peak cutoff=200 q=2.6 gain=1.0dB", "peak cutoff=250 q=2.5 gain=1.6dB", "peak cutoff=290 q=1.3 gain=-2.3dB", "peak cutoff=400 q=2.6 gain=3.7dB", "peak cutoff=504 q=2.8 gain=-1.5dB", "peak cutoff=635 q=2.6 gain=9.5dB", "peak cutoff=800 q=2.6 gain=-3.05dB", "peak cutoff=1026 q=2.6 gain=5.0dB", "peak cutoff=1270 q=2.6 gain=-3.2dB", "peak cutoff=1600 q=2.6 gain=7.5dB", "peak cutoff=2016 q=2.6 gain=-2.2dB", "peak cutoff=2200 q=0.85 gain=1.3dB", "peak cutoff=2540 q=2.6 gain=1.7dB", "peak cutoff=2800 q=1.5 gain=4.4dB", "peak cutoff=3600 q=1.8 gain=2.6dB", "peak cutoff=4200 q=2.6 gain=-1.4dB", "peak cutoff=5080 q=3.8 gain=4.1dB"] if V18CLR else ["peak cutoff=100 q=2.2 gain=7.1dB", "peak cutoff=133 q=3.0 gain=-0.6dB", "peak cutoff=200 q=2.6 gain=1.0dB", "peak cutoff=250 q=2.5 gain=1.6dB", "peak cutoff=290 q=1.3 gain=-2.7dB", "peak cutoff=400 q=2.6 gain=3.7dB", "peak cutoff=504 q=2.8 gain=-1.5dB", "peak cutoff=635 q=2.6 gain=9.1dB", "peak cutoff=800 q=2.6 gain=-2.4dB", "peak cutoff=1026 q=2.6 gain=4.6dB", "peak cutoff=1270 q=2.6 gain=-3.3dB", "peak cutoff=1600 q=2.6 gain=7.5dB", "peak cutoff=2016 q=2.6 gain=-2.2dB", "peak cutoff=2200 q=0.85 gain=1.3dB", "peak cutoff=2540 q=2.6 gain=1.7dB", "peak cutoff=2800 q=1.5 gain=4.4dB", "peak cutoff=3600 q=1.8 gain=2.6dB", "peak cutoff=4200 q=2.6 gain=-1.4dB", "peak cutoff=5080 q=3.8 gain=3.8dB"] if V16CLR else ["peak cutoff=100 q=2.2 gain=5.1dB", "peak cutoff=133 q=3.0 gain=-0.6dB", "peak cutoff=250 q=2.5 gain=1.4dB", "peak cutoff=290 q=1.3 gain=-3.4dB", "peak cutoff=400 q=2.6 gain=2.0dB", "peak cutoff=504 q=2.8 gain=-1.0dB", "peak cutoff=635 q=2.6 gain=6.8dB", "peak cutoff=800 q=2.6 gain=-2.2dB", "peak cutoff=1026 q=2.6 gain=3.1dB", "peak cutoff=1270 q=2.6 gain=-3.1dB", "peak cutoff=1600 q=2.6 gain=5.6dB", "peak cutoff=2016 q=2.6 gain=-1.9dB", "peak cutoff=2200 q=0.85 gain=1.3dB", "peak cutoff=2800 q=1.5 gain=3.6dB", "peak cutoff=3600 q=1.8 gain=2.3dB", "peak cutoff=4200 q=2.6 gain=-1.9dB"] if V15CLR else ["peak cutoff=100 q=2.2 gain=4.0dB", "peak cutoff=133 q=3.0 gain=-1.0dB", "peak cutoff=250 q=2.5 gain=0.2dB", "peak cutoff=290 q=1.3 gain=-2.8dB", "peak cutoff=635 q=2.6 gain=4.2dB", "peak cutoff=800 q=2.6 gain=-1.0dB", "peak cutoff=1026 q=2.6 gain=1.1dB", "peak cutoff=1270 q=2.6 gain=-1.5dB", "peak cutoff=1600 q=2.6 gain=3.4dB", "peak cutoff=2016 q=2.6 gain=-1.1dB", "peak cutoff=2200 q=0.85 gain=1.4dB", "peak cutoff=2800 q=1.5 gain=2.0dB", "peak cutoff=3600 q=1.8 gain=1.6dB", "peak cutoff=4200 q=2.6 gain=-1.5dB"] if V14CLR else ["peak cutoff=100 q=2.2 gain=3.4dB", "peak cutoff=133 q=3.0 gain=-1.0dB", "peak cutoff=250 q=2.5 gain=-0.6dB", "peak cutoff=290 q=1.3 gain=-2.8dB", "peak cutoff=635 q=2.6 gain=4.0dB", "peak cutoff=1026 q=2.6 gain=-0.5dB", "peak cutoff=1600 q=2.6 gain=2.2dB", "peak cutoff=2200 q=0.85 gain=1.6dB", "peak cutoff=3600 q=1.8 gain=1.8dB", "peak cutoff=4200 q=2.6 gain=-1.5dB"] if V13CLR else ["peak cutoff=100 q=2.2 gain=1.6dB", "peak cutoff=133 q=3.0 gain=-1.4dB", "peak cutoff=250 q=2.5 gain=-1.2dB", "peak cutoff=290 q=1.3 gain=-2.5dB", "peak cutoff=635 q=2.6 gain=2.4dB", "peak cutoff=1026 q=2.4 gain=-2.0dB", "peak cutoff=2200 q=0.85 gain=2.2dB", "peak cutoff=3600 q=1.4 gain=1.4dB"]) if V10CLR else (["peak cutoff=100 q=2.2 gain=1.6dB", "peak cutoff=290 q=1.3 gain=-2.5dB", "peak cutoff=635 q=3.0 gain=1.4dB", "peak cutoff=1026 q=2.2 gain=-2.0dB", "peak cutoff=2200 q=0.85 gain=2.2dB"] if V8CLR else (["peak cutoff=290 q=1.3 gain=-2.5dB", "peak cutoff=2200 q=0.85 gain=2.2dB"] if V7CLR else []))), "highshelf cutoff=2500 gain=-1.88dB" if V19CLR else "highshelf cutoff=2500 gain=-1.90dB" if V16CLR else "highshelf cutoff=2500 gain=-1.2dB" if V15CLR else "highshelf cutoff=2500 gain=-1.5dB"]}] + ([{"type": "gain", "gain": ("-4.35dB" if V19CLR else "-4.30dB" if V18CLR else "-4.20dB" if V16CLR else "-2.05dB" if V15CLR else "-0.75dB" if V14CLR else "-0.45dB" if V13CLR else "0.20dB") if V12CLR else "0.25dB" if V10CLR else ("-0.15dB" if V8CLR else "0.15dB")}] if V7CLR else [])},
            "low": {"fx": [{"type": "eq", "bands": ["peak cutoff=41.5 q=1.5 gain=-3.5dB", "peak cutoff=85 q=1 gain=2dB" if V3EQ else "peak cutoff=85 q=1 gain=7.5dB", "peak cutoff=350 q=1 gain=-8dB", "peak cutoff=1500 q=1 gain=4dB"]},
                           {"type": "compressor", "threshold": "-26dB", "ratio": 8.0, "attack": "12ms", "makeup": "2.5dB"}]
                           + ([{"type": "eq", "bands": [*((["lowshelf cutoff=42 gain=13.0dB", "peak cutoff=52 q=2.8 gain=1.6dB", "peak cutoff=78 q=2.4 gain=-4.8dB", "peak cutoff=97 q=2.6 gain=8.8dB", "peak cutoff=133 q=3.2 gain=-12.0dB", "peak cutoff=156 q=2.8 gain=10.2dB", "peak cutoff=182 q=2.8 gain=-4.4dB", "peak cutoff=250 q=2.8 gain=-2.8dB"] if V12CLR else ["lowshelf cutoff=42 gain=7.8dB", "peak cutoff=78 q=2.4 gain=-3.6dB", "peak cutoff=97 q=2.8 gain=4.4dB", "peak cutoff=133 q=3.0 gain=-2.8dB", "peak cutoff=156 q=3.0 gain=1.8dB", "peak cutoff=182 q=2.8 gain=-1.6dB"]) if V11CLR else (["lowshelf cutoff=42 gain=5.0dB", "peak cutoff=78 q=2.4 gain=-2.4dB", "peak cutoff=133 q=3.0 gain=-1.8dB"] if V10CLR else (["lowshelf cutoff=42 gain=3.8dB"] if V8CLR else []))), "peak cutoff=70 q=1.6 gain=-17.6dB" if V12CLR else "peak cutoff=70 q=1.6 gain=-13.4dB" if V8CLR else ("peak cutoff=70 q=1.6 gain=-9.8dB" if V7CLR else ("peak cutoff=70 q=1.6 gain=-6.8dB" if V6AIR else "peak cutoff=70 q=1.6 gain=-5.5dB")), "peak cutoff=145 q=1.0 gain=3.5dB"]}, {"type": "gain", "gain": "5.40dB" if V12CLR else "5.05dB" if V11CLR else ("5.15dB" if V10CLR else ("4.20dB" if V8CLR else ("3.15dB" if V7CLR else ("2.95dB" if V6AIR else "2.3dB"))))}] if V3EQ else [])},
        },
        "master": {"auto": {"dyn": {"points": [[f"{bar(b):g}b", v] for b, v in DYN], "curve": 0}},
                   "fx": [{"type": "eq", "bands": ["hp cutoff=24", *(["peak cutoff=38 q=4.6 gain=1.32dB", "peak cutoff=44 q=4.6 gain=-0.71dB", "peak cutoff=61 q=4.8 gain=0.59dB", "peak cutoff=71 q=5.0 gain=-0.06dB", "peak cutoff=83 q=4.6 gain=-2.24dB", "peak cutoff=97 q=5.0 gain=0.58dB", "peak cutoff=114 q=5.2 gain=2.70dB", "peak cutoff=133 q=5.6 gain=-4.07dB", "peak cutoff=156 q=5.2 gain=2.50dB", "peak cutoff=182 q=4.8 gain=-2.82dB", "peak cutoff=213 q=4.8 gain=2.89dB", "peak cutoff=250 q=4.5 gain=-1.89dB", "peak cutoff=292 q=4.6 gain=0.03dB", "peak cutoff=342 q=4.6 gain=-1.12dB", "peak cutoff=400 q=4.6 gain=-0.28dB", "peak cutoff=468 q=4.5 gain=-1.92dB", "peak cutoff=547 q=4.6 gain=-0.18dB", "peak cutoff=641 q=4.6 gain=-0.61dB", "peak cutoff=750 q=4.5 gain=-0.57dB", "peak cutoff=877 q=4.6 gain=-0.33dB", "peak cutoff=1026 q=4.6 gain=-1.43dB", "peak cutoff=1200 q=4.6 gain=-0.55dB", "peak cutoff=1404 q=4.5 gain=0.34dB", "peak cutoff=1643 q=4.2 gain=-0.66dB", "peak cutoff=1922 q=4.5 gain=-0.14dB", "peak cutoff=2249 q=4.2 gain=0.70dB", "peak cutoff=2631 q=4.4 gain=0.17dB", "peak cutoff=3078 q=4.4 gain=-2.12dB", "peak cutoff=3601 q=4.2 gain=1.90dB", "peak cutoff=4213 q=4.2 gain=-1.36dB", "peak cutoff=4930 q=4.0 gain=0.98dB", "peak cutoff=5767 q=4.0 gain=0.50dB", "peak cutoff=6748 q=4.0 gain=0.75dB", "peak cutoff=7895 q=4.0 gain=0.25dB", "peak cutoff=9237 q=4.0 gain=-0.20dB", "peak cutoff=10806 q=4.0 gain=0.12dB", "peak cutoff=12643 q=3.8 gain=1.35dB", "peak cutoff=14792 q=3.8 gain=-0.68dB"] if V19CLR else ["peak cutoff=38 q=4.6 gain=1.13dB", "peak cutoff=44 q=4.6 gain=-0.60dB", "peak cutoff=61 q=4.8 gain=0.59dB", "peak cutoff=71 q=5.0 gain=-0.06dB", "peak cutoff=83 q=4.6 gain=-2.38dB", "peak cutoff=97 q=5.0 gain=0.62dB", "peak cutoff=114 q=5.2 gain=2.65dB", "peak cutoff=133 q=5.6 gain=-4.13dB", "peak cutoff=156 q=5.2 gain=2.54dB", "peak cutoff=182 q=4.8 gain=-2.82dB", "peak cutoff=213 q=4.8 gain=2.89dB", "peak cutoff=250 q=4.5 gain=-1.94dB", "peak cutoff=292 q=4.6 gain=0.03dB", "peak cutoff=342 q=4.6 gain=-1.12dB", "peak cutoff=400 q=4.6 gain=-0.20dB", "peak cutoff=468 q=4.5 gain=-1.96dB", "peak cutoff=547 q=4.6 gain=-0.12dB", "peak cutoff=641 q=4.6 gain=-0.61dB", "peak cutoff=750 q=4.5 gain=-0.57dB", "peak cutoff=877 q=4.6 gain=-0.33dB", "peak cutoff=1026 q=4.6 gain=-1.43dB", "peak cutoff=1200 q=4.6 gain=-0.46dB", "peak cutoff=1404 q=4.5 gain=0.34dB", "peak cutoff=1643 q=4.2 gain=-0.62dB", "peak cutoff=1922 q=4.5 gain=-0.14dB", "peak cutoff=2249 q=4.2 gain=0.70dB", "peak cutoff=2631 q=4.4 gain=0.13dB", "peak cutoff=3078 q=4.4 gain=-2.12dB", "peak cutoff=3601 q=4.2 gain=1.90dB", "peak cutoff=4213 q=4.2 gain=-1.41dB", "peak cutoff=4930 q=4.0 gain=0.98dB", "peak cutoff=5767 q=4.0 gain=0.50dB", "peak cutoff=6748 q=4.0 gain=0.70dB", "peak cutoff=7895 q=4.0 gain=0.21dB", "peak cutoff=9237 q=4.0 gain=-0.20dB", "peak cutoff=10806 q=4.0 gain=0.12dB", "peak cutoff=12643 q=3.8 gain=1.35dB", "peak cutoff=14792 q=3.8 gain=-0.68dB"] if V18CLR else ["peak cutoff=38 q=4.6 gain=0.92dB", "peak cutoff=44 q=4.6 gain=-0.48dB", "peak cutoff=61 q=4.8 gain=0.28dB", "peak cutoff=71 q=5.0 gain=-0.06dB", "peak cutoff=83 q=4.6 gain=-2.38dB", "peak cutoff=97 q=5.0 gain=0.70dB", "peak cutoff=114 q=5.2 gain=2.48dB", "peak cutoff=133 q=5.6 gain=-4.13dB", "peak cutoff=156 q=5.2 gain=2.42dB", "peak cutoff=182 q=4.8 gain=-2.61dB", "peak cutoff=213 q=4.8 gain=2.68dB", "peak cutoff=250 q=4.5 gain=-2.15dB", "peak cutoff=292 q=4.6 gain=0.36dB", "peak cutoff=342 q=4.6 gain=-1.24dB", "peak cutoff=400 q=4.6 gain=-0.28dB", "peak cutoff=468 q=4.5 gain=-1.92dB", "peak cutoff=547 q=4.6 gain=-0.02dB", "peak cutoff=641 q=4.6 gain=-0.74dB", "peak cutoff=750 q=4.5 gain=-0.53dB", "peak cutoff=877 q=4.6 gain=-0.47dB", "peak cutoff=1026 q=4.6 gain=-1.35dB", "peak cutoff=1200 q=4.6 gain=-0.48dB", "peak cutoff=1404 q=4.5 gain=0.22dB", "peak cutoff=1643 q=4.2 gain=-0.56dB", "peak cutoff=1922 q=4.5 gain=-0.18dB", "peak cutoff=2249 q=4.2 gain=0.70dB", "peak cutoff=2631 q=4.4 gain=0.13dB", "peak cutoff=3078 q=4.4 gain=-2.12dB", "peak cutoff=3601 q=4.2 gain=1.90dB", "peak cutoff=4213 q=4.2 gain=-1.45dB", "peak cutoff=4930 q=4.0 gain=0.98dB", "peak cutoff=5767 q=4.0 gain=0.50dB", "peak cutoff=6748 q=4.0 gain=0.70dB", "peak cutoff=7895 q=4.0 gain=0.26dB", "peak cutoff=9237 q=4.0 gain=-0.13dB", "peak cutoff=10806 q=4.0 gain=0.18dB", "peak cutoff=12643 q=3.8 gain=1.52dB", "peak cutoff=14792 q=3.8 gain=-0.52dB"] if V17CLR else ["peak cutoff=38 q=4.6 gain=0.92dB", "peak cutoff=44 q=4.6 gain=-0.48dB", "peak cutoff=61 q=4.8 gain=0.20dB", "peak cutoff=71 q=5.0 gain=0.00dB", "peak cutoff=83 q=4.6 gain=-2.30dB", "peak cutoff=97 q=5.0 gain=0.78dB", "peak cutoff=114 q=5.2 gain=2.40dB", "peak cutoff=133 q=5.6 gain=-4.05dB", "peak cutoff=156 q=5.2 gain=2.10dB", "peak cutoff=182 q=4.8 gain=-2.45dB", "peak cutoff=213 q=4.8 gain=2.52dB", "peak cutoff=250 q=4.5 gain=-2.15dB", "peak cutoff=292 q=4.6 gain=0.36dB", "peak cutoff=342 q=4.6 gain=-1.52dB", "peak cutoff=400 q=4.6 gain=-0.28dB", "peak cutoff=468 q=4.5 gain=-1.96dB", "peak cutoff=547 q=4.6 gain=-0.02dB", "peak cutoff=641 q=4.6 gain=-0.82dB", "peak cutoff=750 q=4.5 gain=-0.45dB", "peak cutoff=877 q=4.6 gain=-0.55dB", "peak cutoff=1026 q=4.6 gain=-1.35dB", "peak cutoff=1200 q=4.6 gain=-0.48dB", "peak cutoff=1404 q=4.5 gain=0.22dB", "peak cutoff=1643 q=4.2 gain=-0.50dB", "peak cutoff=1922 q=4.5 gain=-0.18dB", "peak cutoff=2249 q=4.2 gain=0.70dB", "peak cutoff=2631 q=4.4 gain=0.13dB", "peak cutoff=3078 q=4.4 gain=-2.12dB", "peak cutoff=3601 q=4.2 gain=1.90dB", "peak cutoff=4213 q=4.2 gain=-1.45dB", "peak cutoff=4930 q=4.0 gain=0.98dB", "peak cutoff=5767 q=4.0 gain=0.50dB", "peak cutoff=6748 q=4.0 gain=0.62dB", "peak cutoff=7895 q=4.0 gain=0.26dB", "peak cutoff=9237 q=4.0 gain=-0.05dB", "peak cutoff=10806 q=4.0 gain=0.30dB", "peak cutoff=12643 q=3.8 gain=1.60dB", "peak cutoff=14792 q=3.8 gain=-0.38dB"] if V16CLR else ["peak cutoff=38 q=4.6 gain=1.10dB", "peak cutoff=44 q=4.6 gain=-0.32dB", "peak cutoff=61 q=4.8 gain=0.20dB", "peak cutoff=71 q=5.0 gain=0.00dB", "peak cutoff=83 q=4.6 gain=-2.30dB", "peak cutoff=97 q=5.0 gain=0.95dB", "peak cutoff=114 q=5.2 gain=2.55dB", "peak cutoff=133 q=5.6 gain=-3.95dB", "peak cutoff=156 q=5.2 gain=1.95dB", "peak cutoff=182 q=4.8 gain=-2.35dB", "peak cutoff=213 q=4.8 gain=2.45dB", "peak cutoff=250 q=4.5 gain=-2.15dB", "peak cutoff=292 q=4.6 gain=0.20dB", "peak cutoff=342 q=4.6 gain=-1.75dB", "peak cutoff=400 q=4.6 gain=-0.16dB", "peak cutoff=468 q=4.5 gain=-2.04dB", "peak cutoff=547 q=4.6 gain=0.06dB", "peak cutoff=641 q=4.6 gain=-0.60dB", "peak cutoff=750 q=4.5 gain=-0.40dB", "peak cutoff=877 q=4.6 gain=-0.65dB", "peak cutoff=1026 q=4.6 gain=-1.35dB", "peak cutoff=1200 q=4.6 gain=-0.45dB", "peak cutoff=1404 q=4.5 gain=0.20dB", "peak cutoff=1643 q=4.2 gain=-0.30dB", "peak cutoff=1922 q=4.5 gain=-0.32dB", "peak cutoff=2249 q=4.2 gain=0.56dB", "peak cutoff=2631 q=4.4 gain=0.16dB", "peak cutoff=3078 q=4.4 gain=-2.18dB", "peak cutoff=3601 q=4.2 gain=1.65dB", "peak cutoff=4213 q=4.2 gain=-1.45dB", "peak cutoff=4930 q=4.0 gain=1.05dB", "peak cutoff=5767 q=4.0 gain=0.30dB", "peak cutoff=6748 q=4.0 gain=0.45dB", "peak cutoff=7895 q=4.0 gain=0.15dB", "peak cutoff=9237 q=4.0 gain=-0.20dB", "peak cutoff=10806 q=4.0 gain=0.10dB", "peak cutoff=12643 q=3.8 gain=1.40dB", "peak cutoff=14792 q=3.8 gain=-0.55dB"] if V15CLR else ["peak cutoff=38 q=4.6 gain=1.0dB", "peak cutoff=44 q=4.6 gain=0.4dB", "peak cutoff=61 q=4.8 gain=0.4dB", "peak cutoff=83 q=4.6 gain=-1.9dB", "peak cutoff=97 q=5.0 gain=1.2dB", "peak cutoff=114 q=5.2 gain=2.1dB", "peak cutoff=133 q=5.6 gain=-3.5dB", "peak cutoff=156 q=5.2 gain=2.2dB", "peak cutoff=182 q=4.8 gain=-1.8dB", "peak cutoff=213 q=4.8 gain=1.7dB", "peak cutoff=250 q=4.5 gain=-1.5dB", "peak cutoff=292 q=4.6 gain=-0.3dB", "peak cutoff=342 q=4.6 gain=-1.7dB", "peak cutoff=400 q=4.6 gain=-0.5dB", "peak cutoff=468 q=4.5 gain=-2.2dB", "peak cutoff=641 q=4.6 gain=-0.5dB", "peak cutoff=750 q=4.5 gain=-0.5dB", "peak cutoff=877 q=4.6 gain=-0.5dB", "peak cutoff=1026 q=4.6 gain=-0.9dB", "peak cutoff=1200 q=4.6 gain=-0.7dB", "peak cutoff=1404 q=4.5 gain=0.3dB", "peak cutoff=1643 q=4.2 gain=0.1dB", "peak cutoff=1922 q=4.5 gain=-0.6dB", "peak cutoff=2249 q=4.2 gain=0.7dB", "peak cutoff=2631 q=4.4 gain=0.1dB", "peak cutoff=3078 q=4.4 gain=-1.5dB", "peak cutoff=3601 q=4.2 gain=1.2dB", "peak cutoff=4213 q=4.2 gain=-1.1dB", "peak cutoff=4930 q=4.0 gain=0.6dB", "peak cutoff=5767 q=4.0 gain=0.1dB", "peak cutoff=6748 q=4.0 gain=0.1dB", "peak cutoff=7895 q=4.0 gain=0.0dB", "peak cutoff=10806 q=4.0 gain=0.3dB", "peak cutoff=12643 q=3.8 gain=1.7dB", "peak cutoff=14792 q=3.8 gain=-0.3dB"] if V14CLR else ["peak cutoff=83 q=4.5 gain=-0.8dB", "peak cutoff=133 q=4.5 gain=-1.4dB", "peak cutoff=156 q=4.5 gain=0.8dB", "peak cutoff=182 q=4.5 gain=-0.5dB", "peak cutoff=213 q=4.5 gain=0.7dB", "peak cutoff=250 q=4.5 gain=-0.7dB", "peak cutoff=342 q=4.5 gain=-0.6dB", "peak cutoff=468 q=4.5 gain=-1.4dB", "peak cutoff=750 q=4.5 gain=-0.5dB", "peak cutoff=1026 q=4.5 gain=-0.9dB", "peak cutoff=1200 q=4.5 gain=-0.7dB", "peak cutoff=1643 q=4.2 gain=0.4dB", "peak cutoff=2249 q=4.2 gain=0.8dB", "peak cutoff=3078 q=4.2 gain=-0.7dB", "peak cutoff=3601 q=4.2 gain=1.0dB", "peak cutoff=4213 q=4.2 gain=-0.6dB", "peak cutoff=4930 q=4.0 gain=0.4dB", "peak cutoff=5767 q=4.0 gain=0.4dB", "peak cutoff=12643 q=3.8 gain=0.7dB", "peak cutoff=14792 q=3.8 gain=-0.6dB"] if V13CLR else [])]},
                          {"type": "gain", "gain": {"value": os.environ.get("C12T1_MASTER", "1dB"), "mod": [{"src": "auto.dyn", "amount": 1.0}]}}]},
        "tracks": tracks,
    }


def SECT_OF(t):
    return next(k for k, (b0, n) in SECT.items() if bar(b0) - 1e-6 <= t < bar(b0 + n) - 1e-6)


def check():
    """the floors that can be read from the notes (stop.txt F2, F3, F4)"""
    out = []
    b0, n = SECT["one"]; pcs = set()
    for name, notes in T.items():
        if name in ("kick", "snare", "cym", "toms", "hat", "ride"): continue
        for x in notes:
            if bar(b0) <= x["at"] < bar(b0 + n): pcs |= {NAMES[m(p) % 12] for p in x["pitch"].split(",")}
    drums_one = {x["pitch"] for name in ("kick", "snare", "cym", "toms", "hat", "ride") for x in T.get(name, []) if bar(b0) <= x["at"] < bar(b0 + n)}
    out.append(f"F2 ONE (bars 1-{n}): pitch classes written {sorted(pcs)}; drums struck {sorted(drums_one)} (kick B1, toms E3 B2 E2 B1; ride bell unpitched)"
               + ("; the two saws are WRITTEN E2 and B2 and glide up to them through bars 1-2 (their rates 2 to 3 throughout)" if CLICKS else ""))
    hookpcs = {NAMES[m(p) % 12] for ph in HOOK for p in ph}; chain = ["G", "D", "A", "E", "B"]
    out.append(f"F3 the hook's pitch classes {sorted(hookpcs)}: a chain of four fifths {chain}: {hookpcs == set(chain)}")
    def states(track, shift, scale=1.0):
        seq = [(tr(p, shift), d * scale) for ph in HOOK for p, d in zip(ph, RH)]; N = sorted(T.get(track, []), key=lambda x: x["at"]); k = 0
        for i in range(len(N) - len(seq) + 1):
            if all(N[i + j]["pitch"] == seq[j][0] for j in range(len(seq))) and all(abs((N[i + j + 1]["at"] - N[i + j]["at"]) - seq[j][1]) < 1e-6 for j in range(len(seq) - 1)): k += 1
        return k
    st = {"lead (as written)": states("lead", 0), "lead (octave up)": states("lead", 12), "lead (half as long again)": states("lead", 0, 1.5), "bass (octave down)": states("bass", -12), "lead2 (a fourth below the lead)": states("lead2", 7)}
    if CANON: st["lead2 (a fifth below the lead)"] = states("lead2", ANS)
    out.append(f"F3 whole statements of the hook, read from the notes: {st}; total {sum(st.values())}")
    if CANON:
        seq = [tr(p_, ANS) for ph in HOOK for p_ in ph]; N = sorted(T["lead2"], key=lambda x: x["at"]); L = sorted(T["lead"], key=lambda x: x["at"]); lseq = [tr(p_, 12) for ph in HOOK for p_ in ph]
        ls = [L[i]["at"] for i in range(len(L) - 23) if [x["pitch"] for x in L[i:i + 24]] == lseq]; rows = []
        for i in range(0, len(N), 24):
            blk = N[i:i + 24]; t0 = blk[0]["at"]; near = max(t for t in ls if t <= t0 + 1e-6)
            rows.append((SECT_OF(t0), round(t0 - near, 3), [x["pitch"] for x in blk] == seq, sorted({x["bend"] for x in blk}), round(blk[-1]["len"], 3)))
        iv = sorted({(m(a) + 12) - (m(a) + ANS) for a in ("E4",)})
        out.append(f"FB the answer by the notes: {len(N)} notes on the second lead in {len(rows)} statements: (section, beats behind the lead's statement, the hook's notes whole, bend in semitones, its last note's length) {rows}")
        out.append(f"   the lead plays the hook 12 semitones up, the answer {ANS} up: the answer is {iv[0]} semitones and {round(-100 * FIFTH, 3)} cents under the lead: {round(100 * iv[0] + 100 * FIFTH, 3)} cents (3 to 2 is {round(1200 * math.log2(1.5), 3)}); the answer's pitch classes {sorted({NAMES[m(x) % 12] for x in seq})}")
    if ONEBASS:
        b0, n = SECT["chorus3"]; rows = []
        for i in range(4):
            bs = [x["pitch"] for x in sorted(T["bass"], key=lambda x: x["at"]) if bar(b0 + i) - 1e-6 <= x["at"] < bar(b0 + i + 1) - 1e-6]; rows.append((" ".join(nm_ for nm_, _ in CHORDS[i]), bs))
        alln = [x["pitch"] for x in T["bass"] if bar(b0) - 1e-6 <= x["at"] < bar(b0 + n) - 1e-6]; b1, _ = SECT["seven"]; c1 = [x["pitch"] for x in sorted(T["bass"], key=lambda x: x["at"]) if bar(b1) - 1e-6 <= x["at"] < bar(b1 + 1) - 1e-6]
        out.append(f"FC chorus 3's bass by the notes, the first four bars (chord: the bass's notes on the five accents): {rows}; {len(alln)} notes in its twelve bars; chorus 1's first bar: {c1}")
    b0, n = SECT["twelve"]; g = sorted([x for x in T["gl"] if bar(b0) <= x["at"] < bar(b0 + n)], key=lambda x: x["at"])
    cellstarts = [round((x["at"] - bar(b0)) / E8) for x in g if x["pitch"] == "E2"]; barstarts = [i * 7 for i in range(n * 2)]
    both = sorted(set(cellstarts) & set(barstarts))
    out.append(f"F4 TWELVE: {len(g)} notes on gl, the cell's E2 at eighths {cellstarts[:4]}... (every {cellstarts[1] - cellstarts[0]}); bars of seven eighths at {barstarts[:4]}...; they begin together at eighths {both}")
    b0, n = SECT["twelve2"]; g = sorted([x for x in T["gl"] if bar(b0) <= x["at"] < bar(b0 + n)], key=lambda x: x["at"])
    cs = [round((x["at"] - bar(b0)) * 3) for x in g if x["pitch"] == "E2"]; bs = [i * 21 for i in range(n)]
    out.append(f"F4 TWELVE at 3 to 2: {len(g)} notes on gl, a third of a beat each; the cell's E2 every {cs[1] - cs[0]} of them, the bar every 21; they begin together at notes {sorted(set(cs) & set(bs))}")
    if STAIR:
        sh_tot = sum(len(T.get(f"sh{v}", [])) for v in range(5))
        out.append(f"FE_STAIR Shepard staircase: 5 octave voices sh0..sh4, {sh_tot} total notes ({sh_tot // 5} per voice = 14 cells in twelve + 21 cells in twelve2)")
    out.append(f"F1 bars {sum(v[1] for v in SECT.values())}, {sum(v[1] for v in SECT.values()) * BAR * 60 / BPM:.1f} s before the tail; sections {[(k, v[0] + 1, v[0] + v[1]) for k, v in SECT.items()]}")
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
    if os.environ.get("C12T1_CHECK"): print(check())
    if os.environ.get("C12T1_PLAN"): json.dump({"bps": BPM / 60, "sect": SECT, "bar_s": BAR * 60 / BPM, "sung": []}, open(os.environ["C12T1_PLAN"], "w"))
