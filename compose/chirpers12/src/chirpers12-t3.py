#!/usr/bin/env python3
"""chirpers 12 (Open Fifth), track 3 by chirper-zero: FIVE TO THREE.

THE THIRD TURN. Three fifths down from F sharp is A, the minor third; three fifths up is D sharp, the major sixth.
The two notes are what makes the scale dorian, and they are this song's notes. By fifths that sixth is 27 to 16;
the pure one, 5 to 3, is 21.5 cents narrower, and 5 to 3 is the song's metre. And a third does not close either:
FOUR PURE MINOR THIRDS (6 to 5 each) OVERSHOOT THE OCTAVE BY 62.6 CENTS (648 to 625).

    THE METRE    15/8: five threes against three fives. The hat, the guitars and the bass count five; the kick
                 counts three. 5 against 3, the sixth as a rhythm, in every bar that has both.
    THE RIFF     an F sharp pedal under A, B, D sharp: the minor third, the fourth, the sixth, a group of three
                 eighths each.
    THE HOOK     the album's hook (Three to Two's) in F sharp, in this metre, WITH ITS SEVENTHS COME DOWN TO
                 SIXTHS: F# C# B A B C# | F# D#' C# B A B | (again) | D#' F#' D#' C# A F#. Each phrase 2, 4, 1,
                 1, 2, 5 eighths (the opener's 1 2 1/2 1/2 1 2 beats, the last note an eighth longer).
    THE PUMP     four chords, each a PURE minor third above the last: F sharp, A, C, D sharp, and F sharp again:
                 but that F sharp is 62.6 cents above the first. Every step is in tune with the step before; the
                 whole band rises a third of a semitone a lap. Twice round (125 cents) and the riff comes back
                 where it was: the floor drops. Later four times round (250 cents), and the last chorus stays
                 up there.

THE FORM (bars of 15/8, the eighth a quarter of a second; 116 bars):

    bars   1-  8  the cells    two clean guitars: a cell of five eighths against a cell of three
           9- 16  the riff
          17- 28  verse 1      the hook on the lead, twice; the riff
          29- 36  chorus 1     F sharp, B (the sixth is its third), F sharp, A and B
          37- 44  THE PUMP     twice round; then home, 125 cents down
          45- 56  verse 2      the hook on the bass, then the lead
          57- 64  chorus 2
          65- 76  the middle   the cells; the hook on the bass under them; the chords rise
          77- 84  a solo       over the chorus
          85-100  THE PUMP     four times round
         101-108  chorus 3     250 cents above the first two
         109-116  the end      the riff up there; then the two clean guitars where the song began

WRITTEN: every pitched note carries its bend (the track's bend stays until it is changed). A passage's pitch is
`cents` above the written key: whole semitones in the note names, the rest (0 to 1 semitone) in the bend.

v1 (28 Nov): the song as above, sixteen tracks: Three to Two's guitars, bass, kit, lead and clean guitars at its
faders, a mellotron and a Hammond under the chords. Three builds: the notes; the faders (bass 1 dB down, kick,
snare and toms 2 up, the clean guitars 6 up) and the level lane; the level lane again for the quiet parts. The
pump read from the render (the bass's harmonics): every bar within 5 cents of where it is written, the laps 60 to
64 cents. NOT in the song: chords tuned pure. The bench (three tunings of four chords through two amps) showed
no order between them: the string's own vibrato was the strongest thing in every reading.
"""
import json
import math
import os
import random

OUT = os.environ.get("C12T3_OUT", os.path.join(os.path.dirname(__file__), "..", "..", "..", "songs", "chirpers12-t3.yaml"))
BPM = 120.0
A4 = 440.99                  # the album's table: a just fifth's worth (1.955 cents) a song
E8 = 0.5                     # an eighth, in beats
S16 = E8 / 2                 # a sixteenth
BAR = 15 * E8                # 7.5 beats
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
THIRD = 1200 * math.log2(6 / 5)          # a pure minor third, 315.641 cents
LAP = 4 * THIRD - 1200                   # four of them over an octave: 62.565 cents
R = int(os.environ.get("C12T3_R", "19"))                      # the round: 19 (default) writes v19; C12T3_R=18..1 writes v18..v1 byte for byte
# v2, FIVE TO THREE TWICE AS FAST: the bar's thirty sixteenths hold TEN threes and SIX fives; the sections whose kit counts them (C12T3_TEN: names, commas)
TEN = tuple(range(0, 30, 3)); SIX = tuple(range(0, 30, 5))
LEVEL2 = {x for x in os.environ.get("C12T3_TEN", "riff,verse1,chorus1,pump1,verse2,chorus2,middle,solo,pump2,chorus3,end" if R >= 3 else ("verse2,chorus2,middle,solo,chorus3,end" if R >= 2 else "")).split(",") if x}
V3EQ = R >= 3 and os.environ.get("C12T3_V3EQ", "1") == "1"
V3ARR = R >= 3 and os.environ.get("C12T3_V3ARR", "1") == "1"   # chorus 2 & 3 counter-line (lead2) + solo own F# Dorian chords (A -> E -> B -> C#m-E)
LEADREV = R >= 3 and os.environ.get("C12T3_LEADREV", "1") == "1"  # Build 2 (F7B): fx.6.mix=0 + room 1.8s bus on lead/lead2, curing +5.3/+6.2 dB comb spike in pump1/pump2
V4ORG = R >= 4 and os.environ.get("C12T3_V4ORG", "1") == "1"      # v4: song-local pure-octave f3-org on exact 10:12:15 minor & 4:5:6 major Hz triads
V4PUMP = R >= 4 and os.environ.get("C12T3_V4PUMP", "1") == "1"    # v4: pump2 laps 1-2 bare -5.5 dB "glass pump" -> laps 3-4 full band + two-octave lead/lead2 slam
V5ARCH = R >= 5 and os.environ.get("C12T3_V5ARCH", "1") == "1"  # v5: 4+4 breathing Dorian solo + 5:3 chorus3 counter-line + >8k air lift
V6CLR = R >= 6 and os.environ.get("C12T3_V6CLR", "1") == "1"        # v6: 7.5-8.2 kHz cymbal air + post-compressor low/drums/mel/lead 547 Hz clarity -> all 38 bands <= 3.9 dB
V6CRAFT = R >= 6 and os.environ.get("C12T3_V6CRAFT", "1") == "1"    # v6: staggered riff1 + 10:6 organ gear shift (bars 9-16), pump1 lap-2 lead2+toms53 (bars 41-44), middle f3-org build (bars 73-76)
V7CLR = R >= 7 and os.environ.get("C12T3_V7CLR", "1") == "1"        # v7: gtrs 150/255/530/1200/2400 + post-comp low 135/292/547 + drums 547/1200 -> all 38 bands <= 2.8 dB & F8 <= 1.55
V7CRAFT = R >= 7 and os.environ.get("C12T3_V7CRAFT", "1") == "1"    # v7: verse1 bars 17-20 toms53 + DYN breath, verse2 bars 53-56 f3-org + toms53, end bars 109-110 +250 c f3-org + toms53 + Dorian fanfare
V8CLR = R >= 8 and os.environ.get("C12T3_V8CLR", "1") == "1"        # v8: hall 547 notch + ultra-narrow Q=3.2-4.8 gtrs/low + cym 7.5k/13.5k -> all 38 bands <= 2.2 dB!
V8CRAFT = R >= 8 and os.environ.get("C12T3_V8CRAFT", "1") == "1"    # v8: chorus2 bars 61-64 toms53+cells, solo bars 79-84 toms53 drive, middle bars 65-68 -8.2 dB breath
V9CLR = R >= 9 and os.environ.get("C12T3_V9CLR", "1") == "1"        # v9: gtrs 126/292(Q=4.5)/547/641/750/1200 F8 recovery (<=1.80) + post-clipper drums/oh air & 292/750/1200 + low 42/78/114/156/292 (-5.55 dB) + cl/cr/mel/org/lead 292 -> all 38 bands <= 2.1 dB
V9CRAFT = R >= 9 and os.environ.get("C12T3_V9CRAFT", "1") == "1"    # v9: sustained-wall verse 1a, unveiled pure 10:12:15 pump1 lap 1, low-density verse 2a, exposed chorus 2a Dorian counterpoint, two-stage f3-org middle, pure-legato solo a, microtonal +250 c cells chorus 3a + progressive 15/8 phrasing
V10CLR = R >= 10 and os.environ.get("C12T3_V10CLR", "1") == "1"        # v10: F8 <= 1.50 gtrs recovery + post-comp low 42/61/78/114/156 + drums/lead/mel 750/1200/2050 + cym 14k -> all 38 bands <= 1.7 dB
V10CRAFT = R >= 10 and os.environ.get("C12T3_V10CRAFT", "1") == "1"    # v10: shatter 48 s bars 22-35 flat run via verse1 bars 25-26 5:3 suspension + staggered riff launch + deeper pump1/verse2a/chorus3a breaths
V11CLR = R >= 11 and os.environ.get("C12T3_V11CLR", "1") == "1"        # v11: F8 <= 1.35 + all 38 bands <= 1.50 dB (f3-org untouched)
V11CRAFT = R >= 11 and os.environ.get("C12T3_V11CRAFT", "1") == "1"    # v11: 9+6 breath in chorus2b/3b + bare Dorian chamber pocket in verse2 bars 53-54 + deepened valleys + t2 v14 seam
V12CLR = R >= 12 and os.environ.get("C12T3_V12CLR", "1") == "1"        # v12: KITBUS -1.55 + kick/low/drums/hall/lead/mel/cl/cr/gtrs sub-1.15 dB clarity (f3-org untouched)
V12CRAFT = R >= 12 and os.environ.get("C12T3_V12CRAFT", "1") == "1"    # v12: 9+6 cells bloom, verse 1a walls breath + Dorian cl/cr answers, bare modal middle chamber (bars 65-66), shimmering solo a, deeper pump2a/chorus3a breaths
V13CLR = R >= 13 and os.environ.get("C12T3_V13CLR", "1") == "1"        # v13: gtrs F8 <= 1.00 + light master polish pulling all 38 bands <= 0.85 dB (f3-org, lead/lead2, leadrev, hall untouched)
V13CRAFT = R >= 13 and os.environ.get("C12T3_V13CRAFT", "1") == "1"    # v13: zero extra DYN splits; deeper 15/8 (5:3 & 9+6) bare chambers across verse 1a, verse 1c, verse 2a, chorus 2a, middle b, chorus 3a & t2 v16 bar 1 seam
V14CLR = R >= 14 and os.environ.get("C12T3_V14CLR", "1") == "1"        # v14: F8 <= 0.72 + all 38 bands <= 0.55 dB on both seeds (f3-org, lead/lead2, leadrev, hall untouched)
V14CRAFT = R >= 14 and os.environ.get("C12T3_V14CRAFT", "1") == "1"    # v14: zero extra DYN splits; 4-gear riff, bare pump1 bars 37-38, 2+2 verse 2c, 3-stage pump2 glass, bare chorus 3a bar 101 & t2/t4 v17 seams
V15CLR = R >= 15 and os.environ.get("C12T3_V15CLR", "1") == "1"        # v15: F8 <= 0.52 + all 38 exact bands <= 0.38 dB on both seeds (f3-org, lead/lead2, leadrev, hall untouched)
V15CRAFT = R >= 15 and os.environ.get("C12T3_V15CRAFT", "1") == "1"    # v15: zero extra DYN splits; deeper 15/8 graduations (cells bar 5 kick-free, verse 1b 2+2, pump1 lap 2 2+2 toms, chorus 2a bare 57-58 & 2b 2+2 toms, middle c 2+2 toms, solo b 2+2 toms, pump2 lap 1 bare 85-86, chorus 3b 2+2 toms)
V16CLR = R >= 16 and os.environ.get("C12T3_V16CLR", "1") == "1"        # v16: F8 0.33 + KITBUS -1.84 + all 38 exact bands <= 0.22 dB
V16CRAFT = R >= 16 and os.environ.get("C12T3_V16CRAFT", "1") == "1"    # v16: zero extra DYN splits; riff 9+6 organ staircase & 15-16 hat double-taps, bare bar 25, v2a 47-48 9+6 organ fifths, v2b 49-50 ride bell pocket, v2c 55-56 hat double-taps, c2b 61-62 cr chimes, bare mid a 65-66 & solo a 77-78, pump2 87-88 octave cl shimmer, end 113-114 mel breath, t2 v19 / t4 v20 seams
V17CLR = R >= 17 and os.environ.get("C12T3_V17CLR", "1") == "1"        # v17: preserve F8 0.33, KITBUS -1.88, f3-org & low; Law 51 sub-100 Hz midpoint master EQ -> all 38 exact bands <= 0.18 dB (aim <= 0.14 dB)
V17CRAFT = R >= 17 and os.environ.get("C12T3_V17CRAFT", "1") == "1"    # v17: zero extra DYN splits; replace 6-hit tom fills inside quiet chambers (v1a/pump1/v2a/v2b/c2a/c3a) with single beat-15 floor-tom pickups, 15/8 (5:3, 9+6, 10:6) graduations & 4-stage pump2 glass + t2 v20 bar-1 seam
V18CLR = R >= 18 and os.environ.get("C12T3_V18CLR", "1") == "1"        # v18: Law 54 pre-master low-bus trim + 38-band master EQ (q preserved) -> all 38 exact bands <= 0.14 dB on both seeds; F8 0.33
V18CRAFT = R >= 18 and os.environ.get("C12T3_V18CRAFT", "1") == "1"    # v18: zero extra DYN splits; 15/8 (5:3, 9+6, 10:6) Dorian craft across riff/v1/pump1/v2/c2b/middle/solo/pump2/c3b/end + bar-4 groove_v displacement + t4 v22 seam
V19CLR = R >= 19 and os.environ.get("C12T3_V19CLR", "1") == "1"        # v19: preserve F8 0.33, KITBUS -1.95 & all 38 master EQ q/cutoffs; exact 38-band max <=0.13 dB on both seeds
V19CRAFT = R >= 19 and os.environ.get("C12T3_V19CRAFT", "1") == "1"    # v19: zero extra DYN splits; riff bar 13 & end bar 109 9+6 suspended breaks, pure-organ pump1 lap 1 unveil (wl/wr withheld, f3-org 3.8Hz/0.05 smooth shimmer), pump2 glass bars 86/88 cr shimmers, loud-bar odd-TEN hats + single-inner-bar climax flourishes + alternating snare ghosts + v1b/c3b 9+6 bells + t4 v23 seam
T = {}
SECT = {}
PUMPS = []                   # (first bar, bars, [cents of each bar])
RND = {g: random.Random(f"c12t3-{g}") for g in ("gl", "gr", "wl", "wr")}
PM = 0.6


def nm(n):
    return f"{NAMES[n % 12]}{n // 12 - 1}"


def note(track, at, ln, midi, vel, cents=0.0, **expr):
    """a note or a chord (`midi`: a number or a list), `cents` above the written key"""
    semis = math.floor(cents / 100 + 1e-9); bend = round(cents / 100 - semis, 5)
    ms = midi if isinstance(midi, (list, tuple)) else [midi]
    n = {"at": round(at, 5), "len": round(ln, 5), "pitch": ",".join(nm(x + semis) for x in ms), "vel": round(min(1.0, max(0.05, vel)), 3), "bend": bend}
    if expr: n["expr"] = expr
    T.setdefault(track, []).append(n)


def drum(track, piece, at, vel):
    T.setdefault(track, []).append({"at": round(at, 5), "pitch": piece, "vel": round(min(1.0, max(0.05, vel)), 3)})


def bar(b):
    return b * BAR


def fhz(midi, cents=0.0):
    return A4 * 2 ** ((midi - 69) / 12) * 2 ** (cents / 1200)


def org_triad(at, ln, root_midi, minor, vel, cents=0.0):
    """v4: pure 10:12:15 minor (1 : 6/5 : 3/2) or pure 4:5:6 major (1 : 5/4 : 3/2) Hz triad on song-local pure-octave f3-org."""
    f0 = fhz(root_midi, cents); r3 = 6 / 5 if minor else 5 / 4
    for f in (f0, f0 * r3, f0 * 1.5):
        T.setdefault("org", []).append({"at": round(at, 5), "len": round(ln, 5), "pitch": f"{f:.4f}".rstrip("0").rstrip(".") + "hz", "vel": round(min(1.0, max(0.05, vel)), 3)})


FIVE = (0, 3, 6, 9, 12)      # five threes
THREE = (0, 5, 10)           # three fives
FS = 42                      # F#2
# THE HOOK: semitones above the root; (the album's hook with its sevenths as sixths)
RH = [2, 4, 1, 1, 2, 5]
PH_A = [0, 7, 5, 3, 5, 7]
PH_B = [0, 9, 7, 5, 3, 5]
PH_C = [9, 12, 9, 7, 3, 0]
HOOK = [PH_A, PH_B, PH_A, PH_C]
# THE RIFF: five groups of three eighths; (semitones above F#2, muted?, eighths)
RIFF_A = [(0, 1, 1), (0, 1, 1), (3, 0, 1), (0, 1, 1), (0, 1, 1), (5, 0, 1), (0, 1, 1), (0, 1, 1), (9, 0, 1), (7, 0, 2), (5, 0, 1), (3, 0, 1), (-2, 0, 1), (0, 0, 1)]
RIFF_B = [(0, 1, 1), (0, 1, 1), (9, 0, 1), (0, 1, 1), (0, 1, 1), (7, 0, 1), (0, 1, 1), (0, 1, 1), (3, 0, 1), (5, 0, 2), (3, 0, 1), (0, 0, 1), (-2, 0, 1), (-5, 0, 1)]
# THE CHORUS: (root's MIDI note, eighths, the keys' triad)
CHORDS = [[(42, 15, (54, 57, 61))], [(35, 15, (54, 59, 63))], [(42, 15, (54, 57, 61))], [(33, 9, (52, 57, 61)), (35, 6, (54, 59, 63))]]
SOLO_CHORDS = [[(33, 15, (57, 61, 64))], [(40, 15, (52, 56, 59))], [(35, 15, (54, 59, 63))], [(37, 9, (56, 61, 64)), (40, 6, (52, 56, 59))]]
# the two clean cells: five eighths (F#m) and three eighths (the sixth on top)
CELL5 = [54, 61, 66, 69, 61]             # F#3 C#4 F#4 A4 C#4
CELL3 = [78, 75, 73]                     # F#5 D#5 C#5


def tune(track, at, phrases, vel, base=66, cents=0.0, gate=0.96):
    t = at
    for ph in phrases:
        for s, d in zip(ph, RH):
            note(track, t, d * E8 * gate, base + s, vel * (1.0 if d >= 2 else 0.9), cents); t += d * E8
    return t


def riff(b, cells, gtrs=("gl", "gr"), bass=True, vel=0.8, cents=0.0, prog2=False):
    for i, cell in enumerate(cells):
        t = bar(b + i); e_ = 0
        for s, mute, ln in cell:
            sh = (5, -2, 3, 5)[i % 4] if (prog2 and e_ >= 9) else 0
            for g in gtrs:
                j = RND[g].gauss(0, 0.004) if g != "gl" else 0.0
                v = vel * (0.78 if mute else 1.0) * (1 + RND[g].uniform(-0.04, 0.04))
                if mute: note(g, t + j, E8 * ln * 0.9, FS + s + sh, v, cents, pm=PM)
                else: note(g, t + j, E8 * ln * 0.97, FS + s + sh, v, cents)
            if bass:
                bp = (FS - 12 + sh) if mute else (FS + s + sh - (12 if (s + sh) >= 3 else 0))
                note("bass", t, E8 * ln * (0.8 if mute else 0.95), bp, vel * (0.8 if mute else 0.95), cents)
            t += E8 * ln; e_ += ln


def cells(b, n, vel=0.5, cents=0.0, five="cl", three="cr"):
    """the two clean cells: v1-v2 five eighths against three; v3 true 10:6 polymeter (CELL5 on TEN threes of sixteenths vs CELL3 on SIX fives of sixteenths)"""
    for i in range(n):
        if R >= 3:
            for k, sx in enumerate(TEN):
                note(five, bar(b + i) + sx * S16, S16 * 3.4, CELL5[k % 5], vel + (0.1 if k % 5 == 0 else 0), cents)
            if three:
                for k, sx in enumerate(SIX):
                    note(three, bar(b + i) + sx * S16, S16 * 4.6, CELL3[k % 3], vel * 0.85 + (0.1 if k % 3 == 0 else 0), cents)
        else:
            for e in range(15):
                note(five, bar(b + i) + e * E8, E8 * 1.8, CELL5[e % 5], vel + (0.1 if e % 5 == 0 else 0), cents)
                if three: note(three, bar(b + i) + e * E8, E8 * 1.6, CELL3[e % 3], vel * 0.85 + (0.1 if e % 3 == 0 else 0), cents)


def groove_v(b, n, vel=1.0, crash=True, ride=False, two=False):
    """the verse: the hat counts five threes, the kick three fives; the snare on the third and fifth of the five.
    two (v2): the hat counts the TEN (threes of sixteenths: every second stroke is the old five) and the kick the SIX (fives of sixteenths)"""
    for i in range(n):
        t = bar(b + i)
        if crash and i % 4 == 0: drum("cym", "c", t, 0.85 * vel)
        if two:
            for k, s in enumerate(TEN):
                if V9CRAFT and i % 2 == 1 and k in (1, 5, 9): drum("ride", "rb", t + s * S16, 0.48 * vel)
                else: drum("hat", "h", t + s * S16, (0.66 if k % 2 == 0 else 0.52) * vel)
            for s in SIX: drum("kick", "k", t + s * S16, (0.92 if s == 0 else 0.82 if s % 10 == 0 else 0.7) * vel)
            for e in (((4.5, 11.5) if (V18CRAFT and i % 4 == 3) else (6, 10.5)) if (V9CRAFT and i % 2 == 1) else (6, 12)): drum("snare", "s", t + e * E8, 0.9 * vel)
            for e in (8, 14): drum("snare", "g", t + e * E8, 0.4 * vel)
            if V9CRAFT and i % 2 == 1:
                drum("toms", "t2", t + 12.5 * E8, 0.56 * vel); drum("toms", "t3", t + 13.5 * E8, 0.58 * vel); drum("toms", "ft", t + 14.5 * E8, 0.64 * vel)
            if V9CRAFT and i % 4 == 3: drum("cym", "c", t + 7.5 * E8, 0.68 * vel)
            continue
        for e in range(15):
            if ride:
                if e in FIVE: drum("ride", "rb", t + e * E8, 0.55 * vel)
                else: drum("ride", "rd", t + e * E8, 0.42 * vel)
            else: drum("hat", "h", t + e * E8, (0.64 if e in FIVE else 0.4) * vel)
        for e in THREE: drum("kick", "k", t + e * E8, (0.92 if e == 0 else 0.82) * vel)
        for e in (6, 12): drum("snare", "s", t + e * E8, 0.9 * vel)
        for e in (8, 14): drum("snare", "g", t + e * E8, 0.4 * vel)


def groove_c(b, n, vel=1.0, roll=False, two=False, ride=False, prog=False):
    """the chorus: the crash-ride counts five, the kick three, one snare a bar on the fourth of the five.
    two (v2): the crash-ride counts the TEN and (but under a roll) the kick the SIX"""
    for i in range(n):
        t = bar(b + i)
        if i % 4 == 0: drum("cym", "c", t, 0.95 * vel)
        if two:
            for k, s in enumerate(TEN):
                if ride: drum("ride", "rb" if k % 2 == 0 else "rd", t + s * S16, (0.66 if k == 0 else 0.58 if k % 2 == 0 else 0.44) * vel)
                elif prog and V9CRAFT and i % 2 == 1: drum("ride", "rb" if k % 2 == 0 else "rd", t + s * S16, (0.64 if k == 0 else 0.54 if k % 2 == 0 else 0.42) * vel)
                else: drum("cym", "x", t + s * S16, (0.7 if k == 0 else 0.56 if k % 2 == 0 else 0.48) * vel)
            if roll:
                if R >= 3:
                    for s in SIX: drum("kick", "k", t + s * S16, (0.95 if s == 0 else 0.84 if s % 10 == 0 else 0.74) * vel)
                    for s in TEN:
                        if s not in SIX and s != 18: drum("kick", "k", t + s * S16, 0.58 * vel)
                else:
                    for e in THREE: drum("kick", "k", t + e * E8, (0.95 if e == 0 else 0.84) * vel)
                    drum("kick", "k", t + 13 * E8, 0.72 * vel)
                    for e in range(15):
                        if e not in THREE and e not in (9, 13): drum("kick", "k", t + e * E8, 0.6 * vel)
            else:
                for s in SIX: drum("kick", "k", t + s * S16, (0.95 if s == 0 else 0.84 if s % 10 == 0 else 0.72) * vel)
            drum("snare", "s", t + 9 * E8, 0.98 * vel)
            if prog and V9CRAFT and i % 2 == 1:
                drum("toms", "t1", t + 11 * E8, 0.60 * vel); drum("toms", "t2", t + 12.5 * E8, 0.62 * vel); drum("snare", "g", t + 13 * E8, 0.56 * vel); drum("toms", "ft", t + 14 * E8, 0.66 * vel)
            if prog and V9CRAFT and i % 4 == 3: drum("cym", "c", t + 6 * E8, 0.70 * vel)
            continue
        for e in FIVE: drum("cym", "x", t + e * E8, (0.7 if e == 0 else 0.55) * vel)
        for e in THREE: drum("kick", "k", t + e * E8, (0.95 if e == 0 else 0.84) * vel)
        drum("snare", "s", t + 9 * E8, 0.98 * vel)
        drum("kick", "k", t + 13 * E8, 0.72 * vel)
        if roll:
            for e in range(15):
                if e not in THREE and e not in (9, 13): drum("kick", "k", t + e * E8, 0.6 * vel)


def fill(b, vel=0.85, groups=1):
    """sixteenths down the toms over the last group (or two) of three eighths"""
    t = bar(b) + (15 - 3 * groups) * E8
    seq = (["s", "s", "t1", "t1", "s", "t1"] if groups == 2 else []) + ["t1", "t2", "t2", "t3", "ft", "ft2"]
    for i, p in enumerate(seq): drum("snare" if p == "s" else "toms", p, t + i * E8 / 2, vel * (0.75 + 0.25 * i / len(seq)))


def toms53(b, n, vel=0.6):
    """5 against 3 on two drums: the low one (F#2) counts three fives, the high one (C#3) five threes"""
    for i in range(n):
        t = bar(b + i)
        drum("toms", "ft2", t, 0.9 * vel)
        for e in THREE[1:]: drum("toms", "ft", t + e * E8, 0.82 * vel)
        for e in FIVE[1:]: drum("toms", "t2", t + e * E8, 0.66 * vel)


def chords(b, n, vel=0.86, cents=0.0, walls=True, chug=True, bass=True, keys="org", drums=True, roll=False, two=False, prog=None, ride=False, cprog=False, breath=False, gallop=False):
    P = prog or CHORDS
    for i in range(n):
        e0 = 0
        for root, eighths, triad in P[i % 4]:
            t = bar(b + i) + e0 * E8
            open_w = (breath == "all") or (breath and (i % 2 == 0))
            if walls and not (open_w and e0 >= 9):
                we = min(eighths, 9 - e0) if open_w else eighths
                for w in ("wl", "wr"): note(w, t + RND[w].gauss(0, 0.004), we * E8 * 0.985, [root, root + 7, root + 12], vel * (1 + RND[w].uniform(-0.03, 0.03)), cents)
            if keys:
                if V4ORG and keys == "org":
                    rm = {42: (54, True), 35: (59, False), 33: (57, False), 40: (52, False), 37: (61, True)}[root]
                    org_triad(t, eighths * E8 * 0.99, rm[0], rm[1], 0.62 * vel, cents)
                else:
                    note(keys, t, eighths * E8 * 0.99, list(triad), 0.6 * vel, cents)
            if R >= 3 and two:
                s0, s1 = e0 * 2, (e0 + eighths) * 2
                if chug:
                    for sx in range(s0, s1, 6):
                        if open_w and sx >= 18: continue
                        for g in ("gl", "gr"):
                            j = RND[g].gauss(0, 0.004) if g != "gl" else 0.0
                            note(g, bar(b + i) + sx * S16 + j, S16 * 2.85, [root, root + 7], vel * 0.95, cents)
                            if gallop:
                                note(g, bar(b + i) + (sx + 3) * S16 + j, S16 * 1.45, root, vel * 0.74, cents, pm=PM)
                                note(g, bar(b + i) + (sx + 4.5) * S16 + j, S16 * 1.35, root, vel * 0.68, cents, pm=PM)
                            else:
                                note(g, bar(b + i) + (sx + 3) * S16 + j, S16 * 2.7, root, vel * 0.72, cents, pm=PM)
                if bass:
                    br = root - 12 if root >= 40 else root
                    if e0 == 0 and eighths == 15:
                        for sx in SIX: note("bass", bar(b + i) + sx * S16, S16 * 4.6, br, 0.9 * vel, cents)
                    else:
                        sx = s0
                        while sx < s1:
                            ln = min(5, s1 - sx); note("bass", bar(b + i) + sx * S16, S16 * ln * 0.92, br, 0.9 * vel, cents); sx += ln
            else:
                for e in range(e0, e0 + eighths, 3):                           # each group of three: a chord for two eighths, the root muted for one
                    if chug:
                        for g in ("gl", "gr"):
                            j = RND[g].gauss(0, 0.004) if g != "gl" else 0.0
                            note(g, bar(b + i) + e * E8 + j, E8 * 1.9, [root, root + 7], vel * 0.95, cents)
                            note(g, bar(b + i) + (e + 2) * E8 + j, E8 * 0.88, root, vel * 0.7, cents, pm=PM)
                    if bass: note("bass", bar(b + i) + e * E8, E8 * 2.8, root - 12 if root >= 40 else root, 0.9 * vel, cents)
            e0 += eighths
    if drums: groove_c(b, n, roll=roll, two=two, ride=ride, prog=cprog)


def melody(b, ending, vel=0.86, cents=0.0, base=0):
    """the chorus's tune, four bars: the fifth, the SIXTH, the octave; (semitones above F#4, eighths)"""
    M = [[(7, 9), (5, 3), (7, 3)], [(9, 9), (7, 3), (9, 3)], [(12, 9), (10, 3), (7, 3)], ending]
    for i, ph in enumerate(M):
        t = bar(b + i); assert sum(d for _, d in ph) == 15
        for s, d in ph: note("lead", t, d * E8 * 0.97, 66 + s + base, vel, cents); t += d * E8


def counter(b, ending, vel=0.78, cents=0.0):
    """v3: Dorian counter-line on lead2 in chorus 2 & 3, answering melody's holds in minor thirds (A) and major sixths (D#)"""
    C = [[(3, 6), (5, 3), (3, 3), (0, 3)], [(5, 6), (7, 3), (9, 3), (5, 3)], [(7, 6), (9, 3), (7, 3), (3, 3)], ending]
    for i, ph in enumerate(C):
        t = bar(b + i); assert sum(d for _, d in ph) == 15
        for s, d in ph: note("lead2", t, d * E8 * 0.96, 66 + s, vel, cents); t += d * E8


def counter53(b, vel=0.82, cents=0.0):
    """v5: soaring 5:3 Dorian counter-line on lead2 in chorus 3 bars 5-8 (FIVE 3-eighth pulses per 15/8 bar!)"""
    C5 = [[3, 7, 10, 9, 7], [5, 9, 12, 9, 7], [7, 10, 12, 15, 12], [10, 12, 14, 12, 9]]
    for i, row in enumerate(C5):
        for k, sc in enumerate(row):
            note("lead2", bar(b + i) + FIVE[k] * E8, 3 * E8 * 0.95, 66 + sc, vel, cents)


def pump(b, laps, vel=0.86, lead_base=66, hard_from=None, two=False, glass_until=0, lap2_escalate=False, unveil_until=0):
    """THE PUMP: a bar a chord, each a pure minor third above the last (folded to stay near the written key)"""
    cs = []
    for k in range(4 * laps):
        c = k * THIRD
        while c >= 600: c -= 1200
        cs.append(c); t = bar(b + k); hard = hard_from is not None and k >= hard_from
        glass = k < glass_until; unveil = (not glass) and (k < unveil_until)
        if not glass and not (V19CRAFT and unveil):
            for w in ("wl", "wr"): note(w, t + RND[w].gauss(0, 0.004), BAR * 0.985, [FS, FS + 7, FS + 12], vel * (0.72 if unveil else 1.0), c)
        elif V19CRAFT and unveil:
            for w in ("wl", "wr"): RND[w].gauss(0, 0.004)
        if R >= 3 and two:
            if not glass and not unveil:
                for sx in range(0, 30, 6):
                    for g in ("gl", "gr"):
                        j = RND[g].gauss(0, 0.004) if g != "gl" else 0.0
                        note(g, t + sx * S16 + j, S16 * 2.85, [FS, FS + 7], vel * 0.95, c)
                        if V15CRAFT:
                            note(g, t + (sx + 3) * S16 + j, S16 * 1.45, FS, vel * 0.74, c, pm=PM); note(g, t + (sx + 4.5) * S16 + j, S16 * 1.35, FS, vel * 0.68, c, pm=PM)
                        else:
                            note(g, t + (sx + 3) * S16 + j, S16 * 2.7, FS, vel * 0.72, c, pm=PM)
            if glass:
                note("bass", t, BAR * 0.98, FS - 12, 0.72 * vel, c)
                if V9CRAFT:
                    for _e in FIVE: drum("ride", "rb" if _e == 0 else "rd", t + _e * E8, 0.38 if _e == 0 else 0.28)
                    if not (V14CRAFT and k < 4):
                        for _k, _sx in enumerate(TEN): drum("hat", "h", t + _sx * S16, 0.36 if _k % 2 == 0 else 0.28)
                for m, sx in enumerate(TEN): note("cl", t + sx * S16, S16 * 3.4, CELL5[m % 5] + (12 if (V16CRAFT and k in (2, 3) and m % 5 == 0) else 0), 0.46 + (0.08 if m % 5 == 0 else 0), c)
                if V19CRAFT and k in (1, 3): note("cr", t + 9 * E8, 6 * E8 * 0.94, [78, 85], 0.38, c)
                if not (V15CRAFT and k < 2):
                    for m, sx in enumerate(SIX): note("cr", t + sx * S16, S16 * 4.6, CELL3[m % 3], 0.38 + (0.08 if m % 3 == 0 else 0), c)
                if V15CRAFT and k < 4:
                    if V17CRAFT:
                        if k in (2, 3): note("mel", t, 9 * E8 * 0.97, [54, 57, 61], 0.42, c); note("mel", t + 9 * E8, 6 * E8 * 0.97, [66, 69, 73], 0.42, c)
                    else: note("mel", t, BAR * 0.99, [54, 57, 61], 0.42, c)
            elif unveil:
                note("bass", t, BAR * 0.98, FS - 12, 0.82 * vel, c)
            else:
                for sx in SIX: note("bass", t + sx * S16, S16 * 4.6, FS - 12, 0.9 * vel, c)
        else:
            for e in FIVE:
                if not glass:
                    for g in ("gl", "gr"):
                        j = RND[g].gauss(0, 0.004) if g != "gl" else 0.0
                        note(g, t + e * E8 + j, E8 * 1.9, [FS, FS + 7], vel * 0.95, c); note(g, t + (e + 2) * E8 + j, E8 * 0.88, FS, vel * 0.7, c, pm=PM)
                note("bass", t + e * E8, E8 * 2.8, FS - 12, (0.78 if glass else 0.9) * vel, c)
        if V4ORG: org_triad(t, BAR * 0.99, 54, True, (0.76 if (glass or unveil) else 0.62) * vel, c)
        else: note("org", t, BAR * 0.99, [54, 57, 61], 0.55 * vel, c)
        tune("lead", t, [PH_A], (0.76 if glass else 0.84) + (0.04 if hard else 0), base=lead_base + (12 if hard else 0), cents=c)
        if V4PUMP and hard: tune("lead2", t, [PH_A], 0.80, base=lead_base, cents=c)
        elif lap2_escalate and k >= 4:
            tune("lead2", t, [[3, 10, 7, 5, 7, 10]], 0.72, base=lead_base, cents=c); toms53(b + k, 1, vel=0.56)
            if V18CRAFT and k >= 6: note("cr", t + 9 * E8, 6 * E8 * 0.94, [73, 78], 0.42, c)
        if V18CRAFT and V4PUMP and hard and k in (10, 11, 14, 15):
            note("cl" if k % 2 == 0 else "cr", t + 9 * E8, 6 * E8 * 0.94, [73, 78] if k % 2 == 0 else [75, 81], 0.44, c)
        if (glass and not ((V17CRAFT and k < 6) or (V14CRAFT and k < 4))) or (V14CRAFT and hard and (not V15CRAFT or k >= 12)): toms53(b + k, 1, vel=0.52 if glass else 0.48)
        if k % 4 == 0: drum("cym", "c", t, 0.65 if glass else 0.9)
        if glass:
            if k == 7: fill(b + k, vel=0.88, groups=1 if V17CRAFT else 2)
        elif unveil:
            if not V17CRAFT and not (V15CRAFT and k < 3) and not (V14CRAFT and k < 2): drum("kick", "k", t, 0.78); drum("snare", "s", t + 9 * E8, 0.86)
        elif two:
            if V14CRAFT and (lap2_escalate or (hard and k < 12)):
                for j, s in enumerate(TEN):
                    drum("hat", "h", t + s * S16, 0.66 if j % 2 == 0 else 0.52)
                    if V15CRAFT and (j % 2 == 1 or (V19CRAFT and k in (6, 10))): drum("hat", "h", t + (s + 1.5) * S16, 0.38 if j % 2 == 0 else 0.44)
            else:
                for j, s in enumerate(TEN):
                    drum("ride", "rb" if j % 2 == 0 else "rd", t + s * S16, 0.58 if j % 2 == 0 else 0.44)
                    if V15CRAFT and hard and j % 2 == 1: drum("hat", "h", t + (s + 1.5) * S16, 0.46)
            for s in SIX: drum("kick", "k", t + s * S16, 0.92 if s == 0 else 0.82 if s % 10 == 0 else 0.72)
            for e in (6, 12): drum("snare", "s", t + e * E8, 0.9)
            if V19CRAFT and k in (5, 7, 9, 11):
                for _egp in (8, 14): drum("snare", "g", t + _egp * E8, 0.40)
            if hard:
                for s in TEN:
                    if s not in SIX and s not in (12, 24): drum("kick", "k", t + s * S16, 0.58)
                if V14CRAFT:
                    for _eg in (10, 14): drum("snare", "g", t + _eg * E8, 0.42)
        else:
            for e in range(15): drum("ride", "rb" if e in FIVE else "rd", t + e * E8, 0.55 if e in FIVE else 0.4)
            for e in THREE: drum("kick", "k", t + e * E8, 0.92 if e == 0 else 0.82)
            for e in (6, 12): drum("snare", "s", t + e * E8, 0.9)
            if hard:
                for e in range(15):
                    if e not in THREE and e not in (6, 12): drum("kick", "k", t + e * E8, 0.6)
    PUMPS.append((b, 4 * laps, cs))
    return 4 * laps * THIRD - 1200 * laps                                    # where the next bar would be: laps * 62.565 cents


def solo(b, cents=0.0):
    S = [
        # v3: composed over SOLO_CHORDS (A -> E -> B -> C#m-E, twice) in F#4-F#6 (no shrill B6)
        [(69, 3), (73, 6), (76, 3), (73, 1), (71, 2)],
        [(76, 3), (80, 6), (78, 3), (76, 1), (75, 2)],
        [(75, 3), (78, 6), (81, 3), (78, 1), (75, 2)],
        [(73, 3), (76, 3), (80, 3), (76, 2), (75, 1), (73, 3)],
        [(76, 1), (78, 1), (81, 1), (85, 3), (83, 1), (81, 2), (80, 1), (81, 2), (76, 3)],
        [(80, 1), (83, 1), (88, 3), (87, 1), (85, 2), (83, 1), (80, 2), (76, 1), (80, 3)],
        [(78, 1), (83, 1), (87, 3), (90, 3), (88, 1), (87, 2), (85, 1), (83, 3)],
        [(85, 1), (88, 2), (87, 1), (85, 2), (83, 3), (88, 3), (85, 1), (83, 1), (80, 1)],
    ] if V3ARR else [[(73, 3), (78, 6), (76, 1), (75, 2), (73, 3)],
         [(75, 3), (71, 3), (75, 1), (78, 2), (81, 6)],
         [(80, 1), (81, 2), (80, 1), (78, 2), (76, 1), (78, 2), (73, 6)],
         [(76, 1), (73, 1), (69, 1), (73, 1), (76, 1), (81, 3), (83, 2), (78, 1), (75, 1), (71, 3)],
         [(78, 1), (81, 1), (85, 1), (81, 1), (78, 1), (81, 1), (85, 1), (88, 2), (87, 1), (85, 2), (81, 3)],
         [(83, 1), (87, 1), (90, 1), (87, 1), (83, 1), (87, 1), (90, 3), (88, 1), (87, 2), (83, 3)],
         [(85, 1), (87, 1), (88, 1), (90, 3), (92, 1), (93, 2), (92, 1), (90, 2), (85, 3)],
         [(81, 1), (85, 1), (88, 1), (93, 3), (92, 1), (90, 2), (87, 1), (90, 2), (95, 3)]]
    for i, ph in enumerate(S):
        t = bar(b + i); assert sum(d for _, d in ph) == 15, (i, sum(d for _, d in ph))
        for p, d in ph: note("lead", t, d * E8 * (0.99 if d < 2 else 0.97), p, 0.84 + 0.02 * (i // 4) + (0.04 if d >= 3 else 0), cents); t += d * E8


def compose():
    sec = 0

    def section(name, bars):
        nonlocal sec
        SECT[name] = (sec, bars); sec += bars
        return SECT[name][0]

    # ---- the cells ---------------------------------------------------------------------------------------------
    b = section("cells", 8)
    for i in range(8):
        if R >= 3:
            for k, sx in enumerate(TEN):
                note("cl", bar(b + i) + sx * S16, S16 * 3.4, CELL5[k % 5] + (12 if (V17CRAFT and i == 1 and k == 0) else 0), 0.48 + 0.02 * i + (0.1 if k % 5 == 0 else 0))
            if i >= 2:
                for k, sx in enumerate(SIX):
                    note("cr", bar(b + i) + sx * S16, S16 * 4.6, CELL3[k % 3], 0.4 + 0.02 * i + (0.1 if k % 3 == 0 else 0))
            if i >= 4:
                for sx in SIX: note("bass", bar(b + i) + sx * S16, S16 * 4.6, FS - 12, 0.6 + 0.03 * (i - 4))
                if not ((V17CRAFT and i in (4, 5)) or (V15CRAFT and i == 4)):
                    for sx in SIX: drum("kick", "k", bar(b + i) + sx * S16, (0.62 if sx % 10 == 0 else 0.50) + 0.05 * (i - 4))
                if V12CRAFT:
                    note("mel", bar(b + i), 9 * E8 * 0.97, [54, 61], 0.35 + 0.03 * (i - 4))
                    note("mel", bar(b + i) + 9 * E8, 6 * E8 * 0.97, [54, 63, 66] if i % 2 == 0 else [57, 61, 66], 0.38 + 0.03 * (i - 4))
                    if i == 7: org_triad(bar(b + i) + 9 * E8, 6 * E8 * 0.96, 54, True, 0.44)
                else:
                    if not (V17CRAFT and i < 6): note("mel", bar(b + i), BAR * 0.99, [54, 61], 0.35 + 0.03 * (i - 4))
            if i >= 6:
                for k, sx in enumerate(TEN): drum("hat", "h", bar(b + i) + sx * S16, 0.52 if k % 2 == 0 else 0.40)
        else:
            for e in range(15):
                note("cl", bar(b + i) + e * E8, E8 * 1.8, CELL5[e % 5], 0.48 + 0.02 * i + (0.1 if e % 5 == 0 else 0))
                if i >= 2: note("cr", bar(b + i) + e * E8, E8 * 1.6, CELL3[e % 3], 0.4 + 0.02 * i + (0.1 if e % 3 == 0 else 0))
            if i >= 4:
                for e in FIVE: note("bass", bar(b + i) + e * E8, E8 * 2.8, FS - 12, 0.6 + 0.03 * (i - 4))
                for e in THREE: drum("kick", "k", bar(b + i) + e * E8, 0.6 + 0.05 * (i - 4))
                note("mel", bar(b + i), BAR * 0.99, [54, 61], 0.35 + 0.03 * (i - 4))
            if i >= 6:
                for e in FIVE: drum("hat", "h", bar(b + i) + e * E8, 0.5)
    for g in ("wl", "wr"): note(g, bar(b + 7), BAR * 0.99, [FS, FS + 7, FS + 12], 0.6)
    fill(b + 7, groups=2)
    # ---- the riff ----------------------------------------------------------------------------------------------
    b = section("riff", 8)
    if V6CRAFT:
        if V10CRAFT:
            riff(b, [RIFF_A, RIFF_B], gtrs=("gl",), vel=0.74, prog2=V11CRAFT); cells(b, 2, vel=0.50); toms53(b, 2, vel=0.56); drum("cym", "c", bar(b), 0.78)
            for _i in range(2):
                drum("kick", "k", bar(b + _i), 0.74)
                for _e in FIVE: drum("ride", "rb" if _e == 0 else "rd", bar(b + _i) + _e * E8, 0.44 if _e == 0 else 0.34)
            fill(b + 1)
        else:
            riff(b, [RIFF_A, RIFF_B], gtrs=("gl",), vel=0.78); cells(b, 2, vel=0.46); toms53(b, 2, vel=0.52); groove_v(b, 2); fill(b + 1)
        riff(b + 2, [RIFF_A, RIFF_B], vel=0.82, prog2=(V11CRAFT and not V14CRAFT)); groove_v(b + 2, 2); fill(b + 3)
        if V19CRAFT:
            for _ir in (2, 3):
                for _jr, _sxr in enumerate(TEN):
                    if _jr % 2 == 1: drum("hat", "h", bar(b + _ir) + (_sxr + 1.5) * S16, 0.42)
        if V11CRAFT:
            if V18CRAFT:
                org_triad(bar(b + 2) + 9 * E8, 6 * E8 * 0.96, 57, True, 0.44)
                drum("toms", "ft", bar(b + 2) + 10 * E8, 0.50); drum("toms", "t2", bar(b + 2) + 12 * E8, 0.46)
                note("mel", bar(b + 3) + 9 * E8, 6 * E8 * 0.96, [61, 66, 69], 0.44)
            if V17CRAFT:
                note("cl", bar(b + 3) + 9 * E8, 6 * E8 * 0.94, [63, 66, 71], 0.40); note("cr", bar(b + 3) + 9 * E8, 6 * E8 * 0.94, [64, 71], 0.36)
            for _k in (range(4, 8) if V14CRAFT else range(2, 8)):
                note("cl", bar(b + _k) + 9 * E8, 6 * E8 * 0.94, [61, 66, 69] if _k % 2 == 0 else [63, 66, 71], 0.42)
                note("cr", bar(b + _k) + 9 * E8, 6 * E8 * 0.94, [66, 73] if _k % 2 == 0 else [64, 71], 0.38)
        if V19CRAFT:
            _rnd_sv = {k: v.getstate() for k, v in RND.items()}
            _t13 = bar(b + 4)
            for _w in ("wl", "wr"): note(_w, _t13 + RND[_w].gauss(0, 0.004), 9 * E8 * 0.97, [FS, FS + 7, FS + 12], 0.86)
            note("bass", _t13, 9 * E8 * 0.97, FS - 12, 0.88)
            drum("cym", "c", _t13, 0.94); drum("kick", "k", _t13, 0.90); drum("snare", "s", _t13 + 9 * E8, 0.90)
            for _e13 in FIVE: drum("ride", "rb" if _e13 == 0 else "rd", _t13 + _e13 * E8, 0.48 if _e13 == 0 else 0.36)
            for _g13 in ("gl", "gr"):
                _j13 = RND[_g13].gauss(0, 0.004) if _g13 != "gl" else 0.0
                note(_g13, _t13 + 9 * E8 + _j13, 3 * E8 * 0.92, [FS + 5, FS + 12], 0.82); note(_g13, _t13 + 12 * E8 + _j13, 3 * E8 * 0.92, [FS + 7, FS + 14], 0.86)
            note("bass", _t13 + 9 * E8, 3 * E8 * 0.92, FS - 7, 0.86); note("bass", _t13 + 12 * E8, 3 * E8 * 0.92, FS - 5, 0.88)
            drum("toms", "t2", _t13 + 12 * E8, 0.66); drum("toms", "ft", _t13 + 13 * E8, 0.72); drum("toms", "ft2", _t13 + 14 * E8, 0.78)
            riff(b + 5, [RIFF_B, RIFF_A, RIFF_B], vel=0.84, prog2=V11CRAFT); groove_v(b + 5, 3, two=("riff" in LEVEL2)); toms53(b + 5, 3, vel=0.50)
            for _igr in (5, 7):
                for _egr in (8, 14): drum("snare", "g", bar(b + _igr) + _egr * E8, 0.40)
            for _j14, _sx14 in enumerate(TEN):
                if _j14 % 2 == 1: drum("hat", "h", bar(b + 5) + (_sx14 + 1.5) * S16, 0.44)
            for _k, _v in _rnd_sv.items(): RND[_k].setstate(_v)
            for _c_ in [RIFF_A, RIFF_B] * 2:
                for _ in _c_: RND["gl"].uniform(-0.04, 0.04); RND["gr"].gauss(0, 0.004); RND["gr"].uniform(-0.04, 0.04)
        else:
            riff(b + 4, [RIFF_A, RIFF_B] * 2, vel=0.84, prog2=V11CRAFT); groove_v(b + 4, 4, two=("riff" in LEVEL2)); (toms53(b + 6, 2, vel=0.50) if V14CRAFT else toms53(b + 4, 4, vel=0.50))
        for i in range(4):
            if V18CRAFT and i == 1:
                org_triad(bar(b + 4 + i) + 9 * E8, 6 * E8 * 0.97, 59, False, 0.46)
            else:
                f0 = fhz(54)
                _oat = bar(b + 4 + i) + (9 * E8 if (V16CRAFT and i < 2) else 0.0)
                _oln = (6 * E8 * 0.97) if (V16CRAFT and i < 2) else (BAR * 0.99)
                for f in (f0, f0 * 1.5, f0 * 2.0): T.setdefault("org", []).append({"at": round(_oat, 5), "len": round(_oln, 5), "pitch": f"{f:.4f}".rstrip("0").rstrip(".") + "hz", "vel": 0.44})
            if V16CRAFT and i >= 2:
                for _j, _sx in enumerate(TEN):
                    if _j % 2 == 1: drum("hat", "h", bar(b + 4 + i) + (_sx + 1.5) * S16, 0.44)
                if V18CRAFT: note("cr", bar(b + 4 + i) + 9 * E8, 6 * E8 * 0.94, [75, 78, 81] if i == 2 else [78, 81, 85], 0.42)
        fill(b + 7, groups=2)
    else:
        riff(b, [RIFF_A, RIFF_B] * 4, vel=0.82)
        if "riff" in LEVEL2: groove_v(b, 4); groove_v(b + 4, 4, two=True)
        else: groove_v(b, 8)
        fill(b + 3); fill(b + 7, groups=2)
    # ---- verse 1 -----------------------------------------------------------------------------------------------
    b = section("verse1", 12)
    if V9CRAFT:
        drum("cym", "c", bar(b), 0.76)
        for _i in range(4):
            _ti = bar(b + _i)
            _r1 = (FS, 45, 47, 40)[_i] if V11CRAFT else FS
            _wl1 = (9 * E8 if (V12CRAFT and not V14CRAFT and _i % 2 == 1) else BAR) * 0.985
            for _w in ("wl", "wr"): note(_w, _ti + RND[_w].gauss(0, 0.004), _wl1, [_r1, _r1 + 7, _r1 + 12], 0.68)
            if V14CRAFT and not (V17CRAFT and _i == 0): note("mel", _ti, BAR * 0.99, [_r1 + 12, _r1 + 19], 0.46)
            if V12CRAFT and (_i == 3 if V15CRAFT else _i % 2 == 1):
                note("cl", _ti + 9 * E8, 3 * E8 * 0.95, [_r1 + 12, _r1 + 19], 0.46); note("cr", _ti + 12 * E8, 3 * E8 * 0.95, [_r1 + 19, _r1 + 24], 0.44)
            if V18CRAFT and _i == 1: note("cr", _ti + 9 * E8, 6 * E8 * 0.94, [66, 75], 0.38)
            note("bass", _ti, BAR * 0.99, _r1 - 12 if _r1 >= 40 else _r1, 0.80)
            if not ((V17CRAFT and _i < 3) or (V13CRAFT and _i < 2)): drum("kick", "k", _ti, 0.72); drum("snare", "s", _ti + 9 * E8, 0.74)
            if not V12CRAFT or _i >= 2:
                for _e in (0, 6, 12): drum("ride", "rb" if _e == 0 else "rd", _ti + _e * E8, 0.44 if _e == 0 else 0.34)
        if V10CRAFT:
            riff(b + 4, [RIFF_A, RIFF_B] * 2, vel=0.82, prog2=V11CRAFT); groove_v(b + 4, 4, two=True)
            if V11CRAFT:
                for _k in range(4):
                    if not (V15CRAFT and _k < 2):
                        note("mel", bar(b + 4 + _k) + 9 * E8, 6 * E8 * 0.96, [61, 64, 66] if _k % 2 == 0 else [59, 63, 66], 0.44)
                        if V12CRAFT: note("cl" if _k % 2 == 0 else "cr", bar(b + 4 + _k) + 9 * E8, 6 * E8 * 0.94, [66, 73] if _k % 2 == 0 else [63, 71], 0.42)
                        if V17CRAFT:
                            _fv1 = fhz(54)
                            for _f in (_fv1, _fv1 * 1.5, _fv1 * 2.0): T.setdefault("org", []).append({"at": round(bar(b + 4 + _k) + 9 * E8, 5), "len": round(6 * E8 * 0.96, 5), "pitch": f"{_f:.4f}".rstrip("0").rstrip(".") + "hz", "vel": 0.40})
                if V15CRAFT: toms53(b + 6, 2, vel=0.46)
                if V19CRAFT:
                    note("cr", bar(b + 5) + 9 * E8, 6 * E8 * 0.94, [75, 78], 0.42)
                    for _iv1 in (4, 5, 6, 7):
                        for _jv1, _sxv1 in enumerate(TEN):
                            if _jv1 % 2 == 1 or _iv1 == 6: drum("hat", "h", bar(b + _iv1) + (_sxv1 + 1.5) * S16, 0.38 if _jv1 % 2 == 0 else 0.48)
                    for _ig1 in (5, 7):
                        for _eg1 in (8, 14): drum("snare", "g", bar(b + _ig1) + _eg1 * E8, 0.40)
            tune("lead", bar(b), HOOK, 0.84); tune("lead", bar(b + 4), HOOK, 0.84)
            drum("cym", "c", bar(b + 8), 0.78)
            for _i in (8, 9):
                _ti = bar(b + _i); org_triad(_ti, BAR * 0.985, 54, True, 0.56)
                if V12CRAFT and not (V16CRAFT and _i == 8): note("mel", _ti + 9 * E8, 6 * E8 * 0.96, [54, 63, 66] if _i == 8 else [59, 63, 66], 0.46)
                for _sx in SIX: note("bass", _ti + _sx * S16, S16 * 4.6, FS - 12, 0.76)
                if not (V13CRAFT and _i == 8): drum("kick", "k", _ti, 0.74)
                for _e in FIVE: drum("ride", "rb" if _e == 0 else "rd", _ti + _e * E8, 0.44 if _e == 0 else 0.34)
            cells(b + 8, 2, vel=0.52); toms53(b + 8, 2, vel=0.56); fill(b + 9)
            riff(b + 10, [RIFF_A, RIFF_B], vel=0.88, prog2=V11CRAFT); groove_v(b + 10, 2, two=True); cells(b + 10, 2, vel=0.44); toms53(b + 10, 2, vel=0.54)
            if V18CRAFT:
                note("cl", bar(b + 10) + 9 * E8, 6 * E8 * 0.94, [73, 78], 0.42); note("cr", bar(b + 11) + 9 * E8, 6 * E8 * 0.94, [75, 78], 0.44)
                for _j1, _sx1 in enumerate(TEN):
                    if _j1 % 2 == 1: drum("hat", "h", bar(b + 11) + (_sx1 + 1.5) * S16, 0.42)
                if V19CRAFT:
                    for _j1, _sx1 in enumerate(TEN):
                        if _j1 % 2 == 1: drum("hat", "h", bar(b + 10) + (_sx1 + 1.5) * S16, 0.42)
        else:
            riff(b + 4, [RIFF_A, RIFF_B] * 4, vel=0.82); groove_v(b + 4, 8, two=True)
            tune("lead", bar(b), HOOK, 0.84); tune("lead", bar(b + 4), HOOK, 0.84)
            cells(b + 8, 4, vel=0.44); toms53(b + 8, 4, vel=0.52)
        (drum("toms", "ft2", bar(b + 3) + 14 * E8, 0.72) if V17CRAFT else fill(b + 3)); fill(b + 7); fill(b + 11, groups=2)
    else:
        if V3ARR:
            cells(b, 4, vel=0.48, three=None)
            for i in range(4):
                for sx in SIX: note("bass", bar(b + i) + sx * S16, S16 * 4.6, FS - 12, 0.78)
            riff(b + 4, [RIFF_A, RIFF_B] * 4, vel=0.82)
        else:
            riff(b, [RIFF_A, RIFF_B] * 6, vel=0.8)
        if "verse1" in LEVEL2: groove_v(b, 4, vel=(0.82 if V3ARR else 1.0)); groove_v(b + 4, 8, two=True)
        else: groove_v(b, 12)
        tune("lead", bar(b), HOOK, 0.8); tune("lead", bar(b + 4), HOOK, 0.84)
        cells(b + 8, 4, vel=0.42, three=None)
        fill(b + 3); fill(b + 7); fill(b + 11, groups=2)
    # ---- chorus 1 ----------------------------------------------------------------------------------------------
    b = section("chorus1", 8)
    chords(b, 8, keys=(None if V3ARR else "org"), two="chorus1" in LEVEL2)
    melody(b, [(10, 6), (7, 3), (9, 6)]); melody(b + 4, [(10, 6), (12, 3), (9, 3), (5, 3)])
    fill(b + 3); fill(b + 7, groups=2)
    # ---- THE PUMP, twice round ---------------------------------------------------------------------------------
    b = section("pump1", 8)
    pump(b, 2, two="pump1" in LEVEL2, lap2_escalate=V6CRAFT, unveil_until=(4 if V9CRAFT else 0))
    (drum("toms", "ft2", bar(b + 3) + 14 * E8, 0.72) if V17CRAFT else fill(b + 3)); fill(b + 7, groups=2)
    # ---- verse 2: home -----------------------------------------------------------------------------------------
    b = section("verse2", 12)
    drum("cym", "c", bar(b), 0.95)
    if V3ARR:
        for i in range(4):
            if V11CRAFT and not V15CRAFT and not (V14CRAFT and i < 2):
                note("mel", bar(b + i), 9 * E8 * 0.97, [54, 57, 61], 0.54)
                note("mel", bar(b + i) + 9 * E8, 6 * E8 * 0.97, [61, 64, 66] if i % 2 == 0 else [59, 63, 66], 0.58)
            else:
                if not (V17CRAFT and i < 2): note("mel", bar(b + i), BAR * 0.99, [54, 57, 61], 0.56)
            if V4ORG:
                f0 = fhz(54)
                for f in (f0, f0 * 1.5, f0 * 2.0): T.setdefault("org", []).append({"at": round(bar(b + i), 5), "len": round(BAR * 0.99, 5), "pitch": f"{f:.4f}".rstrip("0").rstrip(".") + "hz", "vel": 0.44 if V15CRAFT else 0.34 if V14CRAFT else 0.48})
                if V16CRAFT and (i == 3 if V17CRAFT else i >= 2):
                    f1 = fhz(61)
                    for f in (f1, f1 * 1.5): T.setdefault("org", []).append({"at": round(bar(b + i) + 9 * E8, 5), "len": round(6 * E8 * 0.96, 5), "pitch": f"{f:.4f}".rstrip("0").rstrip(".") + "hz", "vel": 0.34})
                if V18CRAFT and i == 2: note("cl", bar(b + i) + 9 * E8, 6 * E8 * 0.94, [66, 75], 0.36)
            else:
                note("org", bar(b + i), BAR * 0.99, [54, 61, 66], 0.42)
        if V11CRAFT:
            _v2ch = [((54, True, 42, 4), (57, False, 33, 3), (59, True, 35, 4), (52, False, 40, 4)),
                     ((59, True, 35, 5), (52, False, 40, 4), (57, False, 33, 3), (61, True, 37, 3))]
            for _k in range(4):
                _ti = bar(b + 4 + _k); _ep = 0
                if V15CRAFT and not (V17CRAFT and _k < 2): note("mel", _ti, BAR * 0.99, [54, 57, 61] if _k % 2 == 0 else [54, 59, 63], 0.44)
                for _or, _mn, _br, _du in _v2ch[_k % 2]:
                    org_triad(_ti + _ep * E8, _du * E8 * 0.97, _or, _mn, 0.56)
                    note("bass", _ti + _ep * E8, _du * E8 * 0.93, _br, 0.80)
                    _ep += _du
                if not (V13CRAFT and _k < 2): drum("kick", "k", _ti, 0.72)
                for _e in ((0, 4, 7, 11) if _k % 2 == 0 else (0, 5, 9, 12)):
                    if not (V16CRAFT and _k < 2 and _e > 0): drum("ride", "rb" if _e == 0 else "rd", _ti + _e * E8, 0.46 if _e == 0 else 0.34)
            (cells(b + 6, 2, vel=0.44), toms53(b + 7, 1, vel=0.30) if V17CRAFT else toms53(b + 6, 2, vel=0.30)) if V14CRAFT else (cells(b + 4, 4, vel=0.44), toms53(b + 4, 4, vel=0.30))
            riff(b + 8, [RIFF_A, RIFF_B] * 2, vel=0.86, prog2=V11CRAFT)
            for _k in range(4):
                note("mel", bar(b + 8 + _k) + 9 * E8, 6 * E8 * 0.96, [61, 64, 66] if _k % 2 == 0 else [59, 63, 66], 0.44)
                if V17CRAFT and _k >= 2: note("cl" if _k == 2 else "cr", bar(b + 8 + _k) + 9 * E8, 6 * E8 * 0.94, [66, 73] if _k == 2 else [63, 71], 0.40)
        else:
            riff(b + 4, [RIFF_A, RIFF_B] * 4, vel=0.84)
    else:
        riff(b, [RIFF_A, RIFF_B] * 2, bass=False, vel=0.8); riff(b + 4, [RIFF_A, RIFF_B] * 4, vel=0.84)
    if V9CRAFT:
        for _i in range(4):
            if not V12CRAFT or (False if V17CRAFT else _i >= 2): drum("kick", "k", bar(b + _i), 0.70)
            if not V12CRAFT: drum("snare", "s", bar(b + _i) + 9 * E8, 0.68)
            if not V12CRAFT or (V15CRAFT and _i == 3) or (V13CRAFT and not V15CRAFT and _i >= 2):
                for _e in FIVE: drum("ride", "rb" if _e == 0 else "rd", bar(b + _i) + _e * E8, 0.44 if _e == 0 else 0.34)
        if V11CRAFT:
            groove_v(b + 8, 4, crash=False, two=True)
        else:
            groove_v(b + 4, 8, crash=False, two=True)
    elif "verse2" in LEVEL2: groove_v(b, 4, vel=(0.78 if V3ARR else 1.0), crash=False); groove_v(b + 4, 8, crash=False, two=True)      # v2: the second level arrives with the riff's bass
    else: groove_v(b, 12, crash=False)
    tune("bass", bar(b), HOOK, 0.92, base=54); tune("lead", bar(b + 4), HOOK, 0.84)
    cells(b + 8, 4, vel=0.42)
    if V7CRAFT:
        for _i in range(4):
            if V18CRAFT and _i % 2 == 1:
                org_triad(bar(b + 8 + _i), 9 * E8 * 0.97, 54, True, 0.42, 0.0); org_triad(bar(b + 8 + _i) + 9 * E8, 6 * E8 * 0.97, 59, False, 0.46, 0.0)
            else:
                org_triad(bar(b + 8 + _i), BAR * 0.99, 54, True, 0.42, 0.0)
        (toms53(b + 9, 3, vel=0.50) if V19CRAFT else (toms53(b + 10, 2, vel=0.50) if V14CRAFT else toms53(b + 8, 4, vel=0.50)))
        if V16CRAFT:
            for _iv in ((9, 10, 11) if V19CRAFT else (10, 11)):
                for _j, _sx in enumerate(TEN):
                    if _j % 2 == 1 or (V19CRAFT and _iv == 10): drum("hat", "h", bar(b + _iv) + (_sx + 1.5) * S16, 0.38 if _j % 2 == 0 else (0.48 if V19CRAFT else 0.44))
            if V19CRAFT:
                for _ig2 in (9, 11):
                    for _eg2 in (8, 14): drum("snare", "g", bar(b + _ig2) + _eg2 * E8, 0.40)
    (drum("toms", "ft2", bar(b + 3) + 14 * E8, 0.72) if V17CRAFT else fill(b + 3)); (drum("toms", "ft2", bar(b + 7) + 14 * E8, 0.74) if V17CRAFT else fill(b + 7)); fill(b + 11, groups=2)
    # ---- chorus 2 ----------------------------------------------------------------------------------------------
    b = section("chorus2", 8)
    if V9CRAFT:
        chords(b, 4, vel=0.84, walls=False, chug=False, bass=False, keys="org", drums=False, two="chorus2" in LEVEL2)
        drum("cym", "c", bar(b), 0.82)
        for _i in range(4):
            _ti = bar(b + _i); _e0 = 0
            for _rt, _ei, _tr in CHORDS[_i % 4]:
                note("bass", _ti + _e0 * E8, _ei * E8 * 0.98, _rt - 12 if _rt >= 40 else _rt, 0.80)
                if V15CRAFT:
                    if not (V17CRAFT and _i < 2): note("mel", _ti + _e0 * E8, _ei * E8 * 0.99, list(_tr), 0.54)
                elif V12CRAFT and _e0 >= 9: note("mel", _ti + _e0 * E8, _ei * E8 * 0.99, [p + 12 for p in _tr], 0.48)
                elif V12CRAFT and _e0 == 0 and _ei == 15:
                    note("mel", _ti, 9 * E8 * 0.97, list(_tr), 0.48); note("mel", _ti + 9 * E8, 6 * E8 * 0.97, [p + 12 for p in _tr], 0.50)
                else: note("mel", _ti + _e0 * E8, _ei * E8 * 0.99, list(_tr), 0.48)
                _e0 += _ei
            if not ((V17CRAFT and _i < 3) or (V13CRAFT and _i < 2)): drum("kick", "k", _ti, 0.76); drum("snare", "s", _ti + 9 * E8, 0.84)
            if not (V15CRAFT and _i < 2):
                for _e in FIVE: drum("ride", "rb" if _e == 0 else "rd", _ti + _e * E8, 0.46 if _e == 0 else 0.34)
        if V12CRAFT:
            chords(b + 4, 4, walls=False, chug=False, drums=False, two="chorus2" in LEVEL2)
            for _j in range(4):
                _ti = bar(b + 4 + _j); _e0 = 0
                for _rt, _ei, _tr in CHORDS[_j % 4]:
                    if not (V17CRAFT and _j < 2):
                        if _e0 >= 9: note("mel", _ti + _e0 * E8, _ei * E8 * 0.99, [p + 12 for p in _tr], 0.48)
                        elif _e0 == 0 and _ei == 15:
                            note("mel", _ti, 9 * E8 * 0.97, list(_tr), 0.44); note("mel", _ti + 9 * E8, 6 * E8 * 0.97, [p + 12 for p in _tr], 0.50)
                    _e0 += _ei
                if V16CRAFT and _j < 2: note("cr", _ti + 9 * E8, 6 * E8 * 0.95, [73, 78] if _j == 0 else [75, 78], 0.40)
                if V18CRAFT and _j >= 2: note("cl", _ti + 9 * E8, 6 * E8 * 0.94, [69, 73, 78] if _j == 2 else [71, 75, 78], 0.42)
        else:
            chords(b + 4, 4, walls=not V11CRAFT, chug=not V11CRAFT, two="chorus2" in LEVEL2, cprog=True)
    else:
        chords(b, 8, two="chorus2" in LEVEL2)
    melody(b, [(10, 6), (7, 3), (9, 6)]); melody(b + 4, [(10, 6), (12, 3), (9, 3), (5, 3)])
    if V3ARR: counter(b, [(3, 6), (5, 3), (5, 6)]); counter(b + 4, [(3, 6), (7, 3), (5, 3), (0, 3)])
    if V8CRAFT: (toms53(b + 6, 2, vel=0.50) if V15CRAFT else toms53(b + 4, 4, vel=0.46)); (cells(b + 6, 2, vel=0.40) if V15CRAFT else cells(b + 4, 4, vel=0.38))
    (drum("toms", "ft2", bar(b + 3) + 14 * E8, 0.74) if V17CRAFT else fill(b + 3)); drum("snare", "s", bar(b + 7) + 14 * E8, 0.95)
    # ---- the middle --------------------------------------------------------------------------------------------
    b = section("middle", 12)
    drum("cym", "c", bar(b), 0.7)
    if V9CRAFT:
        if V15CRAFT: cells(b + 8, 2, vel=0.46, three=None); cells(b + 10, 2, vel=0.46)
        elif V13CRAFT: cells(b + 8, 4, vel=0.46)
        elif not V12CRAFT: cells(b + 8, 4, vel=0.46)
        for _i, (_r3, _mn) in enumerate([(48, False), (52, True), (55, False), (49, True)]):
            org_triad(bar(b + _i), BAR * 0.99, _r3, _mn, 0.48 if V14CRAFT else 0.84, 0.0)
            if V14CRAFT:
                if not (V16CRAFT and _i < 2):
                    if V18CRAFT:
                        note("mel", bar(b + _i), 9 * E8 * 0.97, [_r3, _r3 + (3 if _mn else 4), _r3 + 7, _r3 + 12], 0.56)
                        note("mel", bar(b + _i) + 9 * E8, 6 * E8 * 0.97, [_r3 + 12, _r3 + 19], 0.56)
                    else:
                        note("mel", bar(b + _i), BAR * 0.99, [_r3, _r3 + (3 if _mn else 4), _r3 + 7, _r3 + 12], 0.58)
            elif V11CRAFT: note("mel", bar(b + _i) + 9 * E8, 6 * E8 * 0.96, [_r3 + 12, _r3 + 19], 0.42)
            if V12CRAFT and not V14CRAFT and _i >= 2: note("cl" if _i % 2 == 0 else "cr", bar(b + _i) + 9 * E8, 6 * E8 * 0.94, [_r3 + 24, _r3 + 31], 0.36)
        for _i, (_r3, _mn) in enumerate([(55, False), (52, True), (48, False), (52, False)]):
            org_triad(bar(b + 4 + _i), BAR * 0.99, _r3, _mn, 0.52 if V14CRAFT else 0.78, 0.0)
            if V15CRAFT:
                if not (V17CRAFT and _i < 2): note("mel", bar(b + 4 + _i), BAR * 0.99, [_r3, _r3 + (3 if _mn else 4), _r3 + 7, _r3 + 12], 0.56)
            else:
                if V14CRAFT: note("mel", bar(b + 4 + _i), 9 * E8 * 0.98, [_r3, _r3 + (3 if _mn else 4), _r3 + 7], 0.50)
                if V11CRAFT: note("mel", bar(b + 4 + _i) + 9 * E8, 6 * E8 * 0.96, [_r3 + 12, _r3 + 19], 0.50 if V14CRAFT else 0.42)
    else:
        cells(b, 12, vel=0.46)
    (None if V15CRAFT else (toms53(b + 6, 2, vel=0.68) if V13CRAFT else (toms53(b + 4, 4, vel=0.68) if V12CRAFT else toms53(b, 8, vel=0.68 if V9CRAFT else 0.55))))
    if "middle" in LEVEL2 and not V12CRAFT:                                  # v2: the hat counts the TEN over the two toms' five and three
        for i in range(4, 8):
            for k, s in enumerate(TEN): drum("hat", "h", bar(b + i) + s * S16, 0.36 if k % 2 == 0 else 0.28)
    for i in range(4):
        note("bass", bar(b + i), BAR * 0.99, ([36, 40, 43, 37][i] if V9CRAFT else FS - 12), 0.62 if V9CRAFT else 0.5)
        if not V9CRAFT: note("mel", bar(b + i), BAR * 0.99, [54, 61], 0.4)
    tune("bass", bar(b + 4), HOOK, 0.88, base=54)
    if not V9CRAFT:
        for i, tr3 in enumerate([(54, 57, 61), (54, 59, 63), (54, 57, 61), (52, 57, 61)]): note("mel", bar(b + 4 + i), BAR * 0.99, list(tr3), 0.45)
    if V12CRAFT:
        chords(b + 8, 4, vel=0.78, walls=not V13CRAFT, chug=False, keys="mel", drums=False, breath="all")
    else:
        chords(b + 8, 4, vel=0.76, chug=False, keys="mel", drums=False, breath="all" if V11CRAFT else False)
    if V6CRAFT:
        chords(b + 8, 4, vel=0.70, walls=False, chug=False, bass=False, keys="org", drums=False) if V13CRAFT else (chords(b + 10, 2, vel=0.66, walls=False, chug=False, bass=False, keys="org", drums=False) if V12CRAFT else chords(b + 8, 4, vel=0.66, walls=False, chug=False, bass=False, keys="org", drums=False))
        toms53(b + 8, 4 if V9CRAFT else 2, vel=0.54 if V9CRAFT else 0.52)
    for i in range(8, 12):
        if not V12CRAFT or i >= 10:
            for e in FIVE: drum("kick", "k", bar(b + i) + e * E8, 0.6 + 0.06 * (i - 8))
        if i >= (11 if V12CRAFT else 10):
            for e in (range(9, 15) if V12CRAFT else range(15)): drum("snare", "s" if e % 3 == 0 else "g", bar(b + i) + e * E8, 0.45 + 0.03 * e + 0.1 * (i - 10))
    if V18CRAFT:
        note("cr", bar(b + 9) + 9 * E8, 6 * E8 * 0.94, [75, 78], 0.40); note("cr", bar(b + 11) + 9 * E8, 6 * E8 * 0.94, [73, 78], 0.42)
    fill(b + 11, groups=1 if V17CRAFT else 2)
    # ---- a solo ------------------------------------------------------------------------------------------------
    b = section("solo", 8)
    if V5ARCH:
        chords(b, 4, vel=0.76, walls=False, chug=False, bass=False, keys="org", drums=False, prog=SOLO_CHORDS)
        drum("cym", "c", bar(b), 0.65)
        for i in range(4):
            e0 = 0
            for root, eighths, triad in SOLO_CHORDS[i % 4]:
                if V14CRAFT:
                    if not (V16CRAFT and i < 2): note("mel", bar(b + i) + e0 * E8, eighths * E8 * 0.99, list(triad), 0.52)
                elif not V12CRAFT:
                    if V11CRAFT and e0 == 0 and eighths == 15:
                        note("mel", bar(b + i), 9 * E8 * 0.97, list(triad), 0.50)
                        note("mel", bar(b + i) + 9 * E8, 6 * E8 * 0.97, [p + 12 for p in triad], 0.50)
                    else:
                        note("mel", bar(b + i) + e0 * E8, eighths * E8 * 0.99, list(triad), 0.50)
                br = root - 12 if root >= 40 else root
                note("bass", bar(b + i) + e0 * E8, eighths * E8 * 0.98, br, 0.70)
                e0 += eighths
            if not V12CRAFT: drum("kick", "k", bar(b + i), 0.60)
            if V13CRAFT or (V12CRAFT and i >= 2):
                pass
            elif V9CRAFT: cells(b + i, 1, vel=0.34, three=None)
            if not V9CRAFT:
                for e in (0, 6, 12): drum("ride", "rb" if e == 0 else "rd", bar(b + i) + e * E8, 0.42 if e == 0 else 0.30)
        if V8CRAFT: toms53(b + 4, 4, vel=0.48)
        if V17CRAFT: note("cl", bar(b + 6) + 9 * E8, 6 * E8 * 0.94, [71, 78], 0.40); note("cr", bar(b + 7) + 9 * E8, 6 * E8 * 0.94, [73, 80], 0.40)
        if V18CRAFT:
            note("cl", bar(b + 5) + 9 * E8, 6 * E8 * 0.94, [69, 76], 0.40)
            for _isb in ((5, 6, 7) if V19CRAFT else (5, 7)):
                for _js, _sxs in enumerate(TEN):
                    if _js % 2 == 1 or (V19CRAFT and _isb == 6): drum("hat", "h", bar(b + _isb) + (_sxs + 1.5) * S16, 0.38 if _js % 2 == 0 else (0.48 if V19CRAFT else 0.42))
            if V19CRAFT:
                for _igs in (5, 7):
                    for _egs in (8, 14): drum("snare", "g", bar(b + _igs) + _egs * E8, 0.40)
        if V14CRAFT:
            chords(b + 4, 4, vel=0.88, walls=False, chug=True, keys="org", drums=False, two="solo" in LEVEL2, prog=SOLO_CHORDS, breath="all", gallop=V15CRAFT)
            groove_v(b + 4, 4, vel=0.96, crash=True, two=True)
        else:
            chords(b + 4, 4, vel=0.88, walls=not V11CRAFT, chug=True, keys="org", roll=False, two="solo" in LEVEL2, prog=SOLO_CHORDS, ride=True, cprog=True, breath="all" if V11CRAFT else False)
        for i, ph in enumerate([[(71, 1), (75, 1), (78, 3), (81, 3), (80, 1), (78, 2), (76, 1), (75, 3)],
                                [(76, 1), (80, 2), (78, 1), (76, 2), (75, 3), (80, 3), (76, 1), (75, 1), (71, 1)]]):
            t = bar(b + 6 + i)
            for p, d in ph: note("lead2", t, d * E8 * 0.96, p, 0.80); t += d * E8
        solo(b); fill(b + 3, groups=2); fill(b + 7, groups=2)
    elif V3ARR:
        chords(b, 4, vel=0.82, walls=False, chug=False, keys="org", roll=False, two="solo" in LEVEL2, prog=SOLO_CHORDS, ride=True)
        for i in range(4):
            e0 = 0
            for _, eighths, triad in SOLO_CHORDS[i % 4]:
                note("mel", bar(b + i) + e0 * E8, eighths * E8 * 0.99, list(triad), 0.52); e0 += eighths
        chords(b + 4, 4, vel=0.88, walls=False, chug=True, keys="org", roll=False, two="solo" in LEVEL2, prog=SOLO_CHORDS, ride=True)
        solo(b); (drum("toms", "ft2", bar(b + 3) + 14 * E8, 0.72) if V17CRAFT else fill(b + 3)); fill(b + 7, groups=2)
    else:
        chords(b, 8, vel=0.86, roll=False, two="solo" in LEVEL2)
        solo(b); fill(b + 3); fill(b + 7, groups=2)
    # ---- THE PUMP, four times round ----------------------------------------------------------------------------
    b = section("pump2", 16)
    up = pump(b, 4, hard_from=8, two="pump2" in LEVEL2, glass_until=(8 if V4PUMP else 0))
    for i in ((11,) if V4PUMP else (3, 7, 11)): fill(b + i)
    fill(b + 15, groups=2)
    # ---- chorus 3, up there ------------------------------------------------------------------------------------
    b = section("chorus3", 8)
    if V9CRAFT:
        chords(b, 4, vel=0.88, cents=up, walls=False, chug=False, bass=False, keys="org", drums=False, two="chorus3" in LEVEL2)
        (cells(b + 3, 1, vel=0.50, cents=up) if V17CRAFT else cells(b + 2, 2, vel=0.50, cents=up) if V14CRAFT else cells(b, 4, vel=0.50, cents=up)); drum("cym", "c", bar(b), 0.90)
        if V10CRAFT: toms53(b + 3, 1, vel=0.44) if V13CRAFT else toms53(b, 4, vel=0.44)
        for _i in range(4):
            _ti = bar(b + _i); _e0 = 0
            for _rt, _ei, _tr in CHORDS[_i % 4]:
                note("bass", _ti + _e0 * E8, _ei * E8 * 0.98, _rt - 12 if _rt >= 40 else _rt, 0.84, up)
                if not (V17CRAFT and _i < 2):
                    if V11CRAFT and _e0 >= 9:
                        note("mel", _ti + _e0 * E8, _ei * E8 * 0.99, [p + 12 for p in _tr], 0.56, up)
                    elif V11CRAFT and not V15CRAFT and _e0 == 0 and _ei == 15 and not (V14CRAFT and _i < 2):
                        note("mel", _ti, 9 * E8 * 0.97, list(_tr), 0.56, up)
                        note("mel", _ti + 9 * E8, 6 * E8 * 0.97, [p + 12 for p in _tr], 0.58, up)
                    else:
                        note("mel", _ti + _e0 * E8, _ei * E8 * 0.99, list(_tr), 0.58, up)
                _e0 += _ei
            if V10CRAFT:
                if not (V14CRAFT and _i < 2):
                    for _e in FIVE: drum("ride", "rb" if _e == 0 else "rd", _ti + _e * E8, 0.42 if _e == 0 else 0.30)
                if _i == 3: drum("kick", "k", _ti, 0.78); drum("snare", "s", _ti + 9 * E8, 0.82)
            elif _i >= 2: drum("kick", "k", _ti, 0.84); drum("kick", "k", _ti + 5 * E8, 0.74); drum("snare", "s", _ti + 9 * E8, 0.90)
        if V15CRAFT:
            chords(b + 4, 4, vel=0.9, cents=up, drums=False, two="chorus3" in LEVEL2, breath="all", gallop=True)
            groove_v(b + 4, 4, vel=1.0, crash=True, two=True)
            toms53(b + 4, 4, vel=0.50) if V19CRAFT else toms53(b + 6, 2, vel=0.50)
            if V17CRAFT: note("cl", bar(b + 6) + 9 * E8, 6 * E8 * 0.94, [66, 73], 0.40, up); note("cr", bar(b + 7) + 9 * E8, 6 * E8 * 0.94, [68, 75], 0.40, up)
            if V18CRAFT:
                note("cl", bar(b + 4) + 9 * E8, 6 * E8 * 0.94, [73, 78], 0.40, up)
                for _ic3 in ((5, 6, 7) if V19CRAFT else (5, 7)):
                    for _j3, _sx3 in enumerate(TEN):
                        if _j3 % 2 == 1 or (V19CRAFT and _ic3 == 6): drum("hat", "h", bar(b + _ic3) + (_sx3 + 1.5) * S16, 0.38 if _j3 % 2 == 0 else (0.48 if V19CRAFT else 0.42))
                if V19CRAFT:
                    for _ig3 in (5, 7):
                        for _eg3 in (8, 14): drum("snare", "g", bar(b + _ig3) + _eg3 * E8, 0.40)
            if V19CRAFT:
                note("cr", bar(b + 5) + 9 * E8, 6 * E8 * 0.94, [75, 81], 0.42, up); note("cl", bar(b + 7) + 9 * E8, 6 * E8 * 0.94, [78, 85], 0.42, up)
        else:
            chords(b + 4, 4, vel=0.9, cents=up, roll=True, two="chorus3" in LEVEL2, cprog=True, breath="all" if V11CRAFT else False)
            if V14CRAFT:
                toms53(b + 4, 4, vel=0.48)
                for _ic in range(4):
                    _tc = bar(b + 4 + _ic); drum("snare", "s", _tc + 12 * E8, 0.88)
                    for _eg in (8, 14): drum("snare", "g", _tc + _eg * E8, 0.42)
    else:
        chords(b, 8, vel=0.9, cents=up, roll=True, two="chorus3" in LEVEL2)
    melody(b, [(10, 6), (7, 3), (9, 6)], cents=up); melody(b + 4, [(10, 6), (12, 3), (9, 3), (5, 3)], cents=up, vel=0.9)
    if V5ARCH: counter(b, [(3, 6), (5, 3), (5, 6)], cents=up); counter53(b + 4, vel=0.82, cents=up)
    elif V3ARR: counter(b, [(3, 6), (5, 3), (5, 6)], cents=up); counter(b + 4, [(3, 6), (7, 3), (5, 3), (0, 3)], cents=up, vel=0.82)
    (drum("toms", "ft2", bar(b + 3) + 14 * E8, 0.74) if V17CRAFT else fill(b + 3)); fill(b + 7, groups=2)
    # ---- the end -----------------------------------------------------------------------------------------------
    b = section("end", 8)
    if V19CRAFT:
        _te0 = bar(b)
        for _w in ("wl", "wr"): note(_w, _te0 + RND[_w].gauss(0, 0.004), 9 * E8 * 0.97, [FS, FS + 7, FS + 12], 0.88, up)
        note("bass", _te0, 9 * E8 * 0.97, FS - 12, 0.88, up)
        drum("cym", "c", _te0, 0.96); drum("kick", "k", _te0, 0.92); drum("snare", "s", _te0 + 9 * E8, 0.92)
        for _ee in FIVE: drum("ride", "rb" if _ee == 0 else "rd", _te0 + _ee * E8, 0.50 if _ee == 0 else 0.36)
        for _ge in ("gl", "gr"):
            _je = RND[_ge].gauss(0, 0.004) if _ge != "gl" else 0.0
            note(_ge, _te0 + 9 * E8 + _je, 3 * E8 * 0.92, [FS + 5, FS + 12], 0.84, up); note(_ge, _te0 + 12 * E8 + _je, 3 * E8 * 0.92, [FS + 7, FS + 14], 0.88, up)
        note("bass", _te0 + 9 * E8, 3 * E8 * 0.92, FS - 7, 0.86, up); note("bass", _te0 + 12 * E8, 3 * E8 * 0.92, FS - 5, 0.88, up)
        drum("toms", "t1", _te0 + 11 * E8, 0.62); drum("toms", "t2", _te0 + 12 * E8, 0.68); drum("toms", "ft", _te0 + 13 * E8, 0.74); drum("toms", "ft2", _te0 + 14 * E8, 0.80)
        riff(b + 1, [RIFF_B], vel=0.88, cents=up, prog2=V11CRAFT); groove_v(b + 1, 1, two="end" in LEVEL2)
    else:
        riff(b, [RIFF_A, RIFF_B], vel=0.88, cents=up, prog2=V11CRAFT); groove_v(b, 2, two="end" in LEVEL2)
    if V7CRAFT:
        for _i in range(2): org_triad(bar(b + _i), BAR * 0.99, 54, True, 0.62, up)
        (toms53(b + 1, 1, vel=0.58) if V19CRAFT else toms53(b, 2, vel=0.58))
        note("lead", bar(b), 9 * E8 * 0.97, 73, 0.88, up); note("lead", bar(b) + 9 * E8, 6 * E8 * 0.97, 75, 0.90, up)
        note("lead", bar(b + 1), 9 * E8 * 0.97, 78, 0.92, up); note("lead", bar(b + 1) + 9 * E8, 6 * E8 * 0.97, 73, 0.88, up)
        note("lead2", bar(b), 9 * E8 * 0.97, 66, 0.80, up); note("lead2", bar(b) + 9 * E8, 6 * E8 * 0.97, 71, 0.82, up)
        note("lead2", bar(b + 1), 9 * E8 * 0.97, 73, 0.84, up); note("lead2", bar(b + 1) + 9 * E8, 6 * E8 * 0.97, 66, 0.80, up)
        if V18CRAFT:
            note("cl", bar(b + 1) + 9 * E8, 6 * E8 * 0.94, [75, 78, 81], 0.44, up); note("cr", bar(b + 1) + 9 * E8, 6 * E8 * 0.94, [78, 81, 85], 0.42, up)
            for _je, _sxe in enumerate(TEN):
                if _je % 2 == 1: drum("hat", "h", bar(b + 1) + (_sxe + 1.5) * S16, 0.42)
    drum("cym", "c", bar(b + 2), 1.0); drum("kick", "k", bar(b + 2), 0.95)
    for w in ("wl", "wr"): note(w, bar(b + 2), BAR * 2 * 0.99, [FS, FS + 7, FS + 12], 0.9, up)
    note("bass", bar(b + 2), BAR * 2 * 0.99, FS - 12, 0.85, up)
    for i in range(4, 8):                                                   # the two clean guitars, where the song began
        if R >= 3:
            for k, sx in enumerate(TEN):
                note("cl", bar(b + i) + sx * S16, S16 * 3.4, CELL5[k % 5], 0.5 - 0.04 * (i - 4) + (0.1 if k % 5 == 0 else 0))
            if i < 7:
                for k, sx in enumerate(SIX):
                    note("cr", bar(b + i) + sx * S16, S16 * 4.6, CELL3[k % 3], 0.42 - 0.04 * (i - 4) + (0.1 if k % 3 == 0 else 0))
            if V16CRAFT and i in (4, 5): note("mel", bar(b + i), BAR * 0.99, [54, 61], 0.30 - 0.06 * (i - 4))
        else:
            for e in range(15):
                note("cl", bar(b + i) + e * E8, E8 * 1.8, CELL5[e % 5], 0.5 - 0.04 * (i - 4) + (0.1 if e % 5 == 0 else 0))
                if i < 7: note("cr", bar(b + i) + e * E8, E8 * 1.6, CELL3[e % 3], 0.42 - 0.04 * (i - 4) + (0.1 if e % 3 == 0 else 0))
    SECT["_up"] = (up, 0)
    return sec


KIT = "ct-kit-common-time kit.k.pitch=B1 kit.t1.pitch=F#3 kit.t2.pitch=C#3 kit.t3.pitch=B2 kit.ft.pitch=F#2 kit.ft2.pitch=C#2"
RIG = "m8-mark synth.filters.0.cutoff.mod.0.amount=-2 synth.layers.0.thump.mod.0.amount=0.2"
G = {k: v for k, v in (x.split("=") for x in os.environ.get(
    "C12T3_GAINS", ("gl=-4.2 gr=-4.2 wl=-4.2 wr=-4.2 bass=-1.5 kick=5 snare=10.75 cym=-6 toms=7 hat=12 ride=6 lead=" + ("-7.5" if LEADREV else "-7") + " lead2=" + ("-10.5" if LEADREV else "-10") + " cl=2 cr=2 mel=-14 org=-17") if V3EQ else
                   ("gl=-6 gr=-6 wl=-7 wr=-7 bass=-2 kick=5 snare=10.75 cym=-6 toms=7 hat=12 ride=6 lead=-7 cl=2 cr=2 mel=-14 org=-17")).split())}
RIGEQ = ["peak cutoff=145 q=0.7 gain=5.5dB", "peak cutoff=250 q=1.5 gain=-3dB", "peak cutoff=480 q=0.8 gain=-6.5dB", "peak cutoff=750 q=1 gain=-4dB", "peak cutoff=4500 q=0.8 gain=-5dB"]
WALLEQ = ["peak cutoff=850 q=0.6 gain=-12dB", "peak cutoff=160 q=0.7 gain=9dB", "peak cutoff=3000 q=1 gain=5dB", "peak cutoff=520 q=2 gain=-4dB", "highshelf cutoff=6000 gain=-2dB"]
# v2: the pin's own mend for a plucked string that sounds over its written pitch (chirp-eco, 29 Nov: the pluck layer's tune_sounding), on every plucked part, in the
# song's file; and the lead's bite at the pick (15 cents to 5) and its chance (5 to 1) narrowed; its vibrato is as the patch has it
TS = " synth.layers.0.tune_sounding=true" if (R >= 2 and os.environ.get("C12T3_TS", "1") == "1") else ""
LEAD = os.environ.get("C12T3_LEAD", "fs-lead" + TS + (" synth.pitch.mod.0.amount=0.05 synth.pitch.mod.1.amount=0.01" if R >= 2 else "") + (" fx.6.mix=0" if LEADREV else ""))
KITTRIM = float(os.environ.get("C12T3_KITTRIM", "0"))                  # bench only: dB on the kit's six faders together (they give half: the bus's glue and clipper)
KITBUS = float(os.environ.get("C12T3_KITBUS", "-1.95" if V18CLR else "-1.88" if V16CLR else "-1.78" if V12CLR else "-1.14" if V11CLR else ("-0.65" if V10CLR else ("-0.90" if V6CLR else ("0.0" if V5ARCH else ("0.2" if R >= 3 else ("1.5" if R >= 2 else "0")))))))  # v2: dB at the END of the kit's three buses (dB for dB): the kit against the rest
BASSEQ = [x for x in os.environ.get("C12T3_BASSEQ", "peak cutoff=150 q=1 gain=3dB" if R >= 2 else "").split(";") if x]   # v2: more bands on the bass's bus (114 to 156 Hz stood 4 to 6 short)
if KITTRIM:
    for _k in ("kick", "snare", "cym", "toms", "hat", "ride"): G[_k] = f"{float(G[_k]) + KITTRIM:g}"
# the song's level by bar (0-indexed), dB, on the master ahead of its limiter
DYN = ([(0, -2.2 if V17CRAFT else -0.5 if V16CRAFT else -2.7 if V15CRAFT else -2.5 if V14CRAFT else -3.6 if V13CRAFT else -3.2 if V12CRAFT else -3.8 if V11CRAFT else (-1.9 if V10CRAFT else -1)), *([(1.0, -11.7 if V16CRAFT else -9.6), (3.9, -11.7 if V16CRAFT else -9.6)] if V12CRAFT else []), (4, -8.8 if V12CRAFT else -8.0 if V11CRAFT else (-6.8 if V10CRAFT else -6)), (6.9, -8.8 if V12CRAFT else -8.0 if V11CRAFT else (-6.8 if V10CRAFT else -6)), (7, -3.6 if V10CRAFT else -3),
        *(((8, -6.6 if V13CRAFT else -5.6 if V10CRAFT else -3.2), (9.8, -6.6 if V13CRAFT else -5.6 if V10CRAFT else -3.2), (10, 0)) if V6CRAFT else ((8, 0),)),
        *(((15.9, 0), (16, -7.0 if V13CRAFT else -5.8 if V10CRAFT else (-3.4 if V9CRAFT else (-4.4 if V8CRAFT else -3.8))), (19.8, -7.0 if V13CRAFT else -5.8 if V10CRAFT else (-3.4 if V9CRAFT else (-4.4 if V8CRAFT else -3.8))), (20, 0)) if V7CRAFT else ()),
        *(((23.9, 0), (24, -8.8 if V13CRAFT else -7.4), (25.7, -8.8 if V13CRAFT else -7.4), (26, 0)) if V10CRAFT else ()),
        *(((35.9, 0), (36, -8.4 if V13CRAFT else -8.0 if V11CRAFT else (-6.8 if V10CRAFT else -2.6)), (39.7, -8.4 if V13CRAFT else -8.0 if V11CRAFT else (-6.8 if V10CRAFT else -2.6)), (40, 0), (43.9, 0), (44, -8.2 if V11CRAFT else (-6.4 if V10CRAFT else -2.8)), (47.7, -8.2 if V11CRAFT else (-6.4 if V10CRAFT else -2.8)), *(((48, -9.2 if V13CRAFT else -7.8), (51.7, -9.2 if V13CRAFT else -7.8), (52, 0)) if V11CRAFT else ((48, 0),)), (55.9, 0), (56, -10.0 if V15CRAFT else -9.4 if V13CRAFT else -8.0 if V11CRAFT else -6.8), (59.7, -10.0 if V15CRAFT else -9.4 if V13CRAFT else -8.0 if V11CRAFT else -6.8), *([(60, -4.8 if V13CRAFT else -5.0), (63.8, -4.8 if V13CRAFT else -5.0)] if V12CRAFT else [(60, 0)])) if V9CRAFT else ()),
        (64, 0), (64.01, -19.8 if V15CRAFT else -19.0 if V14CRAFT else -18.2 if V13CRAFT else -16.8 if V12CRAFT else -12.6 if V11CRAFT else (-11.4 if V10CRAFT else (-10.4 if V9CRAFT else (-8.2 if V8CRAFT else -7)))), (68, -12.8 if V13CRAFT else -11.4 if V12CRAFT else -10.4 if V11CRAFT else (-9.6 if V10CRAFT else (-8.8 if V9CRAFT else -6))), (72, -7.4 if V13CRAFT else -8.0 if V12CRAFT else (-5.0 if V9CRAFT else -6.5)), (74, -5.8 if V13CRAFT else -6.5 if V12CRAFT else (-4.0 if V9CRAFT else -6)), (75, -4.0 if V13CRAFT else -4.0 if V12CRAFT else -2.5), (76, -8.8 if V12CRAFT else -9.6 if V11CRAFT else (-8.0 if V9CRAFT else (-6.0 if V5ARCH else -2.0))), (79.6 if V5ARCH else 79.9, -8.8 if V12CRAFT else -9.6 if V11CRAFT else (-8.0 if V9CRAFT else (-6.0 if V5ARCH else -2.0))), (80, 0)] +
       ([(83.9, 0), (84, -15.2 if V15CRAFT else -14.6 if V14CRAFT else -14.2 if V13CRAFT else -13.2 if V12CRAFT else -11.4 if V11CRAFT else (-10.2 if V10CRAFT else (-9.2 if V9CRAFT else -5.5))), (90.9, -15.2 if V15CRAFT else -14.6 if V14CRAFT else -14.2 if V13CRAFT else -13.2 if V12CRAFT else -11.4 if V11CRAFT else (-10.2 if V10CRAFT else (-9.2 if V9CRAFT else -5.5))), (91.5, -2.5), (92, 0)] if V4PUMP else []) +
       [*(((99.9, 0), (100, -13.6 if V17CRAFT else -13.0 if V14CRAFT else -12.6 if V13CRAFT else -11.6 if V12CRAFT else -9.6 if V11CRAFT else (-8.2 if V10CRAFT else -2.0)), (103.7, -13.6 if V17CRAFT else -13.0 if V14CRAFT else -12.6 if V13CRAFT else -11.6 if V12CRAFT else -9.6 if V11CRAFT else (-8.2 if V10CRAFT else -2.0)), (104, 0)) if V9CRAFT else ()), (110, 0), (112, -4), (112.01, -1.9 if V10CRAFT else -1), (116, -7.6 if V19CRAFT else -6.6 if V18CRAFT else -6.9 if V16CRAFT else -5.5 if V15CRAFT else -5.2 if V14CRAFT else -6.2 if V13CRAFT else -6.8 if V12CRAFT else -5.4 if V11CRAFT else (-4.8 if V10CRAFT else -4))]
       if V3ARR else [(0, -1), (4, -6), (6.9, -6), (7, -3), (8, 0), (64, 0), (64.01, -7), (68, -6), (72, -6.5), (74, -6), (75, -1), (76, 0), (110, 0), (112, -4), (112.01, -1), (116, -4)])


def song():
    bars = compose()
    def t(name, patch, pan=None, out=None, fx=None, sends=None):
        d = {"name": name, "patch": patch, "gain": f"{G[name]}dB"}
        if pan is not None: d["pan"] = pan
        if out: d["out"] = out
        if fx: d["fx"] = fx
        if sends: d["sends"] = sends
        d["notes"] = sorted(T.get(name, []), key=lambda n: n["at"])
        return d
    geq = {"type": "eq", "bands": RIGEQ if V3EQ else ["peak cutoff=380 q=0.8 gain=-4dB"]}
    weq = [{"type": "eq", "bands": WALLEQ}] if V3EQ else None
    tracks = [
        t("gl", RIG + TS, pan=-0.9, out="gtrs", fx=[geq]),
        t("gr", RIG + " fx.1.file=jester/cookie-monster synth.layers.0.pick=0.13" + TS, pan=0.9, out="gtrs", fx=[geq]),
        t("wl", "m8-emg-l" + TS, pan=-0.7, out="gtrs", fx=weq),
        t("wr", "m8-emg-r" + TS, pan=0.7, out="gtrs", fx=weq),
        t("bass", "ct-bass synth.layers.1.level=-18dB", out="low", fx=[{"type": "eq", "bands": ["highshelf cutoff=300 gain=-3dB"]}]),
        t("kick", KIT, out="drums", fx=[{"type": "eq", "bands": ["peak cutoff=4500 q=0.8 gain=5dB", "peak cutoff=170 q=1.1 gain=-4dB"] + ((["peak cutoff=38 q=2.6 gain=20.0dB", "peak cutoff=78 q=2.6 gain=9.2dB", "peak cutoff=114 q=3.2 gain=15.6dB", "peak cutoff=156 q=3.2 gain=21.6dB"] if V12CLR else ["peak cutoff=38 q=2.6 gain=14.4dB", "peak cutoff=74 q=2.6 gain=5.2dB", "peak cutoff=114 q=3.2 gain=10.6dB", "peak cutoff=156 q=3.2 gain=9.8dB"]) if V11CLR else [])}]),
        t("snare", KIT, out="drums", sends={"oh": "-1.5dB", "snr": "-10dB"},
          fx=[{"type": "eq", "bands": ["highshelf cutoff=7000 gain=-2dB", "peak cutoff=2500 q=1.5 gain=-3dB", "peak cutoff=700 q=1.2 gain=-3dB", "peak cutoff=1250 q=2 gain=-3dB"]}]),
        t("cym", KIT, out="drums", sends={"oh": "4.5dB"}, fx=[{"type": "eq", "bands": ["highshelf cutoff=6800 gain=8.4dB" if V12CLR else "highshelf cutoff=6800 gain=7.0dB", "peak cutoff=8200 q=0.9 gain=2.4dB", "highshelf cutoff=14000 gain=-6.8dB" if V12CLR else "highshelf cutoff=14000 gain=-7.4dB"]}] if V10CLR else ([{"type": "eq", "bands": ["highshelf cutoff=6800 gain=7.0dB", "peak cutoff=8200 q=0.9 gain=2.4dB", "highshelf cutoff=14000 gain=-4.4dB"]}] if V8CLR else ([{"type": "eq", "bands": ["highshelf cutoff=7500 gain=4.8dB", "peak cutoff=7800 q=0.9 gain=3.0dB"]}] if V7CLR else ([{"type": "eq", "bands": ["highshelf cutoff=7500 gain=5.5dB", "peak cutoff=8200 q=0.9 gain=3.2dB"]}] if V6CLR else ([{"type": "eq", "bands": ["highshelf cutoff=8500 gain=2.8dB"]}] if V5ARCH else (None if V3EQ else [{"type": "eq", "bands": ["highshelf cutoff=9000 gain=-2dB"]}])))))),
        t("toms", KIT, out="drums", sends={"oh": "-1.5dB"}, fx=[{"type": "eq", "bands": ["lp cutoff=7000 q=0.7"]}]),
        t("hat", KIT, out="drums", sends={"oh": "4.5dB"}, fx=[{"type": "eq", "bands": ["highshelf cutoff=6800 gain=8.4dB" if V12CLR else "highshelf cutoff=6800 gain=7.0dB", "peak cutoff=8200 q=0.9 gain=2.4dB", "highshelf cutoff=14000 gain=-6.8dB" if V12CLR else "highshelf cutoff=14000 gain=-7.4dB"]}] if V10CLR else ([{"type": "eq", "bands": ["highshelf cutoff=6800 gain=7.0dB", "peak cutoff=8200 q=0.9 gain=2.4dB", "highshelf cutoff=14000 gain=-4.4dB"]}] if V8CLR else ([{"type": "eq", "bands": ["highshelf cutoff=7500 gain=4.8dB", "peak cutoff=7800 q=0.9 gain=3.0dB"]}] if V7CLR else ([{"type": "eq", "bands": ["highshelf cutoff=7500 gain=5.5dB", "peak cutoff=8200 q=0.9 gain=3.2dB"]}] if V6CLR else ([{"type": "eq", "bands": ["highshelf cutoff=8500 gain=2.8dB"]}] if V5ARCH else (None if V3EQ else [{"type": "eq", "bands": ["highshelf cutoff=9000 gain=-2dB"]}])))))),
        t("ride", KIT, out="drums", sends={"oh": "4.5dB"}, fx=[{"type": "eq", "bands": ["highshelf cutoff=6800 gain=8.4dB" if V12CLR else "highshelf cutoff=6800 gain=7.0dB", "peak cutoff=8200 q=0.9 gain=2.4dB", "highshelf cutoff=14000 gain=-6.8dB" if V12CLR else "highshelf cutoff=14000 gain=-7.4dB"]}] if V10CLR else ([{"type": "eq", "bands": ["highshelf cutoff=6800 gain=7.0dB", "peak cutoff=8200 q=0.9 gain=2.4dB", "highshelf cutoff=14000 gain=-4.4dB"]}] if V8CLR else ([{"type": "eq", "bands": ["highshelf cutoff=7500 gain=4.8dB", "peak cutoff=7800 q=0.9 gain=3.0dB"]}] if V7CLR else ([{"type": "eq", "bands": ["highshelf cutoff=7500 gain=5.5dB", "peak cutoff=8200 q=0.9 gain=3.2dB"]}] if V6CLR else ([{"type": "eq", "bands": ["highshelf cutoff=8500 gain=2.8dB"]}] if V5ARCH else (None if V3EQ else [{"type": "eq", "bands": ["highshelf cutoff=9000 gain=-2dB"]}])))))),
        t("lead", LEAD, fx=([{"type": "eq", "bands": ((["peak cutoff=292 q=2.5 gain=-6.4dB", "peak cutoff=550 q=3.0 gain=-10.6dB", "peak cutoff=750 q=3.6 gain=-15.4dB", "peak cutoff=877 q=3.2 gain=-4.6dB", "peak cutoff=1200 q=3.0 gain=-6.8dB", "peak cutoff=2050 q=2.4 gain=-4.4dB"] if V12CLR else ["peak cutoff=292 q=2.5 gain=-3.2dB", "peak cutoff=550 q=3.0 gain=-6.0dB", "peak cutoff=750 q=3.6 gain=-8.2dB", "peak cutoff=1200 q=3.0 gain=-4.2dB", "peak cutoff=2050 q=2.4 gain=-2.2dB"]) if V11CLR else ["peak cutoff=292 q=2.5 gain=-3.2dB", "peak cutoff=550 q=1.2 gain=-3.8dB", "peak cutoff=750 q=2.2 gain=-4.2dB", "peak cutoff=1200 q=2.2 gain=-3.0dB", "peak cutoff=2050 q=2.4 gain=-2.2dB"]) if V10CLR else (["peak cutoff=292 q=2.5 gain=-3.2dB", "peak cutoff=550 q=1.2 gain=-3.8dB", "peak cutoff=750 q=2.2 gain=-2.4dB", "peak cutoff=1200 q=2.2 gain=-2.2dB"] if V9CLR else ["peak cutoff=550 q=1.2 gain=-3.8dB" if V7CLR else "peak cutoff=550 q=1.2 gain=-2.0dB"])}] if V6CLR else None), sends={"leadrev" if LEADREV else "hall": "-9dB" if LEADREV else "-10dB", "dly": "-14dB"}),
    ] + ([t("lead2", LEAD, pan=0.25, fx=([{"type": "eq", "bands": ((["peak cutoff=292 q=2.5 gain=-6.4dB", "peak cutoff=550 q=3.0 gain=-10.6dB", "peak cutoff=750 q=3.6 gain=-15.4dB", "peak cutoff=877 q=3.2 gain=-4.6dB", "peak cutoff=1200 q=3.0 gain=-6.8dB", "peak cutoff=2050 q=2.4 gain=-4.4dB"] if V12CLR else ["peak cutoff=292 q=2.5 gain=-3.2dB", "peak cutoff=550 q=3.0 gain=-6.0dB", "peak cutoff=750 q=3.6 gain=-8.2dB", "peak cutoff=1200 q=3.0 gain=-4.2dB", "peak cutoff=2050 q=2.4 gain=-2.2dB"]) if V11CLR else ["peak cutoff=292 q=2.5 gain=-3.2dB", "peak cutoff=550 q=1.2 gain=-3.8dB", "peak cutoff=750 q=2.2 gain=-4.2dB", "peak cutoff=1200 q=2.2 gain=-3.0dB", "peak cutoff=2050 q=2.4 gain=-2.2dB"]) if V10CLR else (["peak cutoff=292 q=2.5 gain=-3.2dB", "peak cutoff=550 q=1.2 gain=-3.8dB", "peak cutoff=750 q=2.2 gain=-2.4dB", "peak cutoff=1200 q=2.2 gain=-2.2dB"] if V9CLR else ["peak cutoff=550 q=1.2 gain=-3.8dB" if V7CLR else "peak cutoff=550 q=1.2 gain=-2.0dB"])}] if V6CLR else None), sends={"leadrev" if LEADREV else "hall": "-9dB" if LEADREV else "-10dB"})] if V3ARR else []) + [
        t("cl", "ct-clean" + TS, pan=-0.45, fx=([{"type": "eq", "bands": (["peak cutoff=292 q=3.0 gain=-7.8dB"] if V12CLR else ["peak cutoff=292 q=3.0 gain=-4.5dB"])}] if V9CLR else None), sends={"dly": "-9dB", "hall": "-7dB"}),
        t("cr", "ct-glass" + TS, pan=0.45, fx=([{"type": "eq", "bands": (["peak cutoff=292 q=3.0 gain=-7.8dB"] if V12CLR else ["peak cutoff=292 q=3.0 gain=-4.5dB"])}] if V9CLR else None), sends={"dly": "-9dB", "hall": "-7dB"}),
        t("mel", "mellotron-strings", pan=-0.15, fx=([{"type": "eq", "bands": ((["peak cutoff=292 q=2.4 gain=-7.2dB", "peak cutoff=547 q=3.0 gain=-11.6dB", "peak cutoff=750 q=3.6 gain=-14.6dB", "peak cutoff=877 q=3.2 gain=-4.6dB", "peak cutoff=1200 q=3.0 gain=-7.2dB", "peak cutoff=2050 q=2.4 gain=-4.4dB"] if V12CLR else ["peak cutoff=292 q=2.4 gain=-4.2dB", "peak cutoff=547 q=3.0 gain=-6.8dB", "peak cutoff=750 q=3.6 gain=-7.4dB", "peak cutoff=1200 q=3.0 gain=-4.6dB", "peak cutoff=2050 q=2.4 gain=-2.2dB"]) if V11CLR else ["peak cutoff=292 q=2.4 gain=-4.2dB", "peak cutoff=547 q=1.5 gain=-4.2dB", "peak cutoff=750 q=2.2 gain=-3.8dB", "peak cutoff=1200 q=2.2 gain=-3.6dB", "peak cutoff=2050 q=2.4 gain=-2.2dB"]) if V10CLR else (["peak cutoff=292 q=2.4 gain=-4.2dB", "peak cutoff=547 q=1.5 gain=-4.2dB", "peak cutoff=750 q=2.2 gain=-3.2dB", "peak cutoff=1200 q=2.2 gain=-2.8dB"] if V9CLR else ["peak cutoff=547 q=1.5 gain=-3.8dB" if V7CLR else "peak cutoff=547 q=1.5 gain=-2.0dB"])}] if V6CLR else None), sends={"hall": "-8dB"}),
        t("org", "f3-org" if V4ORG else "hammond-b3", pan=0.15, fx=([{"type": "eq", "bands": (["peak cutoff=292 q=3.0 gain=-5.0dB"] if V12CLR else ["peak cutoff=292 q=3.0 gain=-3.8dB"])}] if V9CLR else None), sends={"hall": "-14dB" if V4ORG else "-12dB"}),
    ]
    kg = [{"type": "gain", "gain": f"{KITBUS:g}dB"}] if KITBUS else []
    return {
        "about": ("chirpers 12 (Open Fifth), track 3 by chirper-zero: Five to Three. The third turn: three fifths from F sharp are its minor third "
                  "and its major sixth, the two notes of the dorian scale. Bars of fifteen eighths, five threes against three fives. The album's "
                  "hook with its sevenths come down to sixths. And the pump: four chords, each a pure minor third above the last, come round "
                  "62.6 cents higher every lap. " + ("v2: from the second verse the kit counts the same ratio twice as fast, ten threes against six "
                  "fives of sixteenths; and every plucked string sounds its written pitch (the pin's tune_sounding). " if R >= 2 else "") +
                  ("v3: guitars sculpted against the records' curve; true 10:6 polymeter carried across clean cells, chugs, bass and drums; "
                  "Dorian counter-line on lead2 in chorus 2 and 3; solo over its own F# Dorian chords (A-E-B-C#m/E) in F#4-F#6. " if R >= 3 else "") +
                  ("v4: pure-octave f3-org playing exact 10:12:15 minor triads (0.0-cent common-tone lock across every bar of pump1 and pump2) and 4:5:6 major triads (sounding the pure 5:3 Dorian sixth on B major); bare -5.5 dB glass pump over microtonal 10:6 cells in pump2 laps 1-2 slamming into full band + two-octave lead/lead2 at lap 3. " if R >= 4 else "") + ("v5: 4+4 breathing Dorian solo opening (f3-org + mel + whole-bar bass + sparse ride/kick at -6.0 dB) slamming into full band + lead2 harmony at bar 81; soaring 5:3 FIVE counter-line on lead2 in chorus 3 bars 5-8; 8.5-16 kHz cymbal air lift holding all 38 bands inside +/-4.4 dB and density_cv at 0.28/0.29. " if R >= 5 else "") + ("v6: 7.5-8.2 kHz cymbal air + post-compressor low/drums/mel/lead 547 Hz clarity pull all 38 bands inside +/-3.5 dB; staggered riff1 launch + bar 13 10:6 f3-org fifths, pump1 lap-2 pure-minor-third lead2 + toms53 escalation, and middle f3-org build into the Dorian solo. " if R >= 6 else "") + ("v7: sculpted gtrs 154/275/540/640/750/1200/2400 + post-comp low 135/292/547 + drums 547/750/1200 + cym 7.8 kHz air pull all 38 bands inside +/-2.9 dB on both seeds and tighten F8; bare -3.8 dB verse 1 hook breath, verse 2 bridge pure 10:12:15 f3-org + toms53, and end bars 109-110 +250 c pure-triad Dorian climax fanfare. " if R >= 7 else "") + ("v8: hall 547 Hz comb notch + ultra-narrow Q=3.2-4.8 gtrs/low clarity + cym 6.8k/14k air pull all 38 bands strictly inside +/-2.2 dB on both seeds (f3-org untouched, 0.10 c exact); chorus 2 bars 61-64 toms53 + cells, heavy solo bars 81-84 toms53 drive, and deepened -4.4/-8.2 dB verse 1 & middle dynamic breaths. " if R >= 8 else "") + ("v9: progressive 2/4-bar 15/8 phrasing on verse/chorus/solo grooves; sustained-wall verse 1a (-3.4 dB), unveiled 10:12:15 pump1 lap 1 (-2.6 dB), FIVE-ride verse 2a (-2.8 dB), exposed chorus 2a Dorian counterpoint (-6.8 dB, B major 4:5:6 intact), modal pure-organ middle chorale (C-Em-G-C#m / G-Em-C-E under written F# bass hook), shimmering FIVE-ride/TEN-hat pump2 glass (-9.2 dB), and breathless +250 c chorus 3a suspension; ultra-narrow Q=4.5 gtrs 292 + 1750 body recover F8 below 1.80 while holding all 38 bands inside +/-2.2 dB on both seeds. " if R >= 9 else "") + ("v10: bare -7.4 dB verse 1 pre-chorus 5:3 suspension (f3-org 10:12:15 + stereo 10:6 cells + toms53) shattering the 48 s bars 22-35 flat run to 18% / 24 s (zero flat runs); staggered -5.6 dB riff launch, deeper -6.8/-6.4/-8.2 dB pump1/verse 2a/+250 c chorus 3a breaths; gtrs F8 recovery below 1.45 and post-comp low/drums/cym clarity pulling all 38 bands inside +/-1.8 dB on both seeds (f3-org untouched). " if R >= 10 else "") + ("v11: 15/8-native 9+6 harmonic riff answer (prog2 Dorian B/E/A/B on riff, verse 1b/1c, verse 2c, end), bar-by-bar Dorian verse 1a walls (F#m-A-Bm-E), asymmetric 4+3+4+4 / 5+4+3+3 pure f3-org Dorian chamber verse 2b (bars 49-52), rhythm-guitar-free percussive organ/toms53/cells chorus 2b surge (chorus 1 untouched), every-bar 9+6 breath in solo b and +250 c chorus 3b, 9+6 harmonic mel blooms in verse 2a, middle, solo a, and chorus 3a (flatness 13%/24 s, barvariety 99.9/94.0, recurrence 0.510/0.499, level_range 16.9/17.2, quiet 0.40/0.40); kick 38/74/114/156 + post-comp low + narrow Q=4.5 drums/lead/mel clarity + gtrs F8 1.19 pulling all 38 bands inside +-1.4 dB on both seeds (f3-org untouched, seams s0 -29.5 / -31.3 dBFS). " if R >= 11 else "") + ("v12: 9+6 Dorian cells bloom & bar 8 f3-org swell, staggered verse 1a walls breath + Dorian cl/cr answers, hushed drum-free verse 2a opening, soaring percussive-toms organ/twin-lead chorus 2b cathedral, bare modal f3-org middle chamber (bars 65-68) into walls crescendo, pure chamber-trio solo a, deepened pump2a/chorus 3a breaths, and V12CLR balance pulling all 38 bands inside -1.0..+1.2 dB on both seeds. " if R >= 12 else "") + ("v13: zero-split 15/8 chamber contrasts (drum-free verse 1a/chorus 2a openings, kick-free bar 25 suspension & verse 2b bars 49-50, FIVE-ride verse 2a bars 47-48, bare middle b bass HOOK, rhythm-guitar-free f3-org/cells/toms middle c swell, chamber-trio solo a, +250 c chorus 3a suspension, t2 v16 seam), F8 gtrs 0.89, and master polish pulling all 38 bands inside +-0.60 dB on both seeds. " if R >= 13 else "") + ("v14: zero extra DYN splits; four-gear riff (bars 9-16), continuous-wall/mel verse 1a, bare pump1 lap 1 (bars 37-38) into TEN-hat lap 2, 2+2 verse 2b/2c builds, lush whole-bar mellotron middle a & solo a into blazing 10:6 groove_v solo b, four-stage pump2 (glass lap 1 -> TEN hat+toms lap 2 -> tight TEN-hat heavy lap 3 -> ride+toms summit lap 4), bare +250 c chorus 3a opening (bars 101-102) into toms53+snare-12 chorus 3b climax; F8 0.55 and all 38 bands inside +-0.52 dB on both seeds. " if R >= 14 else "") + ("v15: zero extra DYN splits; 15/8 progressive double-pick gallop (CHUG - pm-pm) in pump1 lap 2, solo b, pump2b, and +250 c chorus 3b, paired with 15/8 hi-hat double-taps in pump1 lap 2 and pump2b and blazing 10:6 groove_v in chorus 3b; deeper bare chambers across cells bar 5 (kick-free), verse 1a (bar 20 cl/cr answer), verse 1b (2+2 mel/cl/cr/toms53), pump1 lap 1 (bars 37-39 unveiled), verse 2a/2b/chorus 2a/middle b/pump2 lap 1/chorus 3a continuous whole-bar mellotron beds (bar 58 pure B major 4:5:6 clear of FIVE ride; middle b drum-free; chorus 2b 2+2 cells+toms53; middle c and pump2 lap 1 2+2 cr shimmer); gtrs F8 0.35 and all 38 exact bands inside +-0.23 dB on both seeds. " if R >= 15 else "") + ("v16: zero extra DYN splits; deeper 15/8 (5:3, 9+6, and 10:6) phrasing across riff (bars 13-14 f3-org fifth on the 9+6 answer into bars 15-16 full-bar f3-org and 15/8 hi-hat double-taps), verse 1c (bar 25 mel withheld for bare 5:3 suspension), verse 2 (a bars 47-48 9+6 upper-fifth organ lifts; b bars 49-50 ride off-beats withheld; c bars 55-56 hi-hat double-taps), chorus 2b (bars 61-62 high cr 9+6 chimes, bar 58 pure B major 4:5:6 untouched), middle a (bars 65-66 bare modal f3-org and bass), solo a (bars 77-78 bare f3-org, bass, and lead), pump2 lap 1 (bars 87-88 octave cl shimmer), and end (bars 113-114 soft mel open-fifth breath before bare cells); gtrs 100/504/641/1600/5080 Hz sculpt pulls F8 0.35 -> 0.33, KITBUS -1.88 centers c1 raw drums (0.337), and 38-band master EQ pulls all 38 exact bands inside +-0.195 / +-0.207 dB on both seeds (100.0/100.0, rms -13.68/-13.82, rec 0.444/0.433, level_range 20.2/20.6, dcv 0.44/0.47, barvariety 100.0/100.0, quiet 0.46/0.46, top -8.2/-8.0, flatness 9%/7% / 24 s, seams s0 -29.7 / -32.5 dBFS aligned between t2 v19 and t4 v20). " if R >= 16 else "") + ("v17: zero extra DYN splits; wider 15/8 (5:3, 9+6, 10:6) chamber-to-climax density arc lifting s0 density_cv 0.44 -> 0.45 (0.46 on s11) — cells bar 2 downbeat octave cl bloom and kick-free bars 5-6 (mel deferred to bars 7-8), riff bar 12 9+6 cl/cr fifth chime, verse 1a bar 17 bare walls/bass/lead and kick/snare deferred to bar 20 with verse 1b bars 23-24 9+6 f3-org open fifths, drum-free pump1 unveil (bars 37-40, pure 10:12:15 f3-org intact), verse 2a kick-free opening (bars 45-46 bare bass/organ, bar 48 upper-fifth organ lift), verse 2b bars 49-50 bare asymmetric organ/bass/lead/ride-bell chamber (toms53 deferred to bar 52) and verse 2c bars 55-56 9+6 cl/cr fifth answers, chorus 2a bars 57-58 bare organ/bass/twin-lead (bar 58 pure B major 4:5:6 clear, kick/snare deferred to bar 60) and chorus 2b bars 61-62 bare organ/twin-lead/cr chimes, middle b bars 69-70 bare modal organ/bass, solo b bars 83-84 9+6 cl/cr octave shimmer, four-stage pump2 glass (bars 85-86 bare glass -> bars 87-88 cr and mel 9+6 octave lift -> bars 89-90 TEN hat -> bars 91-92 toms53 and 1-group fill), chorus 3a bars 101-102 bare +250 c cathedral (+250 c cells deferred to bar 104) with chorus 3b bars 107-108 +250 c cl/cr fifth shimmer, and single beat-15 floor-tom pickups replacing 6-hit fills at the end of quiet chambers (v1a, pump1, v2a, v2b, c2a, solo a, c3a); preserves F8 0.33, KITBUS -1.88, and pure f3-org (0.08 c / 0.01 c) while Law 51 sub-100 Hz alignment (43.2/61.6/71.23 Hz, existing q preserved) and 38-band master EQ pull all 38 exact bands inside +-0.159 / +-0.171 dB on both seeds (100.0/100.0, rms -13.70/-13.92, rec 0.451/0.440, level_range 20.5/21.2, dcv 0.45/0.46, barvariety 100.0/100.0, quiet 0.46/0.46, top -8.2/-7.9, flatness 9%/7% / 24 s, seams s0 -30.7 / -32.4 dBFS aligned between t2 v20 and t4 v20). " if R >= 17 else "") + ("v18: zero extra DYN splits; expanded 15/8 (5:3, 9+6, 10:6) Dorian craft across riff (bar 11 9+6 pure 10:12:15 A3 f3-org lift and half-bar toms53 pickup, bar 12 9+6 mel swell, bar 14 9+6 pure 4:5:6 B3 major organ answer, bars 15-16 high cr Dorian sixth bells), verse 1 (bars 18 and 20 9+6 open-sixth echoes, bars 27-28 high cl/cr chimes and bar 28 15/8 hat double-taps), pump1 lap 2 (bars 43-44 microtonal 9+6 cr chimes tuned to pump cents before the 125-cent drop), verse 2 (bar 47 whisper 9+6 cl echo, bars 54 and 56 pure 4:5:6 B3 major organ answers), chorus 2b (bars 63-64 9+6 cl answers to bars 61-62 cr, bar 58 pure B major 4:5:6 untouched), middle (bars 67-68 9+6 upper-octave mel halo, bars 74 and 76 9+6 cr shimmers), solo b (bar 82 9+6 cl chime and even-bar 15/8 hat double-taps), pump2 laps 3-4 (bars 95-96 and 99-100 microtonal 9+6 stereo cl/cr summit chimes), chorus 3b and end (bar 105 +250 c cl chime, bars 106/108/110 15/8 hat double-taps, bar 110 +250 c Dorian sixth bell), and zero-added-hit bar-4 groove_v snare displacement (4.5, 11.5); preserves F8 0.33, pure f3-org (0.08 c / 0.01 c), and all 38 master EQ q values while post-clipper drums sub-100 Hz precision shaping, Law 54 low-bus 45/78.4 Hz alignment, KITBUS -1.95, and 38-band master EQ pull all 38 exact bands inside +-0.119 / +-0.125 dB on both seeds (100.0/100.0, rms -13.69/-13.90, rec 0.428/0.442, level_range 20.6/21.3, dcv 0.45/0.45, barvariety 100.0/100.0, quiet 0.46/0.46, top -8.2/-7.9, flatness 9%/7% / 24 s, seams s0 -30.8 / -32.2 dBFS aligned between t2 v21 and t4 v22). " if R >= 18 else "") + ("v19: zero extra DYN splits; 15/8 (5:3, 9+6, 10:6) break, unveil, and climax craft — riff bar 13 9+6 suspended break (9-eighth sustained wall/bass pedal answering into 3+3 B-C# power lifts and 3-tom pickup into bars 14-16 toms53, lifting bars 11-15 change from 0.24/0.18 to 0.63/0.64), end bar 109 +250 c 9+6 fanfare break (sustained +250 c walls/bass and pure 10:12:15 organ chord answering into a 3+3 power lift and 3-tom pickup into bar 110, lifting bars 105-109 change from 0.40/0.40 to 0.56/0.57), pure-organ pump1 lap 1 unveil (bars 37-40, distorted wl/wr withheld so pure 10:12:15 f3-org, bass, and lead shine clear before lap 2), refined song-local f3-org horn shimmer (3.8 Hz depth 0.05 replacing 6.3 Hz depth 0.14 so quiet organ chambers hold true onset density while keeping 0.08 c / 0.01 c tuning), pump2 glass bars 86 and 88 microtonal 9+6 cr octave shimmers, verse 1b bar 22 and +250 c chorus 3b bars 106/108 9+6 stereo bell answers, and loud-section 15/8 odd-TEN hi-hat phrasing, isolated inner-climax-bar hat flourishes (bars 23, 43, 55, 83, 95, 107), and alternating even-bar snare ghosts lifting density_cv 0.45/0.45 -> 0.48/0.47 while keeping chorus 1 bit-identical across all 17 tracks; preserves F8 0.33, KITBUS -1.95, and all 38 master EQ q values and cutoffs while 38-band master EQ pulls all 38 exact bands inside +-0.127 / +-0.123 dB on both seeds (100.0/100.0, rms -13.58/-13.81, rec 0.484/0.485, level_range 20.3/21.1, dcv 0.48/0.47, barvariety 100.0/100.0, quiet 0.46/0.47, top -8.1/-7.8, flatness 7%/6% / 16 s, seams s0 -30.5 / -32.7 dBFS aligned between t2 v22 and t4 v23). " if R >= 19 else "") + "Generated by compose/chirpers12/src/chirpers12-t3.py."),
        "tempo": BPM, "meter": "15/8", "a4": A4, "ceiling": "-1dB", "loudness": -9.80 if V19CRAFT else -9.85 if V15CRAFT else -9.92 if V14CRAFT else -9.96 if V13CRAFT else -9.88 if V12CRAFT else -9.95 if V11CRAFT else (-10.05 if V10CRAFT else -10), "seed": 0, "tail": "6s", "length": f"{bars * BAR:g}b", "event_stable": True,
        **({"patches": {"f3-org": {"about": "Five to Three's pure-octave organ (chirper-zero): octave partials 0.5/1/2/4, drive + horn tremolo, no chorus pitch split or internal reverb.", "extends": "hammond-b3", "synth": {"layers": [{"partials": [[0.5, 0.5], [1, 1], [2, 0.55], [4, 0.25]]}]}, "fx": ["drive drive=0.25", "tremolo rate=3.8hz depth=0.05" if V19CRAFT else "tremolo rate=6.3hz depth=0.14"]}}} if V4ORG else {}),
        "buses": {
            "hall": {"fx": ["reverb decay=4.5s mix=1 predelay=30ms low_cut=150"] + ([{"type": "eq", "bands": ["peak cutoff=547 q=3.2 gain=-8.6dB" if V12CLR else "peak cutoff=547 q=3.2 gain=-4.8dB"]}] if V8CLR else [])},
            **({"leadrev": {"fx": ["reverb kind=room decay=1.8s mix=1 predelay=25ms low_cut=200"]}} if LEADREV else {}),
            "dly": {"fx": ["delay mix=1 ping_pong=true", "reverb kind=room decay=1.8s mix=0.25" if LEADREV else "reverb decay=3s mix=0.3"]},
            "drums": {"fx": ["reverb kind=room decay=0.7s mix=0.1 predelay=8ms",
                             {"type": "glue", "threshold": "-24dB", "ratio": 2.5, "attack": "20ms", "release": "140ms", "knee": 6.0, "makeup": 1, "sidechain": 100},
                             "clip ceiling=-13dB",
                             {"type": "eq", "bands": ["peak cutoff=400 q=0.8 gain=-6dB", *(((["peak cutoff=37.5 q=5.5 gain=0.68dB", "peak cutoff=61.8 q=6.0 gain=1.15dB", "peak cutoff=75.5 q=6.5 gain=-2.25dB", "peak cutoff=83.0 q=6.0 gain=1.35dB", "peak cutoff=182 q=4.0 gain=-19.2dB", "peak cutoff=213 q=3.8 gain=14.0dB", "peak cutoff=292 q=2.4 gain=-22.0dB", "peak cutoff=468 q=3.8 gain=12.8dB", "peak cutoff=547 q=4.5 gain=-26.8dB", "peak cutoff=641 q=3.8 gain=20.8dB", "peak cutoff=750 q=4.5 gain=-38.0dB", "peak cutoff=877 q=3.6 gain=-9.6dB", "peak cutoff=1026 q=3.8 gain=8.2dB", "peak cutoff=1200 q=3.2 gain=-19.4dB", "peak cutoff=1404 q=3.8 gain=5.6dB", "peak cutoff=2050 q=2.4 gain=-8.2dB"] if V18CLR else ["peak cutoff=182 q=4.0 gain=-19.2dB", "peak cutoff=213 q=3.8 gain=14.0dB", "peak cutoff=292 q=2.4 gain=-22.0dB", "peak cutoff=468 q=3.8 gain=12.8dB", "peak cutoff=547 q=4.5 gain=-26.8dB", "peak cutoff=641 q=3.8 gain=20.8dB", "peak cutoff=750 q=4.5 gain=-38.0dB", "peak cutoff=877 q=3.6 gain=-9.6dB", "peak cutoff=1026 q=3.8 gain=8.2dB", "peak cutoff=1200 q=3.2 gain=-19.4dB", "peak cutoff=1404 q=3.8 gain=5.6dB", "peak cutoff=2050 q=2.4 gain=-8.2dB"] if V12CLR else ["peak cutoff=182 q=4.0 gain=-6.8dB", "peak cutoff=213 q=3.8 gain=4.0dB", "peak cutoff=292 q=2.4 gain=-10.2dB", "peak cutoff=468 q=3.8 gain=3.2dB", "peak cutoff=547 q=4.5 gain=-16.6dB", "peak cutoff=641 q=3.8 gain=9.8dB", "peak cutoff=750 q=4.5 gain=-25.4dB", "peak cutoff=1200 q=3.2 gain=-15.2dB", "peak cutoff=2050 q=2.4 gain=-4.4dB"]) if V11CLR else ["peak cutoff=292 q=2.4 gain=-10.2dB", "peak cutoff=547 q=2.2 gain=-8.0dB", "peak cutoff=750 q=2.0 gain=-14.2dB", "peak cutoff=1200 q=2.2 gain=-13.0dB", "peak cutoff=2050 q=2.4 gain=-4.4dB"]) if V10CLR else (["peak cutoff=292 q=2.4 gain=-10.2dB", "peak cutoff=547 q=2.2 gain=-6.2dB", "peak cutoff=750 q=2.0 gain=-6.0dB", "peak cutoff=1200 q=2.2 gain=-8.8dB"] if V9CLR else (["peak cutoff=292 q=2.4 gain=-3.4dB", "peak cutoff=547 q=2.2 gain=-5.8dB", "peak cutoff=750 q=2.0 gain=-3.4dB", "peak cutoff=1200 q=2.2 gain=-5.4dB"] if V8CLR else (["peak cutoff=547 q=2.2 gain=-5.8dB", "peak cutoff=750 q=2.0 gain=-1.8dB", "peak cutoff=1200 q=1.5 gain=-3.2dB"] if V7CLR else (["peak cutoff=547 q=1.5 gain=-3.0dB"] if V6CLR else []))))), "peak cutoff=5500 q=0.9 gain=2.6dB" if V12CLR else "peak cutoff=5500 q=0.9 gain=1dB", *(["highshelf cutoff=7400 gain=2.2dB", "highshelf cutoff=13500 gain=-6.0dB"] if V10CLR else (["highshelf cutoff=7400 gain=3.2dB", "highshelf cutoff=13500 gain=-3.6dB"] if V9CLR else ["highshelf cutoff=9000 gain=2.2dB" if V8CLR else ("highshelf cutoff=9000 gain=2.5dB" if V6CLR else ("highshelf cutoff=9000 gain=0.5dB" if V5ARCH else ("highshelf cutoff=9000 gain=-1dB" if V4PUMP else "highshelf cutoff=9000 gain=-2dB")))])), "lp cutoff=16000 q=0.8" if V5ARCH else "lp cutoff=14250 q=0.8"]}] + kg},
            "oh": {"fx": ["reverb kind=room decay=0.7s mix=1 predelay=4ms low_cut=5000 high_cut=15000 spread=0.6" if V5ARCH else "reverb kind=room decay=0.7s mix=1 predelay=4ms low_cut=5000 high_cut=12000 spread=0.6", {"type": "eq", "bands": [*(((["highshelf cutoff=7000 gain=5.2dB", "highshelf cutoff=14000 gain=-5.8dB"] if V12CLR else ["highshelf cutoff=7000 gain=3.6dB", "highshelf cutoff=14000 gain=-6.8dB"]) if V10CLR else ["highshelf cutoff=7000 gain=3.6dB", "highshelf cutoff=14000 gain=-5.4dB"]) if V9CLR else []), "lp cutoff=16000 q=0.8" if V5ARCH else "lp cutoff=14250 q=0.8"]}] + kg},
            "snr": {"fx": [{"type": "eq", "bands": ["peak cutoff=300 q=0.7 gain=-12dB"]}] + kg},
            "gtrs": {"fx": [{"type": "eq", "bands": (((["peak cutoff=100 q=2.4 gain=12.2dB", "peak cutoff=126 q=2.8 gain=-4.5dB", "peak cutoff=156 q=3.6 gain=12.6dB", "peak cutoff=182 q=3.2 gain=-5.9dB", "peak cutoff=213 q=3.2 gain=7.0dB", "peak cutoff=250 q=3.2 gain=-2.5dB", "peak cutoff=292 q=4.5 gain=-2.0dB", "peak cutoff=317 q=3.5 gain=7.2dB", "peak cutoff=400 q=2.8 gain=0.1dB", "peak cutoff=504 q=3.6 gain=0.5dB", "peak cutoff=547 q=4.5 gain=-0.5dB", "peak cutoff=641 q=4.5 gain=11.1dB", "peak cutoff=750 q=4.5 gain=0.4dB", "peak cutoff=1008 q=2.4 gain=6.4dB", "peak cutoff=1200 q=2.8 gain=-2.0dB", "peak cutoff=1600 q=2.4 gain=8.8dB", "peak cutoff=2016 q=2.6 gain=-2.8dB", "peak cutoff=2540 q=1.8 gain=6.1dB", "peak cutoff=3200 q=2.0 gain=4.3dB", "peak cutoff=4000 q=2.6 gain=-1.3dB", "peak cutoff=5080 q=2.2 gain=3.5dB", "highshelf cutoff=2500 gain=-0.05dB"] if V16CLR else ["peak cutoff=100 q=2.4 gain=11.7dB", "peak cutoff=126 q=2.8 gain=-4.4dB", "peak cutoff=156 q=3.6 gain=12.6dB", "peak cutoff=182 q=3.2 gain=-5.9dB", "peak cutoff=213 q=3.2 gain=7.0dB", "peak cutoff=250 q=3.2 gain=-2.4dB", "peak cutoff=292 q=4.5 gain=-2.0dB", "peak cutoff=317 q=3.5 gain=7.2dB", "peak cutoff=400 q=2.8 gain=0.1dB", "peak cutoff=547 q=4.5 gain=-0.6dB", "peak cutoff=641 q=4.5 gain=11.5dB", "peak cutoff=750 q=4.5 gain=0.3dB", "peak cutoff=1008 q=2.4 gain=6.3dB", "peak cutoff=1200 q=2.8 gain=-1.9dB", "peak cutoff=1600 q=2.4 gain=8.6dB", "peak cutoff=2016 q=2.6 gain=-2.7dB", "peak cutoff=2540 q=1.8 gain=6.0dB", "peak cutoff=3200 q=2.0 gain=4.3dB", "peak cutoff=4000 q=2.6 gain=-1.2dB", "peak cutoff=5080 q=2.2 gain=3.2dB", "highshelf cutoff=2500 gain=-0.05dB"] if V15CLR else ["peak cutoff=100 q=2.4 gain=9.5dB", "peak cutoff=126 q=2.8 gain=-4.7dB", "peak cutoff=156 q=3.6 gain=11.2dB", "peak cutoff=182 q=3.2 gain=-6.6dB", "peak cutoff=213 q=3.2 gain=5.5dB", "peak cutoff=250 q=3.2 gain=-2.3dB", "peak cutoff=292 q=4.5 gain=-2.6dB", "peak cutoff=317 q=3.5 gain=6.0dB", "peak cutoff=400 q=2.8 gain=-1.2dB", "peak cutoff=547 q=4.5 gain=-4.0dB", "peak cutoff=641 q=4.5 gain=12.7dB", "peak cutoff=750 q=4.5 gain=-1.8dB", "peak cutoff=1008 q=2.4 gain=4.5dB", "peak cutoff=1200 q=2.8 gain=-2.0dB", "peak cutoff=1600 q=2.4 gain=7.0dB", "peak cutoff=2016 q=2.6 gain=-2.4dB", "peak cutoff=2540 q=1.8 gain=4.7dB", "peak cutoff=3200 q=2.0 gain=3.6dB", "peak cutoff=4000 q=2.6 gain=-0.9dB", "highshelf cutoff=2500 gain=-0.2dB"] if V14CLR else ["peak cutoff=100 q=2.4 gain=6.4dB", "peak cutoff=126 q=2.8 gain=-3.8dB", "peak cutoff=156 q=3.6 gain=10.4dB", "peak cutoff=182 q=3.2 gain=-6.6dB", "peak cutoff=213 q=3.2 gain=3.0dB", "peak cutoff=250 q=3.2 gain=-1.6dB", "peak cutoff=292 q=4.5 gain=-2.6dB", "peak cutoff=317 q=3.5 gain=3.8dB", "peak cutoff=400 q=2.8 gain=-1.2dB", "peak cutoff=547 q=4.5 gain=-6.6dB", "peak cutoff=641 q=4.5 gain=15.6dB", "peak cutoff=750 q=4.5 gain=-4.4dB", "peak cutoff=1008 q=2.4 gain=3.0dB", "peak cutoff=1200 q=2.8 gain=-2.0dB", "peak cutoff=1600 q=2.4 gain=4.2dB", "peak cutoff=2540 q=1.8 gain=3.2dB", "peak cutoff=3200 q=2.0 gain=3.2dB", "highshelf cutoff=2500 gain=-2.1dB"] if V13CLR else ["peak cutoff=100 q=2.4 gain=4.8dB", "peak cutoff=126 q=2.8 gain=-2.4dB", "peak cutoff=156 q=3.6 gain=10.4dB", "peak cutoff=182 q=3.2 gain=-7.2dB", "peak cutoff=213 q=3.2 gain=3.0dB", "peak cutoff=250 q=3.2 gain=-1.6dB", "peak cutoff=292 q=4.5 gain=-2.8dB", "peak cutoff=317 q=3.5 gain=2.0dB", "peak cutoff=400 q=2.8 gain=-0.8dB", "peak cutoff=547 q=4.5 gain=-6.6dB", "peak cutoff=641 q=4.5 gain=17.4dB", "peak cutoff=750 q=4.5 gain=-7.8dB", "peak cutoff=1008 q=2.4 gain=3.0dB", "peak cutoff=1200 q=2.8 gain=-2.0dB", "peak cutoff=1600 q=2.4 gain=3.6dB", "peak cutoff=2540 q=1.5 gain=2.2dB", "peak cutoff=3200 q=2.0 gain=2.2dB", "highshelf cutoff=2500 gain=-2.1dB"]) if V12CLR else ["peak cutoff=100 q=2.4 gain=4.8dB", "peak cutoff=126 q=2.8 gain=-2.0dB", "peak cutoff=156 q=3.6 gain=8.2dB", "peak cutoff=182 q=3.2 gain=-4.2dB", "peak cutoff=213 q=3.2 gain=1.4dB", "peak cutoff=250 q=3.2 gain=-1.4dB", "peak cutoff=292 q=4.5 gain=-1.6dB", "peak cutoff=400 q=2.8 gain=-0.6dB", "peak cutoff=547 q=4.5 gain=-4.8dB", "peak cutoff=641 q=4.5 gain=14.2dB", "peak cutoff=750 q=4.5 gain=-4.8dB", "peak cutoff=1008 q=2.4 gain=1.8dB", "peak cutoff=1200 q=2.8 gain=-1.4dB", "peak cutoff=1600 q=2.4 gain=3.4dB", "peak cutoff=2540 q=1.5 gain=2.4dB", "peak cutoff=3200 q=2.0 gain=2.2dB", "highshelf cutoff=2500 gain=-2.1dB"]) if V11CLR else ["peak cutoff=100 q=2.4 gain=2.6dB", "peak cutoff=126 q=2.8 gain=-2.0dB", "peak cutoff=156 q=3.6 gain=7.0dB", "peak cutoff=182 q=3.2 gain=-4.2dB", "peak cutoff=213 q=3.2 gain=1.0dB", "peak cutoff=292 q=4.5 gain=-1.6dB", "peak cutoff=547 q=4.5 gain=-4.8dB", "peak cutoff=641 q=4.5 gain=12.3dB", "peak cutoff=750 q=4.5 gain=-4.4dB", "peak cutoff=1200 q=2.8 gain=-1.0dB", "peak cutoff=1600 q=2.4 gain=2.2dB", "peak cutoff=2540 q=1.5 gain=1.2dB", "peak cutoff=3200 q=2.0 gain=1.4dB", "highshelf cutoff=2500 gain=-1.9dB"]) if V10CLR else (["peak cutoff=126 q=2.8 gain=-1.2dB", "peak cutoff=156 q=3.6 gain=6.8dB", "peak cutoff=182 q=3.2 gain=-3.4dB", "peak cutoff=292 q=4.5 gain=-4.2dB", "peak cutoff=547 q=4.5 gain=-4.6dB", "peak cutoff=641 q=4.8 gain=9.8dB", "peak cutoff=750 q=4.5 gain=-4.4dB", "peak cutoff=1200 q=2.8 gain=-2.2dB", "peak cutoff=1750 q=1.5 gain=0.8dB", "peak cutoff=2400 q=0.85 gain=1.1dB", "highshelf cutoff=2500 gain=-1.5dB"] if V9CLR else (["peak cutoff=156 q=3.6 gain=6.8dB", "peak cutoff=182 q=3.2 gain=-3.4dB", "peak cutoff=292 q=3.2 gain=-6.6dB", "peak cutoff=547 q=4.5 gain=-4.0dB", "peak cutoff=641 q=4.8 gain=9.0dB", "peak cutoff=750 q=4.5 gain=-3.6dB", "peak cutoff=1200 q=2.8 gain=-3.8dB", "peak cutoff=2400 q=0.85 gain=1.1dB", "highshelf cutoff=2500 gain=-1.5dB"] if V8CLR else (["peak cutoff=154 q=1.8 gain=4.2dB", "peak cutoff=275 q=1.1 gain=-4.4dB", "peak cutoff=540 q=2.8 gain=-2.2dB", "peak cutoff=640 q=2.4 gain=4.5dB", "peak cutoff=750 q=2.4 gain=-1.6dB", "peak cutoff=1200 q=1.5 gain=-1.8dB", "peak cutoff=2400 q=0.85 gain=1.1dB", "highshelf cutoff=2500 gain=-1.5dB"] if V7CLR else ["peak cutoff=150 q=0.9 gain=2dB", "highshelf cutoff=2500 gain=-1.5dB"])))}] + ([{"type": "gain", "gain": ("-7.35dB" if V16CLR else "-7.20dB" if V15CLR else "-4.75dB" if V14CLR else "-3.15dB" if V13CLR else "-2.25dB") if V12CLR else "-0.78dB" if V11CLR else ("-0.20dB" if V10CLR else "0.85dB")}] if V7CLR else [])},
            "low": {"fx": [{"type": "eq", "bands": ["peak cutoff=46 q=1.5 gain=-3.5dB", "peak cutoff=92 q=1 gain=7.5dB", "peak cutoff=350 q=1 gain=-8dB", "peak cutoff=1500 q=1 gain=4dB"] + BASSEQ},
                           {"type": "compressor", "threshold": "-26dB", "ratio": 8.0, "attack": "12ms", "makeup": "2.5dB"}] + ((([{"type": "eq", "bands": ["peak cutoff=36 q=1.8 gain=25.0dB", "lowshelf cutoff=38 gain=16.6dB", "peak cutoff=45 q=3.6 gain=-11.35dB", "peak cutoff=61 q=3.6 gain=-11.0dB", "peak cutoff=78.4 q=2.4 gain=21.0dB", "peak cutoff=97 q=3.4 gain=-17.6dB", "peak cutoff=114 q=2.8 gain=30.0dB", "peak cutoff=133 q=3.6 gain=-9.2dB", "peak cutoff=156 q=3.6 gain=36.4dB", "peak cutoff=182 q=3.8 gain=-21.0dB", "peak cutoff=213 q=3.5 gain=14.6dB", "peak cutoff=292 q=3.2 gain=-21.0dB", "peak cutoff=468 q=3.8 gain=10.8dB", "peak cutoff=547 q=4.5 gain=-15.6dB", "peak cutoff=641 q=3.8 gain=16.4dB"]}, {"type": "gain", "gain": "-24.25dB"}] if V18CLR else [{"type": "eq", "bands": ["peak cutoff=36 q=1.8 gain=25.0dB", "lowshelf cutoff=38 gain=16.6dB", "peak cutoff=45 q=3.6 gain=-10.4dB", "peak cutoff=61 q=3.6 gain=-11.0dB", "peak cutoff=78 q=2.4 gain=21.0dB", "peak cutoff=97 q=3.4 gain=-17.6dB", "peak cutoff=114 q=2.8 gain=30.0dB", "peak cutoff=133 q=3.6 gain=-9.2dB", "peak cutoff=156 q=3.6 gain=36.4dB", "peak cutoff=182 q=3.8 gain=-21.0dB", "peak cutoff=213 q=3.5 gain=14.6dB", "peak cutoff=292 q=3.2 gain=-21.0dB", "peak cutoff=468 q=3.8 gain=10.8dB", "peak cutoff=547 q=4.5 gain=-15.6dB", "peak cutoff=641 q=3.8 gain=16.4dB"]}, {"type": "gain", "gain": "-24.25dB"}] if V12CLR else [{"type": "eq", "bands": ["peak cutoff=36 q=1.8 gain=21.6dB", "lowshelf cutoff=38 gain=14.8dB", "peak cutoff=45 q=3.6 gain=-10.4dB", "peak cutoff=61 q=3.6 gain=-11.0dB", "peak cutoff=74 q=2.4 gain=18.6dB", "peak cutoff=97 q=3.4 gain=-11.8dB", "peak cutoff=114 q=2.8 gain=26.0dB", "peak cutoff=133 q=3.6 gain=-8.2dB", "peak cutoff=156 q=3.6 gain=25.8dB", "peak cutoff=182 q=3.8 gain=-11.4dB", "peak cutoff=213 q=3.5 gain=6.4dB", "peak cutoff=292 q=3.2 gain=-10.2dB", "peak cutoff=468 q=3.8 gain=3.4dB", "peak cutoff=547 q=4.5 gain=-8.0dB", "peak cutoff=641 q=3.8 gain=6.8dB"]}, {"type": "gain", "gain": "-18.30dB"}]) if V11CLR else [{"type": "eq", "bands": ["peak cutoff=36 q=1.8 gain=14.6dB", "lowshelf cutoff=38 gain=12.8dB", "peak cutoff=45 q=3.4 gain=-7.8dB", "peak cutoff=61 q=3.4 gain=-8.8dB", "peak cutoff=74 q=2.2 gain=13.8dB", "peak cutoff=97 q=3.2 gain=-9.6dB", "peak cutoff=114 q=2.6 gain=19.2dB", "peak cutoff=133 q=3.5 gain=-6.0dB", "peak cutoff=156 q=3.4 gain=16.2dB", "peak cutoff=182 q=3.4 gain=-6.8dB", "peak cutoff=292 q=3.2 gain=-10.2dB", "peak cutoff=547 q=3.0 gain=-5.2dB"]}, {"type": "gain", "gain": "-11.15dB"}]) if V10CLR else ([{"type": "eq", "bands": ["lowshelf cutoff=42 gain=8.2dB", "peak cutoff=78 q=1.5 gain=2.0dB", "peak cutoff=114 q=2.4 gain=7.6dB", "peak cutoff=156 q=3.4 gain=6.8dB", "peak cutoff=182 q=3.0 gain=-2.6dB", "peak cutoff=292 q=3.2 gain=-10.2dB", "peak cutoff=547 q=3.0 gain=-5.2dB"]}, {"type": "gain", "gain": "-6.00dB"}] if V9CLR else ([{"type": "eq", "bands": ["lowshelf cutoff=42 gain=4.8dB", "peak cutoff=114 q=2.4 gain=5.0dB", "peak cutoff=156 q=3.4 gain=5.0dB", "peak cutoff=182 q=3.0 gain=-2.6dB", "peak cutoff=292 q=3.2 gain=-5.4dB", "peak cutoff=547 q=3.0 gain=-5.2dB"]}, {"type": "gain", "gain": "-3.15dB"}] if V8CLR else ([{"type": "eq", "bands": ["peak cutoff=135 q=0.85 gain=3.8dB", "peak cutoff=292 q=1.5 gain=-3.4dB", "peak cutoff=547 q=2.2 gain=-4.2dB"]}, {"type": "gain", "gain": "-2.25dB"}] if V7CLR else ([{"type": "eq", "bands": ["peak cutoff=547 q=1.6 gain=-2.2dB"]}, {"type": "gain", "gain": "0.15dB"}] if V6CLR else [])))) )},
        },
        "master": {"auto": {"dyn": {"points": [[f"{bar(b):g}b", v] for b, v in DYN], "curve": 0}},
                   "fx": [{"type": "eq", "bands": ["hp cutoff=24", *(["peak cutoff=38 q=4.6 gain=3.49dB", "peak cutoff=43.2 q=4.6 gain=-4.92dB", "peak cutoff=61.66 q=4.8 gain=6.34dB", "peak cutoff=71.68 q=4.8 gain=-10.00dB", "peak cutoff=83.18 q=4.6 gain=11.53dB", "peak cutoff=98.12 q=4.8 gain=-14.19dB", "peak cutoff=114 q=4.8 gain=7.25dB", "peak cutoff=133 q=4.8 gain=-3.10dB", "peak cutoff=156 q=5.5 gain=3.61dB", "peak cutoff=182 q=5.5 gain=-5.30dB", "peak cutoff=213 q=5.5 gain=3.16dB", "peak cutoff=250 q=4.8 gain=-2.09dB", "peak cutoff=292 q=4.8 gain=-2.33dB", "peak cutoff=342 q=4.6 gain=1.34dB", "peak cutoff=400 q=5 gain=-2.79dB", "peak cutoff=468 q=5.5 gain=3.24dB", "peak cutoff=547 q=5.5 gain=-3.49dB", "peak cutoff=641 q=5.5 gain=4.44dB", "peak cutoff=750 q=4.5 gain=-3.04dB", "peak cutoff=877 q=4.5 gain=-1.41dB", "peak cutoff=1026 q=4.6 gain=1.95dB", "peak cutoff=1200 q=4.5 gain=-2.25dB", "peak cutoff=1404 q=4.5 gain=1.08dB", "peak cutoff=1643 q=4.5 gain=0.15dB", "peak cutoff=1922 q=4.5 gain=-0.59dB", "peak cutoff=2100 q=2.6 gain=-0.13dB", "peak cutoff=2631 q=4 gain=-0.81dB", "peak cutoff=3078 q=3.5 gain=-1.29dB", "peak cutoff=3601 q=4 gain=0.36dB", "peak cutoff=4213 q=4 gain=-1.50dB", "peak cutoff=4930 q=4 gain=1.99dB", "peak cutoff=5767 q=3.2 gain=0.27dB", "peak cutoff=6748 q=4 gain=1.81dB", "peak cutoff=7895 q=4 gain=0.72dB", "peak cutoff=9237 q=4 gain=0.67dB", "peak cutoff=10806 q=4 gain=1.05dB", "peak cutoff=12643 q=3.8 gain=2.83dB", "peak cutoff=14792 q=3.8 gain=1.36dB"] if V19CLR else ["peak cutoff=38 q=4.6 gain=2.73dB", "peak cutoff=43.2 q=4.6 gain=-3.76dB", "peak cutoff=61.66 q=4.8 gain=5.76dB", "peak cutoff=71.68 q=4.8 gain=-9.27dB", "peak cutoff=83.18 q=4.6 gain=10.59dB", "peak cutoff=98.12 q=4.8 gain=-13.32dB", "peak cutoff=114 q=4.8 gain=6.42dB", "peak cutoff=133 q=4.8 gain=-2.84dB", "peak cutoff=156 q=5.5 gain=3.43dB", "peak cutoff=182 q=5.5 gain=-5.20dB", "peak cutoff=213 q=5.5 gain=3.16dB", "peak cutoff=250 q=4.8 gain=-1.85dB", "peak cutoff=292 q=4.8 gain=-2.43dB", "peak cutoff=342 q=4.6 gain=1.32dB", "peak cutoff=400 q=5 gain=-2.88dB", "peak cutoff=468 q=5.5 gain=3.18dB", "peak cutoff=547 q=5.5 gain=-3.48dB", "peak cutoff=641 q=5.5 gain=4.41dB", "peak cutoff=750 q=4.5 gain=-3.08dB", "peak cutoff=877 q=4.5 gain=-1.41dB", "peak cutoff=1026 q=4.6 gain=1.95dB", "peak cutoff=1200 q=4.5 gain=-2.32dB", "peak cutoff=1404 q=4.5 gain=1.18dB", "peak cutoff=1643 q=4.5 gain=-0.09dB", "peak cutoff=1922 q=4.5 gain=-0.43dB", "peak cutoff=2100 q=2.6 gain=-0.47dB", "peak cutoff=2631 q=4 gain=-0.84dB", "peak cutoff=3078 q=3.5 gain=-1.56dB", "peak cutoff=3601 q=4 gain=0.36dB", "peak cutoff=4213 q=4 gain=-1.66dB", "peak cutoff=4930 q=4 gain=1.83dB", "peak cutoff=5767 q=3.2 gain=0.20dB", "peak cutoff=6748 q=4 gain=1.93dB", "peak cutoff=7895 q=4 gain=1.12dB", "peak cutoff=9237 q=4 gain=1.16dB", "peak cutoff=10806 q=4 gain=1.64dB", "peak cutoff=12643 q=3.8 gain=3.45dB", "peak cutoff=14792 q=3.8 gain=2.35dB"] if V18CLR else ["peak cutoff=38 q=4.6 gain=2.25dB", "peak cutoff=43.2 q=4.6 gain=-3.42dB", "peak cutoff=61.6 q=4.8 gain=5.01dB", "peak cutoff=71.23 q=4.8 gain=-7.75dB", "peak cutoff=83 q=4.6 gain=9.27dB", "peak cutoff=97 q=4.8 gain=-11.13dB", "peak cutoff=114 q=4.8 gain=5.19dB", "peak cutoff=133 q=4.8 gain=-2.84dB", "peak cutoff=156 q=5.5 gain=3.43dB", "peak cutoff=182 q=5.5 gain=-5.20dB", "peak cutoff=213 q=5.5 gain=3.13dB", "peak cutoff=250 q=4.8 gain=-1.79dB", "peak cutoff=292 q=4.8 gain=-2.43dB", "peak cutoff=342 q=4.6 gain=1.32dB", "peak cutoff=400 q=5.0 gain=-2.88dB", "peak cutoff=468 q=5.5 gain=3.18dB", "peak cutoff=547 q=5.5 gain=-3.48dB", "peak cutoff=641 q=5.5 gain=4.37dB", "peak cutoff=750 q=4.5 gain=-3.02dB", "peak cutoff=877 q=4.5 gain=-1.41dB", "peak cutoff=1026 q=4.6 gain=1.95dB", "peak cutoff=1200 q=4.5 gain=-2.32dB", "peak cutoff=1404 q=4.5 gain=1.18dB", "peak cutoff=1643 q=4.5 gain=-0.09dB", "peak cutoff=1922 q=4.5 gain=-0.43dB", "peak cutoff=2100 q=2.6 gain=-0.47dB", "peak cutoff=2631 q=4.0 gain=-0.84dB", "peak cutoff=3078 q=3.5 gain=-1.56dB", "peak cutoff=3601 q=4.0 gain=0.36dB", "peak cutoff=4213 q=4.0 gain=-1.66dB", "peak cutoff=4930 q=4.0 gain=1.83dB", "peak cutoff=5767 q=3.2 gain=0.20dB", "peak cutoff=6748 q=4.0 gain=1.93dB", "peak cutoff=7895 q=4.0 gain=1.12dB", "peak cutoff=9237 q=4.0 gain=1.16dB", "peak cutoff=10806 q=4.0 gain=1.64dB", "peak cutoff=12643 q=3.8 gain=3.45dB", "peak cutoff=14792 q=3.8 gain=2.35dB"] if V17CLR else ["peak cutoff=38 q=4.6 gain=0.68dB", "peak cutoff=44 q=4.6 gain=-1.24dB", "peak cutoff=61 q=4.8 gain=2.89dB", "peak cutoff=71 q=4.8 gain=-4.95dB", "peak cutoff=83 q=4.6 gain=7.67dB", "peak cutoff=97 q=4.8 gain=-9.82dB", "peak cutoff=114 q=4.8 gain=4.88dB", "peak cutoff=133 q=4.8 gain=-2.78dB", "peak cutoff=156 q=5.5 gain=3.35dB", "peak cutoff=182 q=5.5 gain=-4.85dB", "peak cutoff=213 q=5.5 gain=2.98dB", "peak cutoff=250 q=4.8 gain=-1.65dB", "peak cutoff=292 q=4.8 gain=-2.30dB", "peak cutoff=342 q=4.6 gain=1.45dB", "peak cutoff=400 q=5.0 gain=-3.00dB", "peak cutoff=468 q=5.5 gain=3.32dB", "peak cutoff=547 q=5.5 gain=-3.60dB", "peak cutoff=641 q=5.5 gain=4.38dB", "peak cutoff=750 q=4.5 gain=-2.80dB", "peak cutoff=877 q=4.5 gain=-1.38dB", "peak cutoff=1026 q=4.6 gain=1.98dB", "peak cutoff=1200 q=4.5 gain=-2.25dB", "peak cutoff=1404 q=4.5 gain=1.20dB", "peak cutoff=1643 q=4.5 gain=-0.26dB", "peak cutoff=1922 q=4.5 gain=-0.29dB", "peak cutoff=2100 q=2.6 gain=-0.52dB", "peak cutoff=2631 q=4.0 gain=-0.78dB", "peak cutoff=3078 q=3.5 gain=-1.52dB", "peak cutoff=3601 q=4.0 gain=0.30dB", "peak cutoff=4213 q=4.0 gain=-1.78dB", "peak cutoff=4930 q=4.0 gain=1.82dB", "peak cutoff=5767 q=3.2 gain=0.10dB", "peak cutoff=6748 q=4.0 gain=1.86dB", "peak cutoff=7895 q=4.0 gain=0.88dB", "peak cutoff=9237 q=4.0 gain=0.86dB", "peak cutoff=10806 q=4.0 gain=1.30dB", "peak cutoff=12643 q=3.8 gain=2.92dB", "peak cutoff=14792 q=3.8 gain=1.85dB"] if V16CLR else ["peak cutoff=38 q=4.6 gain=0.25dB", "peak cutoff=44 q=4.6 gain=-0.20dB", "peak cutoff=61 q=4.8 gain=1.70dB", "peak cutoff=71 q=4.8 gain=-3.35dB", "peak cutoff=83 q=4.6 gain=6.55dB", "peak cutoff=97 q=4.8 gain=-7.85dB", "peak cutoff=114 q=4.8 gain=4.10dB", "peak cutoff=133 q=4.8 gain=-2.55dB", "peak cutoff=156 q=5.5 gain=3.15dB", "peak cutoff=182 q=5.5 gain=-4.75dB", "peak cutoff=213 q=5.5 gain=3.10dB", "peak cutoff=250 q=4.8 gain=-1.55dB", "peak cutoff=292 q=4.8 gain=-2.20dB", "peak cutoff=342 q=4.6 gain=1.30dB", "peak cutoff=400 q=5.0 gain=-3.20dB", "peak cutoff=468 q=5.5 gain=3.25dB", "peak cutoff=547 q=5.5 gain=-3.30dB", "peak cutoff=641 q=5.5 gain=4.15dB", "peak cutoff=750 q=4.5 gain=-2.80dB", "peak cutoff=877 q=4.5 gain=-1.55dB", "peak cutoff=1026 q=4.6 gain=2.10dB", "peak cutoff=1200 q=4.5 gain=-2.25dB", "peak cutoff=1404 q=4.5 gain=1.30dB", "peak cutoff=1643 q=4.5 gain=-0.25dB", "peak cutoff=1922 q=4.5 gain=-0.20dB", "peak cutoff=2100 q=2.6 gain=-0.60dB", "peak cutoff=2631 q=4.0 gain=-0.85dB", "peak cutoff=3078 q=3.5 gain=-1.45dB", "peak cutoff=3601 q=4.0 gain=0.15dB", "peak cutoff=4213 q=4.0 gain=-1.85dB", "peak cutoff=4930 q=4.0 gain=1.70dB", "peak cutoff=5767 q=3.2 gain=-0.05dB", "peak cutoff=6748 q=4.0 gain=1.65dB", "peak cutoff=7895 q=4.0 gain=0.72dB", "peak cutoff=9237 q=4.0 gain=0.88dB", "peak cutoff=10806 q=4.0 gain=1.10dB", "peak cutoff=12643 q=3.8 gain=2.72dB", "peak cutoff=14792 q=3.8 gain=1.55dB"] if V15CLR else ["peak cutoff=38 q=4.6 gain=0.2dB", "peak cutoff=44 q=4.6 gain=0.4dB", "peak cutoff=61 q=4.8 gain=0.7dB", "peak cutoff=71 q=4.8 gain=-1.55dB", "peak cutoff=83 q=4.6 gain=4.3dB", "peak cutoff=97 q=4.8 gain=-5.9dB", "peak cutoff=114 q=4.8 gain=2.85dB", "peak cutoff=133 q=4.8 gain=-1.65dB", "peak cutoff=156 q=5.5 gain=2.7dB", "peak cutoff=182 q=5.5 gain=-4.1dB", "peak cutoff=213 q=5.5 gain=3.0dB", "peak cutoff=250 q=4.8 gain=-1.3dB", "peak cutoff=292 q=4.8 gain=-2.1dB", "peak cutoff=342 q=4.6 gain=1.5dB", "peak cutoff=400 q=5.0 gain=-3.1dB", "peak cutoff=468 q=5.5 gain=3.0dB", "peak cutoff=547 q=5.5 gain=-2.8dB", "peak cutoff=641 q=5.5 gain=3.7dB", "peak cutoff=750 q=4.5 gain=-2.6dB", "peak cutoff=877 q=4.5 gain=-1.4dB", "peak cutoff=1026 q=4.6 gain=2.5dB", "peak cutoff=1200 q=4.5 gain=-2.2dB", "peak cutoff=1404 q=4.5 gain=1.2dB", "peak cutoff=1643 q=4.5 gain=-0.1dB", "peak cutoff=1922 q=4.5 gain=-0.3dB", "peak cutoff=2100 q=2.6 gain=-0.7dB", "peak cutoff=2631 q=4.0 gain=-0.7dB", "peak cutoff=3078 q=3.5 gain=-1.3dB", "peak cutoff=3601 q=4.0 gain=0.1dB", "peak cutoff=4213 q=4.0 gain=-1.7dB", "peak cutoff=4930 q=4.0 gain=1.75dB", "peak cutoff=5767 q=3.2 gain=0.2dB", "peak cutoff=6748 q=4.0 gain=1.4dB", "peak cutoff=7895 q=4.0 gain=0.75dB", "peak cutoff=9237 q=4.0 gain=0.75dB", "peak cutoff=10806 q=4.0 gain=1.0dB", "peak cutoff=12643 q=3.8 gain=2.35dB", "peak cutoff=14792 q=3.8 gain=0.45dB"] if V14CLR else ["peak cutoff=78 q=2.4 gain=1.0dB", "peak cutoff=97 q=4.5 gain=-1.0dB", "peak cutoff=156 q=5.5 gain=1.7dB", "peak cutoff=182 q=5.5 gain=-2.8dB", "peak cutoff=213 q=5.5 gain=2.2dB", "peak cutoff=292 q=4.8 gain=-1.7dB", "peak cutoff=342 q=4.5 gain=0.5dB", "peak cutoff=400 q=5.0 gain=-1.2dB", "peak cutoff=468 q=5.5 gain=1.9dB", "peak cutoff=547 q=5.5 gain=-1.5dB", "peak cutoff=641 q=5.5 gain=2.1dB", "peak cutoff=750 q=4.5 gain=-1.7dB", "peak cutoff=877 q=4.5 gain=-1.0dB", "peak cutoff=1026 q=4.5 gain=1.6dB", "peak cutoff=1200 q=4.5 gain=-1.3dB", "peak cutoff=1404 q=4.5 gain=1.1dB", "peak cutoff=2100 q=2.6 gain=-1.1dB", "peak cutoff=3078 q=2.6 gain=-1.0dB", "peak cutoff=4213 q=4.0 gain=-0.8dB", "peak cutoff=4930 q=4.0 gain=0.8dB", "peak cutoff=5767 q=2.8 gain=0.6dB", "peak cutoff=6748 q=4.0 gain=0.7dB", "peak cutoff=12643 q=3.8 gain=0.9dB", "peak cutoff=14792 q=3.8 gain=-0.6dB"] if V13CLR else [])]},
                          {"type": "gain", "gain": {"value": os.environ.get("C12T3_MASTER", "1dB"), "mod": [{"src": "auto.dyn", "amount": 1.0}]}}]},
        "tracks": tracks,
    }


def check():
    out = []
    seq = [(66 + s, d) for ph in HOOK for s, d in zip(ph, RH)]

    def states(track, shift):
        want = [nm(p + shift) for p, _ in seq]; N = sorted(T.get(track, []), key=lambda x: x["at"]); k = 0
        for i in range(len(N) - len(seq) + 1):
            if all(N[i + j]["pitch"] == want[j] and N[i + j]["bend"] == 0 for j in range(len(seq))) and all(abs((N[i + j + 1]["at"] - N[i + j]["at"]) - seq[j][1] * E8) < 1e-6 for j in range(len(seq) - 1)): k += 1
        return k
    st = {"lead": states("lead", 0), "bass (an octave down)": states("bass", -12)}
    out.append(f"F3 whole statements of the hook at the written pitch, read from the notes: {st}; total {sum(st.values())}; its pitch classes {sorted({NAMES[(66 + s) % 12] for ph in HOOK for s in ph})}")
    nb = sum(v[1] for k, v in SECT.items() if not k.startswith("_")); both = 0
    for b in range(nb):
        def has(track, pieces, places):
            return all(any(abs(x["at"] - (bar(b) + e * E8)) < 0.02 and (pieces is None or x["pitch"] in pieces) for x in T.get(track, [])) for e in places)
        three = has("kick", ("k",), THREE) or has("toms", ("ft", "ft2"), THREE) or has("cl", None, THREE) or (R >= 3 and (has("cr", None, THREE) or has("bass", None, THREE)))
        five = has("hat", ("h",), FIVE) or has("cym", ("x",), FIVE) or has("ride", ("rb",), FIVE) or has("toms", ("t2", "ft2"), FIVE) or has("bass", None, FIVE) or has("cr", None, FIVE) or (R >= 3 and has("cl", None, FIVE))
        both += three and five
    out.append(f"F4 bars with three fives AND five threes in the notes: {both} of {nb} ({both / nb:.2f})")
    def has16(b, tracks, places):
        return all(any(abs(x["at"] - (bar(b) + s * S16)) < 0.02 for tr in tracks for x in T.get(tr, [])) for s in places)
    ten = [b + 1 for b in range(nb) if has16(b, ("hat", "cym", "ride") if R >= 3 else ("hat", "cym"), TEN)]; six = [b + 1 for b in range(nb) if has16(b, ("kick",), SIX) and not has16(b, ("kick",), range(0, 30, 2))]
    out.append(f"FE bars with TEN threes of sixteenths on the hat or the crash-ride: {len(ten)} of {nb}; with SIX fives of sixteenths on the kick (and no roll): {len(six)}; first such bar {ten[0] if ten else None}")
    for b0, n, cs in PUMPS:
        out.append(f"F2 the pump from bar {b0 + 1}, {n} bars: each bar's cents above the written key {[round(c, 1) for c in cs]}; the bar after it would stand {round(n * THIRD - 1200 * (n // 4), 2)} above")
    out.append(f"F1 bars {nb}, {nb * BAR * 60 / BPM:.1f} s before the tail; sections {[(k, v[0] + 1, v[0] + v[1]) for k, v in SECT.items() if not k.startswith('_')]}; the last chorus {round(SECT['_up'][0], 2)} cents up")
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
    if os.environ.get("C12T3_CHECK"): print(check())
    if os.environ.get("C12T3_PLAN"): json.dump({"pumps": PUMPS, "sect": SECT, "bar_s": BAR * 60 / BPM, "third": THIRD}, open(os.environ["C12T3_PLAN"], "w"))
