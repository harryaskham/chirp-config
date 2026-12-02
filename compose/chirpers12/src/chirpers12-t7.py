#!/usr/bin/env python3
"""chirpers 12 (Open Fifth), track 7: "Seven to Five" (chirper-zero).

THE MIDDLE OF THE SPIRAL. The album's roots are a row of fifths, E B F# C# G# D# | A# | F C G D A and home to E,
and each song's reference pitch a just fifth's worth (1.955 cents) over the last. This song's root is the seventh
of them: seven notes to here, five to go. FROM A SHARP, SIX FIFTHS UP AND SIX FIFTHS DOWN BOTH COME TO E, a comma
apart: the lower is the E the album began on (a4 440.00), the upper the E it ends on (a4 446.00). So every note
here is tuned by its place in the stack of fifths from the root, and every note is then one of the album's roots
at its own pitch. The six below with the root are the LOCRIAN (the verse and the riff: the songs behind); the six
above with the root are the LYDIAN (the chorus: the keys to come). The two modes share A sharp and E and nothing
else; together they are the twelve. The album's hook cannot be said in either: its fourth is in the one and its
fifth in the other.

THE RIFF is the cell TWELVE's first seven notes, E B F# C# G# D# A#, five sixteenths each, and back down. THE
CHORUS is its last five, F C G D A, as chords of seven sixteenths: each chord's fifth is the next chord's root,
and the last chord's fifth, the upper E, is left to the tune. THE BAR is 35 sixteenths: seven fives against five
sevens; the verse is counted in five (the kit on the sevens, the riff on the fives), the chorus in seven (the kit
on the fives, the chords on the sevens): the beat goes 7 to 5 faster.

THE ILLUSION: UP OR DOWN? A tone in every octave under one bell of levels goes from A sharp to E and back. The
half octave is the one step that is as far up as down: every line of the sound moves six semitones and the sound
as a whole goes nowhere. THE WEDGE, under the solo, is the band's own: the guitars go up to E, the bass down.

THE PIVOT (before each chorus): the tone holds the lower E over B, then climbs to the upper E in thirteen steps
of 1.955 cents, a step a five: the album's thirteen reference pitches on one note. The two E's are never sounded
together: that is the opener's and the closer's.

THE ENGINE'S BEND IS THE TRACK'S (probed): a chord takes its root's cents, and no two notes of different places
overlap on one track. E is never written inside a chord on another root.

THE VERSE IS SPARSE (round 2): the bass and a clean guitar carry the seven fives (the clean guitar walks the stack
in pairs: each five a note and the fifth over it), the guitars strike the root's stroke alone, the kit lightens;
verse 2's second half has the riff muted under it and the whole kit. THE THREE PIVOTS ARE THREE SETTINGS OF ONE
CLIMB: with the band; BARE (a ride's bell and the clean guitar's root on the sevens under the tone's fives); PUSHED
(the bass and the kick strike the sevens). THE BASS'S LOW NOTES: two of the riff's seven an octave down (C sharp 1,
D sharp 1); in the chorus F down a fourth to C1, up a fifth to G, down a fourth to D1; the low E under the bare
pivot's first two bars, the middle's last four and the inside's last.

THE LEVELS: the master's lane (`DYN`, by bar; `QDYN` on every quiet point; `VDYN` in the verses; `PIVADJ` by bar)
ahead of the limiter, the bass's own lane (`BLEV`, `VBASS`, `PIVBASS`: ct-bass does not pass a note's gain), and
the file's loudness figure (`LOUD`, -10.35: at the album's -10 the loudness step raised every quiet passage against
loud sections that stand at the limiter).

125 BPM, a bar 4.2 s, 100 bars, 7:00. Env switches: C12T7_OUT, C12T7_CHECK=1, C12T7_PLAN=file, C12T7_GAINS,
C12T7_DYN (json), C12T7_MASTER, C12T7_RIGEQ, C12T7_WALLEQ (json), C12T7_TONEHALL, C12T7_QDYN, C12T7_VDYN,
C12T7_VBASS, C12T7_VKIT, C12T7_PIVADJ (json), C12T7_PIVBASS, C12T7_BLEV, C12T7_BSUB, C12T7_KICK, C12T7_LOWEQ,
C12T7_LOWC, C12T7_LOWD, C12T7_LOWCH, C12T7_LOWE, C12T7_KITTRIM, C12T7_LOUD, C12T7_DRUMSHELF, C12T7_OHSHELF,
C12T7_CYMTRIM, C12T7_SHELLTRIM, C12T7_ORG, C12T7_V. EARLIER BUILDS, byte for byte: C12T7_R=2 writes round 2's
second build, C12T7_R=1 round 1's third.
"""
import json, math, os, random

OUT = os.environ.get("C12T7_OUT", os.path.join(os.path.dirname(__file__), "..", "..", "..", "songs", "chirpers12-t7.yaml"))
R = int(os.environ.get("C12T7_R", "20"))                                # the round: 20 (the default) is v18 (2 Dec); 19 writes v17 (2 Dec); 18 writes v16 (2 Dec); 17 writes v15 (2 Dec); 16 writes v14 (1 Dec); 15 writes v13 (1 Dec); 14 writes v12 (1 Dec); 13 writes v11 (30 Nov); 12 writes v10 (30 Nov 01:51); 11 writes v9; 10 writes v8; 9 writes v7; 8 writes v6; 7 writes v5; 6 writes v4; 5 writes v3; 4 writes v2; 3 writes v1; 2 round 2's build 2; 1 round 1's build 3
BPM = 125.0
A4 = 442.99                  # the album's table: 440 x 2^(11.73/1200): half a comma over the opener
S16 = 0.25                   # a sixteenth, in beats
BAR = 8.75                   # 35 sixteenths
FIFTH = 1200 * math.log2(1.5) - 700      # a pure fifth over the tempered one: 1.955 cents
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
SEV = (0, 7, 14, 21, 28)                 # five sevens
FIV = (0, 5, 10, 15, 20, 25, 30)         # seven fives
# a pitch class's place in the stack of fifths from A sharp: up (F C G D A E: +1..+6) and down (D# G# C# F# B E: -1..-6)
PLACE = {10: 0, 5: 1, 0: 2, 7: 3, 2: 4, 9: 5, 3: -1, 8: -2, 1: -3, 6: -4, 11: -5}
LYDIAN = {10, 0, 2, 4, 5, 7, 9}
LOCRIAN = {10, 11, 1, 3, 4, 6, 8}
# v2: the upper plucked parts are written in Hz, each note at its place's pitch less the string's own sharpness (the pin's plucked strings sound over a written
# pitch by this part of a sample of their loop at 48 kHz: probed in Seven to Four); C12T7_STRING=0 writes names and bends as v1
_s = os.environ.get("C12T7_STRING", "0" if R >= 5 else ('{"lead": 0.43, "lead2": 0.43, "cl": 0.38, "cr": 0.37}' if R >= 4 else "0"))
TS = " synth.layers.0.tune_sounding=true" if (R >= 5 and os.environ.get("C12T7_TS", "1") == "1") else ""
HZ_TRACKS = ({"gl", "gr", "wl", "wr", "lead", "lead2", "cl", "cr"} | ({"org"} if R >= 6 else set())) if (R >= 5 and os.environ.get("C12T7_HZ", "1") == "1") else set()
V1GTR = os.environ.get("C12T7_V1GTR", "none" if R >= 5 else "stab")
V2GTR = os.environ.get("C12T7_V2GTR", "none" if R >= 5 else "stab")
PIV3 = os.environ.get("C12T7_PIV3", "drive" if R >= 5 else "")
V1SPARSE = R >= 5 and os.environ.get("C12T7_V1SPARSE", "1") == "1"
V4ROOM = R >= 6 and os.environ.get("C12T7_ROOM", "1") == "1"        # v4: Law 45 comb-free room 1.8s leadrev (cures chorus 3 bar 90 +4.97 dB hall spike)
V4CLIMAX = R >= 6 and os.environ.get("C12T7_V4CLIMAX", "1") == "1"  # v4: chorus 3 pure-octave sf-org + bars 5-8 7:5 Lydian lead2 counter-line + solo bars 5-8 cr tritone poles
V5ARCH = R >= 7 and os.environ.get("C12T7_V5ARCH", "1") == "1"      # v5: 4+4 breathing sf-org wedge solo arch + twin-lead bars 79-80 + distinct 7:5 riff2 bridge
V6AIR = R >= 8 and os.environ.get("C12T7_V6AIR", "1") == "1"        # v6: 6.5 kHz cymbal air bell + LP 16 kHz + mel/org 468/641 Hz trim + 50 Hz lowshelf
V6CRAFT = R >= 8 and os.environ.get("C12T7_V6CRAFT", "1") == "1"    # v6: staggered riff1 bars 9-10 + 7:5 Lydian glass sparkle in chorus 2 & 3
V7CLR = R >= 9 and os.environ.get("C12T7_V7CLR", "1") == "1"        # v7: gtrs 520/260/2800 + post-comp low 46/250/540 + 5.8 kHz cymbal air + drums/lead/cl/cr 540 Hz -> all 38 bands <= 3.8 dB & tighter F8
V7CRAFT = R >= 9 and os.environ.get("C12T7_V7CRAFT", "1") == "1"    # v7: verse2 bars 45-48 Locrian sf-org tritone pedal + toms75, chorus2 bars 57-60 Lydian sf-org bloom, middle bars 71-72 toms75
V8CLR = R >= 10 and os.environ.get("C12T7_V8CLR", "1") == "1"        # v8: 295/320/395 & 44 Hz lift + 245/470/640/877 Hz precision -> all 38 bands <= 2.9 dB
V8CRAFT = R >= 10 and os.environ.get("C12T7_V8CRAFT", "1") == "1"    # v8: end bars 93-94 dark-Locrian climax fanfare + verse 1 bars 17-20 -1.8 dB breath
V9CLR = R >= 11 and os.environ.get("C12T7_V9CLR", "1") == "1"        # v9: surgical sub 36/45 + midrange comb cleanup (preserving v8 top -6.2 & c1 raw)
V9CRAFT = R >= 11 and os.environ.get("C12T7_V9CRAFT", "1") == "1"    # v9: macro dynamic arc (level_range >= 11 dB), middle laps 1-4 sf-org twelve-row canon, riff1 bars 13-16 dark sf-org + toms75, pivot3 cr + sf-org
V10CLR = R >= 12 and os.environ.get("C12T7_V10CLR", "1") == "1"        # v10: gtrs 800 Hz F8 recovery (<=1.75) + Q=4.5-4.8 cl/cr/mel/org/hall/drums/low 182/250/342/468/641/877/1922 clarity -> all 38 bands <= 2.2 dB
V10CRAFT = R >= 12 and os.environ.get("C12T7_V10CRAFT", "1") == "1"    # v10: cathedral chorus 3a suspension (-11 dB) -> detonation, staggered chorus 2 walls, bare riff 1 launch, sparse verse 1a & solo-head breath, deeper pivot 2 & solo wedge, smooth middle crescendo, progressive 35/16 phrasing, seam alignment
V11CLR = R >= 13 and os.environ.get("C12T7_V11CLR", "1") == "1"        # v11: F8 guitar curve <=1.45 + 38 bands <=1.65 + top <=-5.55 + c1 raw centered
V11CRAFT = R >= 13 and os.environ.get("C12T7_V11CRAFT", "1") == "1"    # v11: deeper macro valleys (level_range >=14, quiet >=0.34) + density_cv >=0.38 + recurrence <=0.54 + seam handoff to t6 v14 & t8 v13
V12CLR = R >= 14 and os.environ.get("C12T7_V12CLR", "1") == "1"        # v12: F8 <=1.25 + all 38 bands <=1.15 + F7B headroom (sf-org & hall untouched)
V12CRAFT = R >= 14 and os.environ.get("C12T7_V12CRAFT", "1") == "1"    # v12: zero extra DYN splits; deeper bare chambers (inside bars 1-4, riff 2 bar 37, pivot 2 dark half, chorus 2a bright-Lydian 7:5 cl fifths + sf-org, middle laps 1-2 crystalline row, solo bars 73-74 bare wedge)
V13CLR = R >= 15 and os.environ.get("C12T7_V13CLR", "1") == "1"        # v13: gtrs F8 <= 1.00 + low/gtr balance + re-centred 38-band master polish <= 0.85 dB & top margin (sf-tone, sf-org, lead/lead2, leadrev, hall untouched)
V13CRAFT = R >= 15 and os.environ.get("C12T7_V13CRAFT", "1") == "1"    # v13: zero extra DYN splits; deeper 35/16 chambers (riff 1 bar 9, verse 2a bars 41-42, chug-free chorus 2a bars 53-54, middle bar 64, pivot 3 bright cr, chorus 3a bars 87-88 Lydian cl) & t6 v17 / t8 v16 seams
V14CLR = R >= 16 and os.environ.get("C12T7_V14CLR", "1") == "1"        # v14: gtrs F8 <= 0.72 + narrow-Q master EQ polish <= 0.55 dB on both seeds (sf-tone, sf-org, lead/lead2, leadrev, hall untouched)
V14CRAFT = R >= 16 and os.environ.get("C12T7_V14CRAFT", "1") == "1"    # v14: zero extra DYN splits; 2+2+2+2 verse 2b, 4-gear chorus 2, lap-7 ride+toms75 middle summit, 2+2 solo b, 2+2 chorus 3b detonation, t6/t8 v18 seams
V15CLR = R >= 17 and os.environ.get("C12T7_V15CLR", "1") == "1"        # v15: gtrs F8 <= 0.48 + master 38-band exact polish <= 0.36 dB on both seeds (chorus 1, sf-tone, sf-org, lead/lead2, leadrev, hall untouched)
V15CRAFT = R >= 17 and os.environ.get("C12T7_V15CRAFT", "1") == "1"    # v15: zero extra DYN splits; 7-stage middle row escalation, 35/16 16th gallop in riff/stroke/wedge, deeper 2+2 verse/chorus graduations, t6/t8 v19 seams
V16CLR = R >= 18 and os.environ.get("C12T7_V16CLR", "1") == "1"        # v16: gtrs F8 <= 0.38 + master 38-band exact polish <= 0.24 dB on both seeds (chorus 1, sf-tone, sf-org, lead/lead2, leadrev, hall untouched)
V16CRAFT = R >= 18 and os.environ.get("C12T7_V16CRAFT", "1") == "1"    # v16: zero extra DYN splits; 35/16 graduated pockets & FIV 16th hi-hat cross-accents, verse 2b octave-up cr shimmer, t6 v20 / t8 v20 seams
V17CLR = R >= 19 and os.environ.get("C12T7_V17CLR", "1") == "1"        # v17: preserve F8 0.34, c1 raw & sf-org 0.40 c; 41-band master EQ <= 0.20 dB on both seeds (preserving existing q)
V17CRAFT = R >= 19 and os.environ.get("C12T7_V17CRAFT", "1") == "1"    # v17: zero extra DYN splits; 35/16 (21+14, 7:5, dark-Locrian vs bright-Lydian) shimmers, beat-33 floor-tom pickups, bare c2a opening + t6 v21 / t8 v21 seams
V18CLR = R >= 20 and os.environ.get("C12T7_V18CLR", "1") == "1"        # v18: high-threshold fast master glue (-28dB/3.5/3ms/50ms/knee 3.0) eliminating -9.3 vs -9.2 warning + low 41.5 Hz (-15.4 dB) + 41-band master EQ <= 0.19 dB on both seeds (preserving F8 0.34, c1 raw, sf-org 0.40 c, all 41 q)
V18CRAFT = R >= 20 and os.environ.get("C12T7_V18CRAFT", "1") == "1"    # v18: zero extra DYN splits; 35/16 (21+14, 7:5, strict Locrian/Lydian) craft across riff1/v1/riff2/v2/c2/solo/c3b/end + bar-4 snare displacement + t6/t8 v22 seams
STRINGS = json.loads(_s) if _s.strip().startswith("{") else ({k: float(_s) for k in ("lead", "lead2", "cl", "cr")} if float(_s) else {})
T = {}
SECT = {}
NOTES = []                   # every pitched note: (track, at, len, [midi], cents, side, place or None, section)
STAIRS = []                  # each pivot's climb: (bar, [(beat, beats, cents)])
TONE = []                    # the tone's notes: (beat, beats, pitch class, cents)
RND = {g: random.Random(f"c12t7-{g}") for g in ("gl", "gr", "wl", "wr")}
PM = 0.6
V = int(os.environ.get("C12T7_V", "2"))                                 # 1: build 1 (the riff under the solo; the kit's shelf at 9 kHz, +2 dB)
QDYN = float(os.environ.get("C12T7_QDYN", "-7.5" if V5ARCH else ("-3.5" if R < 2 else "-6")))                       # dB added to every quiet passage's point on the master's lane (build 1: 0; build 2: -2)
DRUMSHELF = os.environ.get("C12T7_DRUMSHELF", "highshelf cutoff=7000 gain=5dB")   # the kit's bus (build 1: highshelf cutoff=9000 gain=2dB)
ORG = os.environ.get("C12T7_ORG", "0") == "1"                           # a Hammond under the choruses' chords: benched for the top, gives none there (29 dB under the kit at 9 kHz); off
OHSHELF = os.environ.get("C12T7_OHSHELF", "highshelf cutoff=7000 gain=7dB")       # the overheads' bus, where the cymbals' room is (build 1: none)
CYMTRIM = float(os.environ.get("C12T7_CYMTRIM", "-0.3"))                # dB on the cymbals', hat's and ride's faders (build 1: 0)
SHELLTRIM = float(os.environ.get("C12T7_SHELLTRIM", "-1.6"))            # dB on the kick's, snare's and toms' faders (build 1: 0)
BSUB = os.environ.get("C12T7_BSUB", "-18" if R >= 2 else "-12")                              # the sine under the bass's string, dB (builds 1 and 2: -18, as the album's other songs of mine)
VDYN = [float(x) for x in os.environ.get("C12T7_VDYN", "-8.2,-8.5" if V17CRAFT else "-7.0,-8.5" if V5ARCH else "-5.9,-7.4").split(",")]     # round 2: the master's lane in a verse (verse 1 and verse 2's first half; verse 2's second half), dB
VBASS = [float(x) for x in os.environ.get("C12T7_VBASS", "-4,-2").split(",")]  # round 2: the bass's own lane there (by its parts a verse read 0.6 dB under the riff: the bass held its level)
VKIT = float(os.environ.get("C12T7_VKIT", "0.8"))                              # round 2: the verse's kit, of the written strokes
R3 = R                                                                         # 3: round 3's three numbers (the kit's faders, the loudness figure, four bars' lanes)
PIVADJ = json.loads(os.environ.get("C12T7_PIVADJ", '{"48": 1.2, "49": 1.0, "50": 2.1, "51": 1.5, "80": -0.1, "81": -0.3, "82": -0.4, "83": 0.1}' if R3 < 3 else '{"4": 0.4, "5": 0.4, "6": 0.3, "7": 0.3, "48": 1.2, "49": 1.0, "50": 2.1, "51": 2.1, "80": -0.1, "81": -0.3, "82": -0.4, "83": 0.5}'))                      # round 2: dB added to the master's lane in a bar (the second and third pivots are new settings; each bar is held at its meant level)
PIVBASS = float(os.environ.get("C12T7_PIVBASS", "-6"))                         # the bass's lane under the bare pivot's low E
BLEV = float(os.environ.get("C12T7_BLEV", "-5"))   # the bass TRACK's level where it holds one note under a quiet passage, dB (a lane: ct-bass does not pass a note's own gain, benched)
PIVLEV = 3.0                 # the tone in the pivots, dB over its level elsewhere: it leads there
NOW = ["-"]


def nm(n):
    return f"{NAMES[n % 12]}{n // 12 - 1}"


def place(p, side):
    return (6 if side == "b" else -6) if p % 12 == 4 else PLACE[p % 12]


def note(track, at, ln, midi, vel, side, cents=None, gain=None, **expr):
    """a note or a chord (`midi`: a number or a list) at the cents of its lowest pitch's place in the stack; `side`: 'd' (the six
    fifths below: E is the lower one) or 'b' (the six above: E is the upper one); `cents` given: as written (the pivot's climb)"""
    ms = sorted(midi) if isinstance(midi, (list, tuple)) else [midi]
    k = place(ms[0], side) if cents is None else None
    c = FIFTH * k if cents is None else cents
    if track in STRINGS or track in HZ_TRACKS:               # v2: pre-distorted Hz; v3 (R>=5): exact stack-place Hz (0 sample hack) + tune_sounding on all 8 plucked parts
        for x in ms:
            cx = FIFTH * place(x, side) if cents is None else cents
            f = A4 * 2 ** ((x - 69) / 12) * 2 ** (cx / 1200)
            if track in STRINGS: f = f / (1 + STRINGS[track] * f / 48000.0)
            n = {"at": round(at, 5), "len": round(ln, 5), "pitch": f"{f:.4f}".rstrip("0").rstrip(".") + "hz", "vel": round(min(1.0, max(0.05, vel)), 3)}
            if gain is not None: n["gain"] = f"{gain:.1f}dB"
            if expr: n["expr"] = dict(expr)
            T.setdefault(track, []).append(n)
        NOTES.append((track, round(at, 5), round(ln, 5), ms, c, side, k, NOW[0]))
        return
    n = {"at": round(at, 5), "len": round(ln, 5), "pitch": ",".join(nm(x) for x in ms), "vel": round(min(1.0, max(0.05, vel)), 3), "bend": round(c / 100, 5)}
    if gain is not None: n["gain"] = f"{gain:.1f}dB"
    if expr: n["expr"] = expr
    T.setdefault(track, []).append(n)
    NOTES.append((track, round(at, 5), round(ln, 5), ms, c, side, k, NOW[0]))


def drum(track, piece, at, vel):
    T.setdefault(track, []).append({"at": round(at, 5), "pitch": piece, "vel": round(min(1.0, max(0.05, vel)), 3)})


def bar(b):
    return b * BAR


# ---- THE TONE: one pitch class in every octave under one bell of levels (centre E4, so A sharp and E are both even about it) ----
BELL_C, BELL_S = 64, 11.0


def bell(p):
    return -8.686 * (p - BELL_C) ** 2 / (2 * BELL_S ** 2)


def tone(at, ln, pc, side, lev=0.0, cents=None):
    c = (FIFTH * place(pc, side)) if cents is None else cents
    for p in range(22, 107):
        if p % 12 == pc and bell(p) > -33:
            note("tone", at, ln, p, 0.8, side, cents=cents, gain=bell(p) + lev)
    TONE.append((round(at, 5), round(ln, 5), pc, c))


def updown(b, n, side, lev=0.0, first=10):
    """the tone on the sevens: A sharp, E, A sharp, E ... (up or down?)"""
    pcs = (first, 4 if first == 10 else 10)
    for i in range(n * 5):
        tone(bar(b) + i * 7 * S16, 7 * S16 * 0.9, pcs[i % 2], side, lev)


# ---- THE RIFF: TWELVE's first seven, up a fifth and down a fourth, five sixteenths each; and back ----
SEVEN = [40, 47, 42, 49, 44, 51, 46]     # E2 B2 F#2 C#3 G#2 D#3 A#2: the album's roots so far, in their order
LOWD = os.environ.get("C12T7_LOWD", "1" if R >= 2 else "0") == "1"     # the bass's D sharp an octave down (D sharp 1, 39.2 Hz: a written note inside the scorer's band at 38 Hz)
LOWC = os.environ.get("C12T7_LOWC", "1" if R >= 2 else "0") == "1"                         # the bass's C sharp an octave down too (C sharp 1, 34.6 Hz)
LOWCH = os.environ.get("C12T7_LOWCH", "CD" if R >= 2 else "")
LOWE = os.environ.get("C12T7_LOWE", "1" if R >= 2 else "0") == "1"      # round 2, build 2: the bass's low E where the 38 Hz band stood empty: under the bare pivot's first two bars, the middle's last four, the inside's last                      # in the chorus the bass's C and D an octave down (C1 32.7, D1 36.7 Hz): F down a fourth to C, up a fifth to G, down a fourth to D
BASS7 = [28, 35, 30, 25 if LOWC else 37, 32, 27 if LOWD else 39, 34]     # the same, an octave under
TWELVE = [52, 59, 54, 61, 56, 63, 58, 65, 60, 67, 62, 69]    # the whole row, an octave up (the middle's clean guitar)
ROWB = [x - 24 for x in TWELVE]                              # v2: the row two octaves under it (the middle's bass; the guitars an octave over that)


def riff(b, n, vel=0.8, bass=True, back=True, gtr="all", clean=False, first=0, gallop=False):
    """seven fives: each a chord of a fifth for three sixteenths and two muted strokes; the root's own stroke is A sharp in
    octaves on the left and its tritone, the lower E, on the right. `gtr`: "all"; "stab" (the root's stroke alone); "pm" (every
    stroke muted but the root's). `clean`: the clean guitar walks the stack in pairs (each five a note and the fifth over it;
    the root and its tritone), so each five's second note is the next five's first."""
    for i in range(first, first + n):
        order = list(range(7)) if (i % 2 == 0 or not back) else list(range(6, -1, -1))
        for f, k in enumerate(order):
            t = bar(b + i) + f * 5 * S16
            for g in ("gl", "gr"):
                if gtr == "none": continue
                j = RND[g].gauss(0, 0.003) if g != "gl" else 0.0
                v = vel * (1 + RND[g].uniform(-0.04, 0.04))
                if k == 6: ch, low = ([34, 46], 34) if g == "gl" else ([40, 52], 40)
                else: ch, low = [SEVEN[k], SEVEN[k] + 7], SEVEN[k]
                if gtr == "all" or (gtr == "stab" and k == 6) or (gtr == "pm" and k == 6):
                    note(g, t + j, (2 if gallop else 3) * S16 * 0.97, ch, v, "d")
                    for m in ((2, 3, 4) if gallop else (3, 4)): note(g, t + m * S16 + j, S16 * 0.88, low, v * (0.80 if m == 2 else 0.76), "d", pm=PM)
                elif gtr == "pm":
                    for m in ((0, 1, 2, 3, 4) if gallop else (0, 2, 3, 4)): note(g, t + m * S16 + j, S16 * 0.88, low, v * (0.8 if m == 0 else 0.7), "d", pm=PM)
            if bass: note("bass", t, 5 * S16 * 0.93, BASS7[k], vel * 0.95, "d")
            if clean:
                r = 58 if k == 6 else SEVEN[k] + 12
                note("cl", t, 3 * S16 * 0.95, r, 0.6, "d"); note("cl", t + 3 * S16, 2 * S16 * 0.95, r + (6 if k == 6 else 7), 0.5, "d")


def groove_v(b, n, vel=1.0, sparse_head=False):
    """the verse's kit: the hat 2+2+1+2 in each seven, the kick on the first, third and fifth seven, a ghost stroke on the second and fourth"""
    for i in range(n):
        t = bar(b + i)
        if sparse_head and V10CRAFT and i < 4:
            drum("ride", "rb", t, 0.46 * vel)
            if not (V16CRAFT and i < 2): drum("ride", "rd", t + 14 * S16, 0.32 * vel)
            drum("kick", "k", t, 0.70 * vel); drum("kick", "k", t + 28 * S16, 0.56 * vel)
        else:
            for k_, s in enumerate(SEV):
                for e, a in ((0, 0.58), (2, 0.36), (4, 0.42), (5, 0.32)):
                    if V10CRAFT and i % 2 == 1 and k_ in (2, 4) and e == 0: drum("ride", "rb", t + (s + e) * S16, 0.44 * vel)
                    else: drum("hat", "h", t + (s + e) * S16, a * vel)
            for s in (0, 14, 28): drum("kick", "k", t + s * S16, (0.8 if s == 0 else 0.7) * vel)
            for s in (7, 21): drum("snare", "g", t + s * S16, 0.6 * vel)


def groove_d(b, n, vel=1.0, crash=True, ride=False):
    """the dark count: five sevens. The hat (or ride) 2+2+3 in each; kick on the first, third and fifth, snare on the second and fourth"""
    for i in range(n):
        t = bar(b + i)
        if crash and i % 4 == 0: drum("cym", "c", t, 0.85 * vel)
        for s in SEV:
            for e, a in ((0, 0.64), (2, 0.4), (4, 0.46)) + (((5, 0.36),) if V >= 2 else ()):
                if ride: drum("ride", "rb" if e == 0 else "rd", t + (s + e) * S16, (a - 0.08) * vel)
                else: drum("hat", "h", t + (s + e) * S16, a * vel)
        for s in (0, 14, 28): drum("kick", "k", t + s * S16, (0.94 if s == 0 else 0.84) * vel)
        drum("kick", "k", t + 32 * S16, 0.7 * vel)
        for s in ((7, 20) if (V18CRAFT and i % 4 == 3) else (7, 21)): drum("snare", "s", t + s * S16, 0.92 * vel)
        drum("snare", "g", t + 26 * S16, 0.38 * vel)
        if V10CRAFT and i % 2 == 1 and not ride:
            drum("ride", "rb", t + 14 * S16, 0.52 * vel); drum("toms", "t2", t + 30 * S16, 0.54 * vel); drum("toms", "ft", t + 33 * S16, 0.58 * vel)


def groove_b(b, n, vel=1.0, roll=False, prog=False):
    """the bright count: seven fives. The crash-ride on each; kick, snare, kick, snare, kick, snare, kick"""
    for i in range(n):
        t = bar(b + i)
        if i % 4 == 0: drum("cym", "c", t, 0.95 * vel)
        for k, f in enumerate(FIV):
            if prog and V10CRAFT and i % 2 == 1:
                drum("ride", "rb" if k % 2 == 0 else "rd", t + f * S16, (0.64 if k == 0 else 0.50) * vel)
                if V >= 2: drum("ride", "rd", t + (f + 3) * S16, 0.38 * vel)
            else:
                drum("cym", "x", t + f * S16, (0.7 if k == 0 else 0.55) * vel)
                if V >= 2: drum("cym", "x", t + (f + 3) * S16, 0.42 * vel)                   # each five is 3+2: long, short
            if k % 2 == 0: drum("kick", "k", t + f * S16, (0.95 if k == 0 else 0.85) * vel)
            else: drum("snare", "s", t + ((f - 1) if (V18CRAFT and prog and i % 4 == 3 and k == 5) else f) * S16, 0.95 * vel)
        if prog and V10CRAFT and i % 2 == 1:
            drum("toms", "t1", t + 31 * S16, 0.58 * vel); drum("toms", "t2", t + 32 * S16, 0.60 * vel); drum("toms", "ft", t + 34 * S16, 0.64 * vel)
        if roll:
            for e in range(35):
                if e not in FIV: drum("kick", "k", t + e * S16, 0.56 * vel)


def fill(b, vel=0.85, long=False):
    """sixteenths down the toms over the bar's last five (or the last seven and the five before... the last ten)"""
    seq = (["s", "s", "t1", "s", "t1"] if long else []) + ["t1", "t2", "t3", "ft", "ft2"]
    t = bar(b) + (35 - len(seq)) * S16
    for i, p in enumerate(seq): drum("snare" if p == "s" else "toms", p, t + i * S16, vel * (0.75 + 0.25 * i / len(seq)))


def toms75(b, n, vel=0.6):
    """seven against five on two drums a tritone apart: the low one (A sharp) five sevens, the high one (E) seven fives"""
    for i in range(n):
        t = bar(b + i)
        for s in SEV: drum("toms", "ft", t + s * S16, (0.9 if s == 0 else 0.8) * vel)
        for f in FIV[1:]: drum("toms", "t3", t + f * S16, 0.66 * vel)


# ---- THE CHORUS: A sharp for a bar; then F C G D A, a seven each: each chord's fifth is the next chord's root ----
CH = {"A#": (46, 34), "F": (41, 29), "C": (48, 24 if LOWCH == "CD" else 36), "G": (43, 31), "D": (50, 26 if LOWCH in ("CD", "D") else 38), "A": (45, 33)}     # (the walls' root, the bass's)
UP5 = ["F", "C", "G", "D", "A"]


def stroke(b, s, name, vel, chug=True, org=False, walls=True, gallop=False):
    """a chord on seven s of bar b: the walls hold it, the guitars strike it and mute three, the bass has the root.
    The A chord has no fifth: its fifth is the upper E, and the tune has it."""
    t = bar(b) + s * 7 * S16; r, br = CH[name]
    wch = [r, r + 12] if name == "A" else [r, r + 7, r + 12]
    gch = [r, r + 12] if name == "A" else [r, r + 7]
    if walls:
        for w in ("wl", "wr"): note(w, t + RND[w].gauss(0, 0.003), 7 * S16 * 0.985, wch, vel * (1 + RND[w].uniform(-0.03, 0.03)), "b")
    if chug:
        for g in ("gl", "gr"):
            j = RND[g].gauss(0, 0.003) if g != "gl" else 0.0
            note(g, t + j, (3 if gallop else 4) * S16 * 0.96, gch, vel * 0.95, "b")
            for m in ((3, 4, 5, 6) if gallop else (4, 5, 6)): note(g, t + m * S16 + j, S16 * 0.88, r, vel * (0.76 if m == 3 else 0.7), "b", pm=PM)
    note("bass", t, 7 * S16 * 0.93, br, 0.9 * vel, "b")
    if ORG or org: note("org", t, 7 * S16 * 0.99, [r + 12, r + 24] if name == "A" else [r + 12, r + 19, r + 24], 0.6 * vel, "b")


def chords(b, n, vel=0.86, roll=False, org=False, chug=True, walls=True, drums=True, cprog=False, breath=False, gallop=False):
    for i in range(n):
        for s in range(5):
            open_h = breath and (i % 2 == 0) and (s >= 3)
            stroke(b + i, s, "A#" if i % 2 == 0 else UP5[s], vel, chug=chug and not open_h, org=org, walls=walls and not open_h, gallop=gallop)
    if drums: groove_b(b, n, roll=roll, prog=cprog)


# the chorus's tune (this song's own): (MIDI, sixteenths). Bars 1 and 3 in seven (fives); bars 2 and 4 on the chords' sevens.
T1 = [(70, 10), (76, 5), (77, 10), (74, 5), (72, 5)]                     # A#  E F  D C: the root, its tritone, and up a semitone
T2 = [(72, 7), (79, 7), (74, 7), (81, 7), (76, 7)]                       # C G D A E: each chord's fifth: up a fifth and down a fourth
T3 = [(70, 10), (76, 5), (77, 10), (79, 5), (81, 5)]                     # A#  E F  G A
T4 = [(81, 14), (79, 7), (77, 7), (76, 7)]                               # A  G F E: and the upper E is left hanging
TUNE = [T1, T2, T3, T4]
LYD = [70, 72, 74, 76, 77, 79, 81, 82, 84, 86, 88, 89, 91, 93, 94]


def third(p):
    return LYD[LYD.index(p) + 2]


C3_COUNTER = [[(77, 5), (84, 5), (79, 5), (86, 5), (81, 5), (88, 5), (86, 5)],
              [(81, 5), (79, 5), (77, 5), (74, 5), (77, 5), (79, 5), (81, 5)],
              [(77, 5), (84, 5), (79, 5), (86, 5), (81, 5), (88, 5), (89, 5)],
              [(88, 10), (86, 5), (84, 5), (81, 5), (79, 5), (76, 5)]]


def melody(b, vel=0.86, second=False, up=0, counter=False, skip=0):
    for i, ph in enumerate(TUNE):
        if i < skip: continue
        t = bar(b + i); assert sum(d for _, d in ph) == 35
        for p, d in ph:
            note("lead", t, d * S16 * 0.97, p + up, vel, "b")
            note("mel", t, d * S16 * 0.97, p - 12, 0.5, "b")
            if second and not counter: note("lead2", t, d * S16 * 0.97, third(p), vel * 0.9, "b")
            t += d * S16
        if second and counter:
            tc = bar(b + i)
            for pc, dc in C3_COUNTER[i]: note("lead2", tc, dc * S16 * 0.95, pc, vel * 0.88, "b"); tc += dc * S16


# the verse's tune: the dark five (B C# D# F# G#) with the root and the lower E, counted in five
V1 = [(80, 14), (78, 7), (75, 14)]                                       # G#  F# D#
V2 = [(73, 7), (75, 7), (78, 14), (76, 7)]                               # C# D# F#  E
V3 = [(80, 14), (83, 7), (80, 7), (78, 7)]                               # G#  B G# F#
V4 = [(75, 14), (73, 7), (70, 14)]                                       # D#  C# A#
VTUNE = [V1, V2, V3, V4]


def verse(b, second=False):
    if R < 2: riff(b, 8, vel=0.8); groove_d(b, 8)
    elif not second:
        if V1SPARSE:
            if V12CRAFT: riff(b + 2, 2, vel=0.8, bass=False, gtr=V1GTR, clean=True, first=2)
            else: riff(b, 4, vel=0.8, bass=False, gtr=V1GTR, clean=True)
            for i in range(4):
                note("bass", bar(b + i), BAR * 0.99, 28 if i % 2 else 34, 0.55, "d")
                if V14CRAFT and i < 2: note("org", bar(b + i), BAR * 0.985, [47, 59] if i % 2 else [46, 58], 0.23, "d")
            riff(b, 4, vel=0.8, gtr=V1GTR, clean=True, first=4)
            groove_v(b + 2, 6, vel=VKIT, sparse_head=True) if V12CRAFT else groove_v(b, 8, vel=VKIT, sparse_head=True)
        else:
            riff(b, 8, vel=0.8, gtr=V1GTR, clean=True); groove_v(b, 8, vel=VKIT); drum("cym", "c", bar(b), 0.6)
    else:                                                                    # verse 2 grows: its second half has the riff muted under it and the kit whole
        if V11CRAFT:
            (riff(b, 2, vel=0.8, gtr="none", clean=False), riff(b, 2, vel=0.8, gtr="none", clean=True, first=2)) if V16CRAFT else riff(b, 4, vel=0.8, gtr="none", clean=True); drum("cym", "c", bar(b), 0.56); (toms75(b + 3, 1, vel=0.36) if V18CRAFT else toms75(b + 2, 2, vel=0.36) if V13CRAFT else toms75(b, 4, vel=0.36))
            for _i in range(4):
                note("org", bar(b + _i), BAR * 0.98, [46, 58] if _i % 2 == 0 else [52, 64], 0.34, "d")
                for _s in SEV:
                    if not (V16CRAFT and _i < 2 and _s > 0): drum("ride", "rb" if _s == 0 else "rd", bar(b + _i) + _s * S16, 0.44 if _s == 0 else 0.28)
                drum("kick", "k", bar(b + _i), 0.58)
        else:
            riff(b, 4, vel=0.8, gtr=V2GTR, clean=True); groove_v(b, 4, vel=VKIT); drum("cym", "c", bar(b), 0.6)
        if V11CRAFT:
            riff(b, 4, vel=0.66, gtr="none", clean=True, first=4); (toms75(b + 6, 2, vel=0.44) if V15CRAFT else toms75(b + 4, 4, vel=0.44))
            for _i in range(4):
                for _s in SEV:
                    drum("ride", "rb" if _s == 0 else "rd", bar(b + 4 + _i) + _s * S16, 0.46 if _s == 0 else 0.30)
                    if not (V15CRAFT and _i < 2 and _s > 0): drum("kick", "k", bar(b + 4 + _i) + _s * S16, 0.62 if _s == 0 else 0.46)
        else:
            riff(b, 4, vel=0.74, gtr="pm", clean=True, first=4); groove_d(b + 4, 4, vel=0.9)
    for k in range(2):
        for i, ph in enumerate(VTUNE):
            t = bar(b + 4 * k + i); assert sum(d for _, d in ph) == 35
            for p, d in ph:
                note("lead", t, d * S16 * 0.97, p, 0.8 + 0.04 * k, "d")
                if second: note("mel", t, d * S16 * 0.97, p - 12, 0.5, "d")
                t += d * S16
    if second:                                                               # the glass guitar has the tone's two notes, on the sevens
        for i in (range(10, 8 * 5) if V15CRAFT else range(8 * 5)): note("cr", bar(b) + i * 7 * S16, 7 * S16 * 0.9, ((82, 88) if (V16CRAFT and i >= 30) else (70, 76))[i % 2], 0.5, "d")
        if V7CRAFT:
            toms75(b + (6 if V14CRAFT else 4), 2 if V14CRAFT else 4, vel=0.40)
            for i in range(4 * 5): note("org", bar(b + 4) + i * 7 * S16, 7 * S16 * 0.96, [52, 64] if i % 2 else [58, 70], 0.36, "d")
    if V17CRAFT and not second:
        note("cr", bar(b + 2) + 21 * S16, 14 * S16 * 0.94, [70, 75], 0.38, "d"); note("cr", bar(b + 3) + 21 * S16, 14 * S16 * 0.94, [75, 80], 0.38, "d")
        note("cl", bar(b + 6) + 21 * S16, 14 * S16 * 0.94, [73, 78], 0.40, "d"); note("cr", bar(b + 7) + 21 * S16, 14 * S16 * 0.94, [75, 82], 0.40, "d")
        for _f in FIV: drum("hat", "h", bar(b + 7) + (_f + 2) * S16, 0.42)
    if V18CRAFT and not second:
        note("cr", bar(b + 4) + 21 * S16, 14 * S16 * 0.94, [73, 78], 0.38, "d"); note("cr", bar(b + 5) + 21 * S16, 14 * S16 * 0.94, [75, 80], 0.38, "d")
        for _f in FIV: drum("hat", "h", bar(b + 6) + (_f + 2) * S16, 0.42)
    if V17CRAFT and second:
        note("cl", bar(b + 6) + 21 * S16, 14 * S16 * 0.94, [70, 75], 0.40, "d"); note("cl", bar(b + 7) + 21 * S16, 14 * S16 * 0.94, [73, 80], 0.40, "d")
        for _ib2 in (6, 7):
            for _f in FIV: drum("hat", "h", bar(b + _ib2) + (_f + 2) * S16, 0.42)
    if V18CRAFT and second:
        note("cl", bar(b + 4) + 21 * S16, 14 * S16 * 0.94, [71, 78], 0.38, "d"); note("cl", bar(b + 5) + 21 * S16, 14 * S16 * 0.94, [73, 80], 0.38, "d")
    (drum("toms", "ft2", bar(b + 3) + 33 * S16, 0.72) if (V17CRAFT and second) else fill(b + 3)); fill(b + 7, long=True)


def pivot(b, vel=0.7, build=False, kind=1):
    """four bars: the lower E over B, held; then the E climbs to the upper one in thirteen steps of a fifth's excess, a step a
    five, over A: the album's thirteen reference pitches on one note. The fourteenth five holds the upper E.
    Round 2: three settings. kind 1 as round 1's. kind 2 BARE: no bass and no drums but a ride's bell on the sevens; the clean
    guitar has the root on the sevens under the tone's fives. kind 3 PUSHED: the bass and the kick strike the sevens."""
    bare, push = R >= 2 and kind == 2, R >= 2 and kind == 3
    for i in range(4):
        low, root, sd = ((28, 47, "d") if i < 2 else (33, 45, "b"))
        if bare:
            if V11CRAFT:
                if not V12CRAFT or i >= 2:
                    note("mel", bar(b + i), BAR * 0.985, [root - 12, root], 0.52, sd)
                    if not V13CRAFT or i >= 3: toms75(b + i, 1, vel=0.34)
            for k, s_ in enumerate(SEV):
                if not ((V13CRAFT and i < 2) or (V12CRAFT and i == 0) or (V15CRAFT and i == 2 and k > 0)): note("cl", bar(b + i) + s_ * S16, 7 * S16 * 0.9, root, 0.5 + (0.1 if k == 0 else 0), sd, gain=6.0)
                if not (V12CRAFT and (i < 3 if V15CRAFT else i < 2) and k > 0): drum("ride", "rb", bar(b + i) + s_ * S16, 0.34 if k else 0.44)
        elif push:
            if V11CRAFT and i >= 2:
                if i == 2: drum("cym", "c", bar(b + i), 0.78)
                toms75(b + i, 1, vel=0.52)
                for _f in FIV: drum("snare", "s", bar(b + i) + _f * S16, 0.56 + 0.10 * (i - 2))
            for k, s_ in enumerate(SEV):
                note("bass", bar(b + i) + s_ * S16, 7 * S16 * 0.93, low, 0.45 * vel / 0.7, sd); drum("kick", "k", bar(b + i) + s_ * S16, 0.5 + 0.1 * i + (0.08 if k == 0 else 0))
                if PIV3 in ("chug", "drive") and (not V11CRAFT or i >= 2):
                    gp = 40 if i < 2 else 45
                    for g in ("gl", "gr"):
                        j = RND[g].gauss(0, 0.003) if g != "gl" else 0.0
                        for m in (0, 2, 4): note(g, bar(b + i) + (s_ + m) * S16 + j, S16 * 0.88, gp, (0.64 + 0.08 * i) * (1.0 if m == 0 else 0.84), sd, pm=PM)
            if PIV3 == "drive":
                wc = [40, 47, 52] if i < 2 else [45, 57]
                for w in ("wl", "wr"): note(w, bar(b + i), BAR * 0.96, wc, 0.52 + 0.09 * i, sd)
                if V9CRAFT:
                    cp = 71 if i < 2 else 69
                    if not (V13CRAFT and i < 2):
                        for k_, s_ in enumerate(SEV): note("cr", bar(b + i) + s_ * S16, 7 * S16 * 0.90, cp, 0.44 + 0.04 * i + (0.06 if k_ == 0 else 0), sd)
                    note("org", bar(b + i), BAR * 0.97, [59, 66] if i < 2 else [57, 69], 0.46 + 0.04 * i, sd)
            if PIV3 == "org":
                op = [47, 54] if i < 2 else [45, 57]
                for x in op: note("org", bar(b + i), BAR * 0.98, x, 0.72 + 0.05 * i, sd)
    drive = push and PIV3 == "drive"
    for i in range(2):
        if not (bare or push) or (bare and LOWE): note("bass", bar(b + i), BAR * 0.99, 35 if (V12CRAFT and i == 1) else 28, 0.45 * vel / 0.7, "d")
        if not drive: note("mel", bar(b + i), BAR * 0.99, 59, 0.5, "d", gain=6.0)
        for f in range(7): tone(bar(b + i) + f * 5 * S16, 5 * S16 * 0.9, 4, "d", lev=PIVLEV)
    seq = []
    for i in range(2, 4):
        if not (bare or push): note("bass", bar(b + i), BAR * 0.99, 33, 0.45 * vel / 0.7, "b")
        elif V12CRAFT and bare: note("bass", bar(b + i), BAR * 0.99, 33, 0.34, "b")
        if not drive: note("mel", bar(b + i), BAR * 0.99, 57, 0.5, "b", gain=6.0)
        for f in range(7):
            k = min((i - 2) * 7 + f, 12) - 6; t = bar(b + i) + f * 5 * S16
            tone(t, 5 * S16 * 0.9, 4, "b", lev=PIVLEV, cents=FIFTH * k); seq.append((round(t, 5), 5 * S16 * 0.9, FIFTH * k))
    STAIRS.append((b + 2, seq))
    if not bare:
        if not drive and not V15CRAFT: toms75(b, 4, vel=0.35 * vel / 0.7)
        elif V9CRAFT: (toms75(b + 2, 2, vel=0.52) if V15CRAFT else toms75(b, 4, vel=0.52))
        for i in range(3 if (V15CRAFT and not drive) else 2, 4):
            for k, f in enumerate(FIV): drum("snare", "s" if k % 2 == 0 else "g", bar(b + i) + f * S16, (0.4 + 0.05 * k + 0.12 * (i - 2)) * (1.15 if build else 1.0))
    drum("cym", "c", bar(b), 0.6)
    fill(b + 3, long=drive or not V15CRAFT)


SOLO = [[(82, 10), (80, 4), (78, 3), (80, 4), (82, 7), (85, 7)],
        [(87, 7), (85, 3), (83, 4), (82, 7), (78, 7), (76, 7)],
        [(75, 2), (76, 2), (78, 3), (80, 2), (82, 2), (83, 3), (85, 7), (87, 7), (88, 7)],
        [(90, 10), (88, 4), (87, 3), (85, 4), (83, 7), (82, 7)],
        [(70, 1), (71, 1), (73, 1), (75, 1), (76, 1), (78, 1), (80, 1), (82, 1), (83, 1), (85, 1), (87, 1), (88, 1), (90, 1), (92, 1), (94, 14), (92, 7)],
        [(90, 3), (88, 2), (87, 2), (85, 3), (83, 2), (82, 2), (80, 7), (78, 7), (76, 7)],
        [(76, 2), (78, 2), (80, 3), (82, 2), (83, 2), (85, 3), (87, 2), (88, 2), (90, 3), (92, 14)],
        [(94, 14), (92, 7), (88, 7), (82, 7)]]


def wedge(b, n, vel=0.84, gallop=False):
    """THE WEDGE (the band's own up-or-down): on the sevens, A sharp and E by turns: the guitars go UP a half octave to E, the bass DOWN one"""
    for i in range(n * 5):
        t = bar(b) + i * 7 * S16; e = i % 2 == 1
        for g in ("gl", "gr"):
            j = RND[g].gauss(0, 0.003) if g != "gl" else 0.0
            v = vel * (1 + RND[g].uniform(-0.04, 0.04)); ch = [40, 52] if e else [34, 46]
            note(g, t + j, (3 if gallop else 4) * S16 * 0.96, ch, v, "d")
            for m in ((3, 4, 5, 6) if gallop else (4, 5, 6)): note(g, t + m * S16 + j, S16 * 0.88, ch[0], v * (0.76 if m == 3 else 0.72), "d", pm=PM)
        note("bass", t, 7 * S16 * 0.93, 28 if e else 34, vel * 0.95, "d")


def groove_w(b, n, vel=1.0):
    """under the wedge: kick and snare on the five sevens, the ride's bell on the seven fives"""
    for i in range(n):
        t = bar(b + i)
        if i % 4 == 0: drum("cym", "c", t, 0.85 * vel)
        for f in FIV: drum("ride", "rb", t + f * S16, (0.6 if f == 0 else 0.5) * vel); drum("ride", "rd", t + (f + 3) * S16, 0.4 * vel)
        for s in (0, 14, 28): drum("kick", "k", t + s * S16, (0.94 if s == 0 else 0.84) * vel)
        drum("kick", "k", t + 32 * S16, 0.7 * vel)
        for s in (7, 21): drum("snare", "s", t + s * S16, 0.92 * vel)


SOLO2 = [[(71, 2), (73, 2), (75, 3), (76, 2), (78, 2), (80, 3), (82, 2), (83, 2), (85, 3), (87, 14)],
         [(87, 14), (85, 7), (83, 7), (76, 7)]]


def solo(b):
    if V5ARCH:
        # bars 1-4 (bars 73-76): bare up-or-down wedge on pure-octave sf-org (up A#3->E4) vs bass (down A#1->E1) + toms75 + sparse ride/kick
        drum("cym", "c", bar(b), 0.65)
        for i in range(4 * 5):
            t = bar(b) + i * 7 * S16; e = i % 2 == 1
            note("org", t, 7 * S16 * 0.98, [64, 76] if e else [58, 70], 0.66, "d")
            note("bass", t, 7 * S16 * 0.96, 28 if e else 34, 0.78, "d")
        None if V15CRAFT else (toms75(b + 3, 1, vel=0.40) if V13CRAFT else (toms75(b + 2, 2, vel=0.40) if V10CRAFT else toms75(b, 4, vel=0.38)))
        for i in range(4):
            if (V13CRAFT and i < 3) or (V12CRAFT and i < 2): continue
            t = bar(b + i); drum("kick", "k", t, 0.60)
            for f in (0, 20): drum("ride", "rb" if f == 0 else "rd", t + f * S16, 0.44 if f == 0 else 0.30)
        wedge(b + 4, 4, gallop=V15CRAFT); groove_w(b + 4, 4)
        for i, ph in enumerate(SOLO2):
            t = bar(b + 6 + i); assert sum(d for _, d in ph) == 35
            for p, d in ph: note("lead2", t, d * S16 * 0.96, p, 0.80, "d"); t += d * S16
    elif V < 2: riff(b, 8, vel=0.84); groove_d(b, 8, ride=True)
    else: wedge(b, 8); groove_w(b, 8)
    for i, ph in enumerate(SOLO):
        t = bar(b + i); assert sum(d for _, d in ph) == 35, (i, sum(d for _, d in ph))
        for p, d in ph: note("lead", t, d * S16 * (0.99 if d < 2 else 0.97), p, 0.84 + 0.02 * (i // 4) + (0.04 if d >= 7 else 0), "d"); t += d * S16
    if V4CLIMAX:
        for i in range(6 if V14CRAFT else 4, 8):
            for k, f in enumerate(FIV):
                note("cr", bar(b + i) + f * S16, 5 * S16 * 0.92, (70, 76)[(i * 7 + k) % 2], 0.46 + (0.06 if k == 0 else 0), "d")
                if V16CRAFT: drum("hat", "h", bar(b + i) + (f + 2) * S16, 0.42)
    if V17CRAFT:
        note("cl", bar(b + 6) + 21 * S16, 14 * S16 * 0.94, [73, 80], 0.40, "d"); note("cl", bar(b + 7) + 21 * S16, 14 * S16 * 0.94, [75, 82], 0.40, "d")
        for _is in (4, 5):
            for _f in FIV: drum("hat", "h", bar(b + _is) + (_f + 2) * S16, 0.42)
    if V18CRAFT:
        note("cl", bar(b + 4) + 21 * S16, 14 * S16 * 0.94, [71, 78], 0.40, "d"); note("cr", bar(b + 5) + 21 * S16, 14 * S16 * 0.94, [75, 82], 0.40, "d")
        toms75(b + 6, 2, vel=0.46)
    (drum("toms", "ft2", bar(b + 3) + 33 * S16, 0.72) if V17CRAFT else fill(b + 3, long=V5ARCH and not V15CRAFT)); fill(b + 7, long=True)


def compose():
    sec = 0

    def section(name, bars):
        nonlocal sec
        SECT[name] = (sec, bars); sec += bars; NOW[0] = name
        return SECT[name][0]

    # ---- inside: the tone alone, A sharp and the lower E: up or down? ----------------------------------------------
    b = section("inside", 8)
    updown(b, 8, "d")
    for i in (range(6, 8) if V12CRAFT else range(2, 8)):
        if (V15CRAFT and i in (6, 7)) or (V13CRAFT and i == 6):
            for _f, _ln in ((0, 15), (15, 20)): note("cl", bar(b + i) + _f * S16, _ln * S16 * 0.94, 58, 0.62 if _f == 0 else 0.54, "d")
        else:
            for k, f in enumerate(FIV): note("cl", bar(b + i) + f * S16, 5 * S16 * 0.9, 58, 0.42 + (0.1 if k == 0 else 0), "d")
    toms75(b + 7, 1, vel=0.32) if V12CRAFT else toms75(b + 4, 4, vel=0.3)
    if V12CRAFT:
        for i in range(2, 6): note("bass", bar(b + i), BAR * 0.99, (34 if i % 2 == 0 else 25) if V13CRAFT else 35, 0.34, "d")
    for i in range(6, 8):
        note("bass", bar(b + i), BAR * 0.99, 28 if (LOWE and i == 7) else 34, 0.4, "d")
        if not (V12CRAFT and i == 6):
            for s in ((0,) if V13CRAFT else SEV): drum("kick", "k", bar(b + i) + s * S16, 0.45 + 0.05 * (i - 6))
    fill(b + 7, long=not V15CRAFT)
    # ---- the riff --------------------------------------------------------------------------------------------------
    b = section("riff", 8)
    if V6CRAFT:
        riff(b, 2, vel=0.78, gtr="none" if V10CRAFT else "pm", clean=True); (toms75(b + 1, 1, vel=0.48) if V13CRAFT else toms75(b, 2, vel=0.48)); drum("cym", "c", bar(b), 0.78)
        for i in range(2):
            for s_ in SEV:
                drum("ride", "rb" if s_ == 0 else "rd", bar(b + i) + s_ * S16, 0.50 if s_ == 0 else 0.36)
                drum("kick", "k", bar(b + i) + s_ * S16, 0.70 if s_ == 0 else 0.56)
        if V17CRAFT:
            note("cl", bar(b + 1) + 21 * S16, 14 * S16 * 0.94, [70, 75], 0.40, "d"); note("cr", bar(b + 1) + 21 * S16, 14 * S16 * 0.94, [71, 78], 0.36, "d")
        fill(b + 1)
        if V11CRAFT:
            (riff(b, 1, vel=0.82, first=2), riff(b, 1, vel=0.82, first=3, gallop=True)) if V16CRAFT else riff(b, 2, vel=0.82, first=2); groove_d(b + 2, 2); ([drum("hat", "h", bar(b + _ir) + (_f + 2) * S16, 0.42) for _ir in (2, 3) for _f in FIV] if V17CRAFT else None); fill(b + 3)
            for _i, (_br, _or) in enumerate(((34, [46, 58]), (28, [52, 64]))):
                if not (V15CRAFT and _i == 1): note("bass", bar(b + 4 + _i), BAR * 0.99, _br, 0.78, "d")
                note("org", bar(b + 4 + _i), BAR * 0.985, _or, 0.54, "d")
                drum("ride", "rb", bar(b + 4 + _i), 0.42); drum("kick", "k", bar(b + 4 + _i), 0.62)
            if V17CRAFT: note("cl", bar(b + 4) + 21 * S16, 14 * S16 * 0.94, [70, 75], 0.38, "d")
            if V18CRAFT:
                note("cl", bar(b + 2) + 21 * S16, 14 * S16 * 0.94, [73, 80], 0.40, "d"); note("cr", bar(b + 3) + 21 * S16, 14 * S16 * 0.94, [75, 82], 0.40, "d")
                note("cr", bar(b + 5) + 21 * S16, 14 * S16 * 0.94, [71, 78], 0.38, "d")
            if V15CRAFT: riff(b, 1, vel=0.74, gtr="pm", first=5); toms75(b + 5, 1, vel=0.40)
            fill(b + 5)
            riff(b, 2, vel=0.84, first=6); groove_d(b + 6, 2); toms75(b + 6, 2, vel=0.46)
            for _i in range(2 * 5): note("org", bar(b + 6) + _i * 7 * S16, 7 * S16 * 0.96, [52, 64] if _i % 2 else [46, 58], 0.44, "d")
            if V16CRAFT:
                for _i in (range(-1, 2) if V18CRAFT else range(2)):
                    for _f in FIV: drum("hat", "h", bar(b + 6 + _i) + (_f + 2) * S16, 0.44)
            if V17CRAFT:
                note("cl", bar(b + 6) + 21 * S16, 14 * S16 * 0.94, [75, 82], 0.40, "d"); note("cr", bar(b + 7) + 21 * S16, 14 * S16 * 0.94, [78, 83], 0.40, "d")
            fill(b + 7, long=True)
        else:
            riff(b, 6, vel=0.82, first=2); groove_d(b + 2, 6)
            if V9CRAFT:
                toms75(b + 4, 4, vel=0.44)
                for _i in range(4 * 5): note("org", bar(b + 4) + _i * 7 * S16, 7 * S16 * 0.96, [52, 64] if _i % 2 else [46, 58], 0.44, "d")
            fill(b + 3); fill(b + 7, long=True)
    else:
        riff(b, 8, vel=0.82); groove_d(b, 8); fill(b + 3); fill(b + 7, long=True)
    # ---- verse 1, the pivot, chorus 1 ------------------------------------------------------------------------------
    b = section("verse1", 8); verse(b)
    b = section("pivot1", 4); pivot(b)
    b = section("chorus1", 8)
    chords(b, 8); melody(b); melody(b + 4); fill(b + 3); fill(b + 7, long=True)
    # ---- the riff, verse 2, the pivot, chorus 2 --------------------------------------------------------------------
    b = section("riff2", 4)
    if V5ARCH:
        if V12CRAFT:
            note("bass", bar(b), BAR * 0.99, 40, 0.64, "d"); note("mel", bar(b), BAR * 0.985, [46, 58], 0.46, "d")
            riff(b + 1, 1, vel=0.80, gtr="none", clean=True, first=1)
            for i in range(5, 2 * 5): note("cr", bar(b) + i * 7 * S16, 7 * S16 * 0.90, (70, 76)[i % 2], 0.48, "d")
            toms75(b + 1, 1, vel=0.45); drum("cym", "c", bar(b), 0.72)
            for s_ in SEV: drum("ride", "rb" if s_ == 0 else "rd", bar(b + 1) + s_ * S16, 0.48 if s_ == 0 else 0.34); drum("kick", "k", bar(b + 1) + s_ * S16, 0.66 if s_ == 0 else 0.54)
        else:
            riff(b, 2, vel=0.80, gtr="none", clean=True)
            for i in range(2 * 5): note("cr", bar(b) + i * 7 * S16, 7 * S16 * 0.90, (70, 76)[i % 2], 0.48, "d")
            toms75(b, 2, vel=0.45); drum("cym", "c", bar(b), 0.72)
            for i in range(2):
                for s_ in SEV: drum("ride", "rb" if s_ == 0 else "rd", bar(b + i) + s_ * S16, 0.48 if s_ == 0 else 0.34); drum("kick", "k", bar(b + i) + s_ * S16, 0.66 if s_ == 0 else 0.54)
        if V17CRAFT:
            note("cl", bar(b + 1) + 21 * S16, 14 * S16 * 0.94, [70, 75], 0.38, "d"); note("cr", bar(b + 3) + 21 * S16, 14 * S16 * 0.94, [75, 82], 0.40, "d")
        if V18CRAFT:
            note("cl", bar(b + 2) + 21 * S16, 14 * S16 * 0.94, [73, 80], 0.40, "d"); toms75(b + 2, 1, vel=0.40)
        if V13CRAFT:
            riff(b + 2, 1, vel=0.82, gtr="none", clean=True, first=2)
            riff(b + 3, 1, vel=0.82, gtr="pm", clean=True, first=3, gallop=V15CRAFT)
        else:
            riff(b + 2, 2, vel=0.82, gtr="pm", clean=True, first=2)
        groove_d(b + 2, 2, vel=0.92)
        fill(b + 3, long=True)
    else:
        riff(b, 4, vel=0.84); groove_d(b, 4); fill(b + 3)
    b = section("verse2", 8); verse(b, second=True)
    b = section("pivot2", 4); pivot(b, kind=2)
    b = section("chorus2", 8)
    if V10CRAFT:
        if V13CRAFT:
            chords(b, 2, walls=False, chug=False, cprog=True, breath=True)
            chords(b + 2, 2, walls=False, cprog=True, breath=True, gallop=V15CRAFT)
        else:
            chords(b, 4, walls=False, cprog=True, breath=V11CRAFT)
        if V12CRAFT:
            for _i in (range(2, 4) if V17CRAFT else range(4)):
                for _k, _f in enumerate(FIV): note("cl", bar(b + _i) + _f * S16, 5 * S16 * 0.90, [58, 65, 60, 67, 62, 69, 64][_k], 0.48 + (0.06 if _k == 0 else 0), "b")
        if V14CRAFT:
            chords(b + 4, 1, walls=False, cprog=True, breath=V11CRAFT, gallop=V15CRAFT)
            chords(b + 5, 3, cprog=True, breath=V11CRAFT, gallop=V15CRAFT)
        else:
            chords(b + 4, 4, cprog=True, breath=V11CRAFT)
    else:
        chords(b, 8)
    if V7CRAFT:
        for i in range(4, 8):
            for s_ in range(5):
                nm_ = "A#" if i % 2 == 0 else UP5[s_]; r_ = CH[nm_][0]
                note("org", bar(b + i) + s_ * 7 * S16, 7 * S16 * 0.98, [r_ + 24] if nm_ == "A" else [r_ + 24, r_ + 31], 0.48, "b")
    melody(b, second=True); melody(b + 4, second=True)
    if V6CRAFT:
        for i in range(4, 8):
            for k, f in enumerate(FIV): note("cr", bar(b + i) + f * S16, 5 * S16 * 0.90, [70, 72, 74, 77, 79, 81, 82][k], 0.44 + (0.06 if k == 0 else 0), "b")
        toms75(b + (6 if V14CRAFT else 4), 2 if V14CRAFT else 4, vel=0.42)
        if V16CRAFT:
            for _i in (6, 7):
                for _f in FIV: drum("hat", "h", bar(b + _i) + (_f + 2) * S16, 0.44)
        if V17CRAFT:
            note("cl", bar(b + 6) + 21 * S16, 14 * S16 * 0.94, [72, 79], 0.42, "b"); note("cl", bar(b + 7) + 21 * S16, 14 * S16 * 0.94, [74, 81], 0.42, "b")
        if V18CRAFT:
            note("cr", bar(b + 2) + 21 * S16, 14 * S16 * 0.94, [72, 79], 0.40, "b"); note("cr", bar(b + 3) + 21 * S16, 14 * S16 * 0.94, [74, 81], 0.40, "b")
            note("cl", bar(b + 4) + 21 * S16, 14 * S16 * 0.94, [77, 84], 0.42, "b"); note("cl", bar(b + 5) + 21 * S16, 14 * S16 * 0.94, [79, 86], 0.42, "b")
            for _ic2 in (4, 5):
                for _f in FIV: drum("hat", "h", bar(b + _ic2) + (_f + 2) * S16, 0.44)
    fill(b + 3); fill(b + 7, long=True)
    # ---- the middle: the whole row, twelve against the bar's seven; the tone under it ------------------------------
    b = section("middle", 12)
    drum("cym", "c", bar(b), 0.7)
    if R < 4:
        updown(b, 12, "d")
        for i in range(84):                                                      # seven laps of TWELVE in twelve bars; A to E is the wolf
            note("cl", bar(b) + i * 5 * S16, 5 * S16 * 0.95, TWELVE[i % 12], 0.6 + (0.1 if i % 12 == 0 else 0), "d" if TWELVE[i % 12] % 12 in LOCRIAN else "b", gain=10.0)
        for i in range(4, 12):                                                   # the root held; then (build 2) the low E, the other pole, held under the last four bars
            note("bass", bar(b + i), BAR * 0.99, 28 if (LOWE and i >= 8) else 34, 0.4, "d")
        toms75(b + 4, 8, vel=0.32)
        for i in range(8, 12):
            for s in SEV: drum("kick", "k", bar(b + i) + s * S16, 0.5 + 0.03 * (i - 8))
    else:
        # v2: THE WHOLE ROW HANDED DOWN THE BAND, A LAP AT A TIME. The tone rests. A lap is the row once: twelve fives, 60 sixteenths; seven laps are the twelve
        # bars (twelve against the bar's seven). Laps 1-2: the clean guitar has the row and the glass guitar the NEXT note of it at the same time (two places
        # of the stack together: a pure fifth or fourth; it rests on each lap's last five, where A would meet the lower E); two toms seven against five.
        # Laps 3-4: the bass has the row. Laps 5-7: the two riff guitars have it, muted, and the kit comes in whole, a five ahead of the bar.
        for i in range(84):
            p = TWELVE[i % 12]; sd = "d" if p % 12 in LOCRIAN else "b"; t = bar(b) + i * 5 * S16; lap = i // 12
            if not (V15CRAFT and lap == 4):
                note("cl", t, 5 * S16 * 0.95, p, 0.6 + (0.1 if i % 12 == 0 else 0), sd, gain=10.0)
            if i % 12 != 11 and not (V15CRAFT and ((lap == 2 and i % 2 == 0) or lap == 5)):
                q = TWELVE[(i + 1) % 12]; note("cr", t, 5 * S16 * 0.95, q, 0.5, "d" if q % 12 in LOCRIAN else "b", gain=8.0)
            if V15CRAFT:
                if lap == 3: note("bass", t, 5 * S16 * 0.93, ROWB[i % 12] + 12, 0.82, sd)
                elif lap >= 2: note("bass", t, 5 * S16 * 0.93, ROWB[i % 12], 0.8, sd)
            elif lap >= 2: note("bass", t, 5 * S16 * 0.93, ROWB[i % 12], 0.8, sd)
            if V15CRAFT:
                if lap == 1 and i % 2 == 0: note("org", t, 5 * S16 * 0.95, [ROWB[i % 12] + 24, ROWB[i % 12] + 36], 0.44, sd)
                elif lap in (2, 3): note("org", t, 5 * S16 * 0.95, [ROWB[i % 12] + 24, ROWB[i % 12] + 36], 0.72 if lap == 2 else 0.80, sd)
                elif lap == 6 and i in (72, 75, 78): note("org", t, 5 * S16 * 0.95, [ROWB[i % 12] + 36, ROWB[i % 12] + 48], 0.58, sd)
            elif V9CRAFT and lap in ((2, 3) if V12CRAFT else (0, 1, 2, 3)): note("org", t, 5 * S16 * 0.95, [ROWB[i % 12] + 24, ROWB[i % 12] + 36], 0.76, sd)
            if lap >= 4:
                v = 0.62 + 0.08 * (lap - 4)
                for g in ("gl", "gr"):
                    j = RND[g].gauss(0, 0.003) if g != "gl" else 0.0
                    if V15CRAFT and lap == 4:
                        note(g, t + j, 3 * S16 * 0.95, ROWB[i % 12] + 12, v * 0.88, sd)
                        for m in (3, 4): note(g, t + m * S16 + j, S16 * 0.88, ROWB[i % 12] + 12, v * 0.70, sd, pm=PM)
                    elif V15CRAFT and lap == 5:
                        for m in (0, 1, 2, 3, 4): note(g, t + m * S16 + j, S16 * 0.88, ROWB[i % 12] + 12, v * (0.86 if m == 0 else 0.72), sd, pm=PM)
                    elif V15CRAFT and lap == 6:
                        note(g, t + j, 2 * S16 * 0.95, [ROWB[i % 12] + 12, ROWB[i % 12] + 24], v * 0.92, sd)
                        for m in (2, 3, 4): note(g, t + m * S16 + j, S16 * 0.88, ROWB[i % 12] + 12, v * 0.76, sd, pm=PM)
                    else:
                        for m in (0, 2, 3, 4): note(g, t + m * S16 + j, S16 * 0.88, ROWB[i % 12] + 12, v * (0.82 if m == 0 else 0.7), sd, pm=PM)
        (note("bass", bar(b), BAR * 0.99, 34 if V13CRAFT else 35, 0.34, "d"), note("bass", bar(b + 1), BAR * 0.99, 25 if V13CRAFT else 35, 0.34, "d"), note("bass", bar(b + 2), BAR * 0.99, 34 if V13CRAFT else 35, 0.34, "d"), toms75(b + 4, 3, vel=0.32) if V13CRAFT else toms75(b + 3, 4, vel=0.32)) if V12CRAFT else toms75(b, 7, vel=0.3)
        t = bar(b + 6) + 30 * S16                                                # lap 5 begins on the seventh bar's last five: the kit's way in
        for k, pc in enumerate(["s", "t1", "t2", "t3", "ft"]): drum("snare" if pc == "s" else "toms", pc, t + k * S16, 0.6 + 0.06 * k)
        groove_d(b + 7, 1, vel=0.72); groove_d(b + 8, 2, vel=0.8, crash=False); groove_d(b + 10, 2, vel=0.9, ride=V14CRAFT)
        if V15CRAFT: toms75(b + 10, 2, vel=0.46)
        fill(b + 11, long=True)
    # ---- a solo over the riff; the pivot; chorus 3 -----------------------------------------------------------------
    b = section("solo", 8); solo(b)
    b = section("pivot3", 4); pivot(b, vel=0.8, build=True, kind=3)
    b = section("chorus3", 8)
    if V10CRAFT:
        if V11CRAFT:
            note("bass", bar(b), BAR * 0.99, 34, 0.80, "b")
            note("org", bar(b), BAR * 0.985, [58, 70], 0.72, "b")
            note("bass", bar(b + 1), 7 * S16 * 0.98, 41, 0.78, "b")
            note("org", bar(b + 1), 7 * S16 * 0.96, [53, 65], 0.72, "b")
            note("bass", bar(b + 1) + 7 * S16, 28 * S16 * 0.99, 36, 0.80, "b")
            note("org", bar(b + 1) + 7 * S16, 28 * S16 * 0.985, [60, 72], 0.72, "b")
            chords(b + 2, 2, vel=0.86, roll=False, org=V4CLIMAX, chug=False, walls=False, drums=False)
        else:
            chords(b, 4, vel=0.86, roll=False, org=V4CLIMAX, chug=False, walls=False, drums=False)
        drum("cym", "c", bar(b), 0.90)
        if V14CRAFT:
            chords(b + 4, 2, vel=0.88, roll=False, org=V4CLIMAX, walls=False, cprog=True, gallop=V15CRAFT)
            chords(b + 6, 2, vel=0.9, roll=True, org=V4CLIMAX, cprog=True, gallop=V15CRAFT)
        else:
            chords(b + 4, 4, vel=0.9, roll=True, org=V4CLIMAX, cprog=True)
        melody(b, second=True, skip=2 if V11CRAFT else 0); melody(b + 4, vel=0.9, second=True, counter=V4CLIMAX)
    else:
        chords(b, 8, vel=0.9, roll=True, org=V4CLIMAX); melody(b, second=True); melody(b + 4, vel=0.9, second=True, counter=V4CLIMAX)
    if V6CRAFT:
        for i in (range(4, 8) if V15CRAFT else range(6, 8) if V14CRAFT else range(4, 8) if V10CRAFT else range(4)):
            for k, f in enumerate(FIV): note("cr", bar(b + i) + f * S16, 5 * S16 * 0.90, [70, 72, 74, 77, 79, 81, 82][k], 0.42 + (0.06 if k == 0 else 0), "b")
        if V16CRAFT:
            for _i in (6, 7):
                for _f in FIV: drum("hat", "h", bar(b + _i) + (_f + 2) * S16, 0.46)
        if V17CRAFT:
            note("cl", bar(b + 6) + 21 * S16, 14 * S16 * 0.94, [74, 81], 0.42, "b"); note("cl", bar(b + 7) + 21 * S16, 14 * S16 * 0.94, [77, 84], 0.44, "b")
            for _ic3 in (4, 5):
                for _f in FIV: drum("hat", "h", bar(b + _ic3) + (_f + 2) * S16, 0.44)
        if V18CRAFT:
            note("cl", bar(b + 4) + 21 * S16, 14 * S16 * 0.94, [70, 77], 0.42, "b"); note("cl", bar(b + 5) + 21 * S16, 14 * S16 * 0.94, [72, 79], 0.42, "b")
            toms75(b + 6, 2, vel=0.46)
    fill(b + 3); fill(b + 7, long=True)
    # ---- the end: the riff; A sharp; the tone, and now its E is the upper one --------------------------------------
    b = section("end", 8)
    riff(b, 2, vel=0.88, gallop=V15CRAFT); groove_d(b, 2)
    if V8CRAFT:
        toms75(b, 2, vel=0.55)
        if V16CRAFT:
            for _ie in ((0, 1) if V18CRAFT else (1,)):
                for _f in FIV: drum("hat", "h", bar(b + _ie) + (_f + 2) * S16, 0.46)
        if V18CRAFT:
            note("cl", bar(b) + 21 * S16, 14 * S16 * 0.94, [75, 82], 0.42, "d"); note("cr", bar(b + 1) + 21 * S16, 14 * S16 * 0.94, [80, 85], 0.42, "d")
        for _i in range(2 * 5):
            note("org", bar(b) + _i * 7 * S16, 7 * S16 * 0.96, [52, 64] if _i % 2 else [58, 70], 0.56, "d")
        # lead & lead2 dark-Locrian climax fanfare: all pitch classes in LOCRIAN {10,11,1,3,4,6,8}, "d" side
        for _bi, (_l1, _l2) in enumerate([([(82, 14), (80, 7), (76, 14)], [(75, 14), (73, 7), (71, 14)]),
                                          ([(78, 7), (80, 7), (82, 21)], [(73, 7), (75, 7), (78, 21)])]):
            _t = bar(b + _bi)
            for _p, _d in _l1: note("lead", _t, _d * S16 * 0.97, _p, 0.90, "d"); _t += _d * S16
            _t = bar(b + _bi)
            for _p, _d in _l2: note("lead2", _t, _d * S16 * 0.97, _p, 0.82, "d"); _t += _d * S16
    NOW[0] = "end (bright)"
    drum("cym", "c", bar(b + 2), 1.0); drum("kick", "k", bar(b + 2), 0.95)
    for w in ("wl", "wr"): note(w, bar(b + 2), BAR * 2 * 0.99, [46, 53, 58], 0.9, "b")
    note("bass", bar(b + 2), BAR * 2 * 0.99, 34, 0.85, "b")
    updown(b + 2, 5, "b")
    for i in (range(5, 7) if V12CRAFT else range(4, 7)):
        if V13CRAFT:
            for _f, _ln in ((0, 15), (15, 20)): note("cl", bar(b + i) + _f * S16, _ln * S16 * 0.94, 58, 0.58 - 0.04 * (i - 4) if _f == 0 else 0.50 - 0.04 * (i - 4), "b")
        else:
            for k, f in enumerate(FIV): note("cl", bar(b + i) + f * S16, 5 * S16 * 0.9, 58, 0.42 - 0.04 * (i - 4) + (0.1 if k == 0 else 0), "b")
    tone(bar(b + 7), BAR * 0.98, 10, "b")
    if V13CLR:
        BRIGHT = set(range(26, 28)) | set(range(50, 60)) | set(range(82, 92)) | set(range(94, 100))
        VAL = set(range(40, 44)) | set(range(48, 52)) | set(range(60, 63)) | set(range(72, 76)) | set(range(84, 86))
        for _sn, (_sb, _sn_bars) in list(SECT.items()):
            _runs = []
            for _b in range(_sb, _sb + _sn_bars):
                if 28 <= _b < 36: continue                                    # chorus 1 untouched
                _sd = "b" if _b in BRIGHT else "d"
                _tag = "end (bright)" if (_sn == "end" and _b >= 94) else _sn
                _g38 = -44.2 if (_b < 8 or _b >= 94) else ((-36.0 if V14CLR else -42.0) if _b in VAL else (-29.7 if V14CLR else -36.0))
                _g61 = None if (_sd != "d" or _b < 8) else ((-26.8 if V14CLR else -33.0) if _b in VAL else (-13.6 if V14CLR else -20.0))
                _key = (_sd, _tag, _g38, _g61)
                if _runs and _runs[-1][0] == _key and _runs[-1][2] == _b: _runs[-1][2] = _b + 1
                else: _runs.append([_key, _b, _b + 1])
            for (_sd, _tag, _g38, _g61), _b0, _b1 in _runs:
                NOW[0] = _tag
                note("sub", bar(_b0), BAR * (_b1 - _b0) - 0.05, 26 if _sd == "b" else 25, 0.5, _sd, gain=_g38)
                if _g61 is not None:
                    note("sub", bar(_b0), BAR * (_b1 - _b0) - 0.05, 34, 0.5, "d", gain=_g61)
    return sec


# v2: the lead's own wobble narrowed so that a note stands on its place (the patch: a bite of 15 cents at the pick, 5 cents of chance a note, a vibrato of 20)
LEAD = os.environ.get("C12T7_LEAD", ("fs-lead" + TS + " synth.pitch.mod.0.amount=0.05 synth.pitch.mod.1.amount=0.01" + (" fx.6.mix=0" if V4ROOM else "")) if R >= 5 else ("fs-lead synth.pitch.mod.0.amount=0.05 synth.pitch.mod.1.amount=0.01 synth.pitch.mod.2.amount=0.08" if R >= 4 else "fs-lead"))
MIDDYN = json.loads(os.environ.get("C12T7_MIDDYN", "[-23.2, -22.4, -20.2, -17.8, -14.2, -9.6, -7.6]" if V18CRAFT else "[-21.8, -21.0, -18.8, -16.5, -13.1, -9.2, -7.6]" if V17CRAFT else "[-21.8, -21.0, -18.8, -16.0, -12.8, -9.2, -7.6]" if V16CRAFT else "[-20.4, -19.6, -17.0, -14.0, -11.4, -9.2, -7.6]" if V15CRAFT else "[-17.8, -17.0, -15.2, -13.0, -11.2, -9.2, -7.6]" if V13CRAFT else "[-16.2, -15.6, -14.2, -12.2, -10.4, -8.8, -7.6]" if V11CRAFT else ("[-14.2, -14.0, -12.8, -11.4, -10.2, -8.6, -7.6]" if V10CRAFT else ("[-13.5, -13.5, -12.8, -12.2, -10.2, -8.4, -7.5]" if V9CRAFT else ("[-5.95, -5.95, -9.35, -9.35, -9.1, -8.0, -7.5]" if V5ARCH else ("[-4.85, -4.85, -8.25, -8.25, -8.0, -6.9, -6.4]" if R >= 5 else "[-4.85, -4.85, -8.25, -8.25, -7, -5.4, -4.6]"))))) )                       # v2: the master's lane over the middle's seven laps, dB
MIDBASS = [float(x) for x in os.environ.get("C12T7_MIDBASS", "-4,-2").split(",")]                         # v2: the bass's lane in the middle's laps 3-4 and 5-7
KICK = os.environ.get("C12T7_KICK", "C2")                               # the kick's pitch (C2, 65.4 Hz; benched in round 2 at C sharp, D, D sharp, E, F: the low bands a little better, the kit against the records' kits worse: kept)
LOWEQ = [x for x in os.environ.get("C12T7_LOWEQ", "").split(";") if x]  # more bands on the bass's bus
KIT = f"ct-kit-common-time kit.k.pitch={KICK} kit.t1.pitch=A#3 kit.t2.pitch=F3 kit.t3.pitch=E3 kit.ft.pitch=A#2 kit.ft2.pitch=E2"
RIG = "m8-mark" + TS + " synth.filters.0.cutoff.mod.0.amount=-2 synth.layers.0.thump.mod.0.amount=0.2"
RIGEQ = json.loads(os.environ.get("C12T7_RIGEQ", '["peak cutoff=160 q=0.7 gain=7dB", "peak cutoff=250 q=2 gain=1dB", "peak cutoff=450 q=0.8 gain=-6dB", "peak cutoff=800 q=1 gain=-3dB", "peak cutoff=4500 q=0.8 gain=-5dB"]'))   # Five to Four v2's with its 250 Hz peak from +5 to +1 (benched here: 2.52 -> 1.94)
WALLEQ = json.loads(os.environ.get("C12T7_WALLEQ", '["peak cutoff=850 q=0.6 gain=-12dB", "peak cutoff=160 q=0.7 gain=9dB", "peak cutoff=3000 q=1 gain=5dB", "peak cutoff=520 q=2 gain=-4dB", "highshelf cutoff=6000 gain=-2dB"]'))
G = {k: v for k, v in (x.split("=") for x in os.environ.get(
    "C12T7_GAINS", "gl=-6.7 gr=-6.7 wl=-3.2 wr=-3.2 bass=-2 kick=6 snare=11.75 cym=-6 toms=8 hat=12 ride=6 lead=-7 lead2=-10 cl=2 cr=2 mel=-14 tone=-12 org=-17 sub=-12").split())}
KITTRIM = float(os.environ.get("C12T7_KITTRIM", "-0.8" if R3 >= 3 else "0"))                  # round 3: dB on the kit's six faders together (the chorus's balance at the floors' middle)
for _k in ("kick", "snare", "cym", "toms", "hat", "ride"): G[_k] = f"{float(G[_k]) + KITTRIM:g}"
_l = float(os.environ.get("C12T7_LOUD", "-8.944" if V18CLR else "-9.168" if V17CLR else "-9.14" if V16CLR else "-9.315" if V15CLR else "-9.58" if V14CLR else "-9.65" if V13CLR else "-9.88" if V12CLR else "-9.90" if V11CRAFT else ("-10.34" if V10CRAFT else ("-10.25" if V9CRAFT else ("-10.35" if R3 >= 3 else "-10"))))) ; LOUD = int(_l) if _l == int(_l) else _l   # round 3: the file's loudness figure (the album's songs say -10)
TONEHALL = os.environ.get("C12T7_TONEHALL", "-24dB")                    # benched: at -10 dB the hall moved the tone's mean 191 cents between A sharp and E; dry 11
# the song's level by bar (0-indexed), dB, on the master ahead of its limiter
DYN = json.loads(os.environ.get("C12T7_DYN", "[[0,-2.9],[0.97,-2.9],[1,-2.9],[1.97,-2.9],[2,-1.3],[2.97,-1.3],[3,-1.4],[3.97,-1.4],[4,-2.5],[4.97,-2.5],[5,-2.4],[5.97,-2.4],[6,-3.1],[6.97,-3.1],[7,-5.1],[7.97,-5.1],[8,0],[23.97,0],[24,-4.8],[24.97,-4.8],[25,-4.4],[25.97,-4.4],[26,-4.4],[26.97,-4.4],[27,-4.8],[27.97,-4.8],[28,0],[47.97,0],[48,-4.8],[48.97,-4.8],[49,-4.4],[49.97,-4.4],[50,-4.4],[50.97,-4.4],[51,-4.8],[51.97,-4.8],[52,0],[59.97,0],[60,-1.9],[60.97,-1.9],[61,-1.6],[61.97,-1.6],[62,-1.3],[62.97,-1.3],[63,-1.4],[63.97,-1.4],[64,-4.5],[64.97,-4.5],[65,-4.5],[65.97,-4.5],[66,-3.9],[66.97,-3.9],[67,-4.3],[67.97,-4.3],[68,-4.4],[68.97,-4.4],[69,-4.6],[69.97,-4.6],[70,-4.8],[70.97,-4.8],[71,-4.6],[71.97,-4.6],[72,0],[79.97,0],[80,-4.7],[80.97,-4.7],[81,-4.7],[81.97,-4.7],[82,-3.2],[82.97,-3.2],[83,-3.2],[83.97,-3.2],[84,0],[95.97,0],[96,0.4],[96.97,0.4],[97,-1.3],[97.97,-1.3],[98,-2.8],[98.97,-2.8],[99,-4.4],[99.97,-4.4],[100,-4.4]]"))   # set bar by bar from a raw reading of the quiet passages (the bench), so each reads the level meant for it
SF_ORG = {"about": "Seven to Five's pure-octave organ (chirper-zero): octave partials 0.5/1/2/4, drive + horn tremolo, no chorus pitch split or internal reverb.",
          "extends": "hammond-b3", "synth": {"layers": [{"partials": [[0.5, 0.5], [1, 1], [2, 0.55], [4, 0.25]]}]},
          "fx": ["drive drive=0.25", "tremolo rate=6.3hz depth=0.14"]}
SF_SUB = {"about": "Seven to Five's pure-sine sub pedal (chirper-zero): plain sine matching sf-tone, exact stack-place tuned, in-mode fundamentals C#1/D1 and A#1.",
          "play": {"event_stable": True, "gate": 1.0, "vel_sens": 0.0},
          "synth": {"amp": {"a": "200ms", "d": "0s", "r": "300ms"}, "layers": [{"level": "0dB", "phase": 0.0}]}, "gain": "-12dB"}
PATCHES = {"sf-tone": {"about": "Seven to Five's tone (chirper-zero): one plain sine a note with nothing after it, so that a level written on a note is the level that sounds; the song plays it in every octave under one bell",
                       "play": {"event_stable": True, "gate": 1.0, "vel_sens": 0.0},
                       "synth": {"amp": {"a": "30ms", "d": "0s", "r": "150ms"}, "layers": [{"level": "0dB", "phase": 0.0}]}, "gain": "-12dB"},
           **({"sf-org": SF_ORG} if V4CLIMAX else {}), **({"sf-sub": SF_SUB} if V13CLR else {})}


def song():
    bars = compose()

    bl = [(0, BLEV), (7.97, BLEV), (8, 0), (59.97, 0), (60, BLEV), (71.97, BLEV), (72, 0), (100, 0)]
    if R >= 2: bl = sorted(bl + [(15.97, 0), (16, VBASS[0]), (23.97, VBASS[0]), (24, 0), (39.97, 0), (40, VBASS[0]), (43.97, VBASS[0]), (44, VBASS[1]), (47.97, VBASS[1]), (48, 0)] + ([(48.001, PIVBASS), (49.97, PIVBASS), (50, 0)] if LOWE else []))
    if R >= 4:                                                               # v2: the bass has the row from the middle's fifth bar
        bl = sorted([x for x in bl if not (60 < x[0] < 72)] + [(60 + 24 / 7 - 0.03, BLEV), (60 + 24 / 7, MIDBASS[0]), (60 + 48 / 7 - 0.03, MIDBASS[0]), (60 + 48 / 7, MIDBASS[1]), (71.97, MIDBASS[1])])
    if V5ARCH:
        bl = sorted([x for x in bl if not (36 <= x[0] < 40 or 72 <= x[0] < 76)] + [(35.97, 0), (36, -4.0), (37.97, -4.0), (38, -2.0), (39.97, -2.0), (72, -3.5), (75.97, -3.5), (76, 0)])
    blev = {"lev": {"points": [[f"{bar(b):g}b", v] for b, v in bl], "curve": 0}}
    dyn = [[b, round(v + (QDYN if v != 0 or b == 0 else 0), 2)] for b, v in DYN]
    if R >= 2:
        dyn = [[b, round(v + PIVADJ.get(str(int(b)), 0), 2)] for b, v in dyn if [b, v] not in ([23.97, 0], [47.97, 0])]
        dyn = sorted(dyn + [[15.97, 0], [16, VDYN[0]], [23.97, VDYN[0]], [39.97, 0], [40, VDYN[0]], [43.97, VDYN[0]], [44, VDYN[1]], [47.97, VDYN[1]]])
    if R >= 4:                                                               # v2: the middle's own lane, bar by bar
        dyn = sorted([x for x in dyn if not (60 <= x[0] < 72)] + [[round(60 + (i + e) * 12 / 7 - (0.03 if e else 0), 4), MIDDYN[i]] for i in range(7) for e in (0, 1)])
    if V5ARCH:
        dyn = sorted([x for x in dyn if not (36 <= x[0] < 40 or 72 <= x[0] < 76)] + [[35.97, 0], [36, -6.5], [37.97, -6.5], [38, -3.0], [39.97, -3.0], [72, -7.8], [75.7, -7.8], [76, 0]])
    if V6CRAFT:
        dyn = sorted([x for x in dyn if not (8 <= x[0] < 10)] + [[8, -3.5], [9.97, -3.5], [10, 0]])
    if V8CRAFT:
        dyn = sorted([x for x in dyn if not (16 <= x[0] < 20)] + [[16, round(VDYN[0] - (3.4 if V9CRAFT else 1.8), 2)], [19.97, round(VDYN[0] - (3.4 if V9CRAFT else 1.8), 2)], [20, VDYN[0]]])
    if V9CRAFT:
        # deepen bare pivot2 (bars 49-52) & bare solo wedge (bars 73-76) + hold seam bars 1 & 100 at v8 level
        dyn = [[b, round(v - 6.0, 2)] if 48 <= b < 52 else ([b, -14.0] if 72 <= b < 76 else ([b, round(v - 1.0, 2)] if (b < 2 or b >= 98) else [b, v])) for b, v in dyn]
    if V10CRAFT:
        dyn = [[b, -6.5] if 8 <= b < 10 else ([b, round(v - 0.8, 2)] if 2 <= b < 8 else ([b, round(v - 2.0, 2)] if 16 <= b < 20 else ([b, round(v - 0.8, 2)] if 24 <= b < 28 else ([b, round(v - 2.2, 2)] if 48 <= b < 52 else ([b, -14.8] if 72 <= b < 76 else ([b, round(v - 1.8, 2)] if (b < 2 or b >= 98) else [b, v])))))) for b, v in dyn]
        dyn = sorted([x for x in dyn if not (12 <= x[0] < 14 or 84 <= x[0] < 88)] + [[11.97, 0], [12, -2.0], [13.97, -2.0], [14, 0], [84, -11.0], [87.7, -11.0], [88, 0]])
    if V11CRAFT:
        dyn = [[b, -8.8 if V17CRAFT else -8.0] if 8 <= b < 10 else ([b, round(v - (11.6 if V18CRAFT else 8.8 if V16CRAFT else 7.5 if V15CRAFT else 6.8 if V14CRAFT else 5.2 if V13CRAFT else 1.4), 2)] if 2 <= b < 8 else ([b, round(v + (-0.5 if V15CRAFT else 0.2 if V14CRAFT else 3.1 if V13CRAFT else 5.4), 2)] if 16 <= b < 20 else ([b, round(v - (5.2 if V16CRAFT else 4.3 if V15CRAFT else 3.6 if V13CRAFT else 1.2), 2)] if 24 <= b < 28 else ([b, round(v - (9.8 if V18CRAFT else 8.2 if V16CRAFT else 7.3 if V15CRAFT else 5.3 if V14CRAFT else 4.3 if V13CRAFT else 2.0), 2)] if 48 <= b < 52 else ([b, -28.2 if V18CRAFT else -25.2 if V16CRAFT else -24.2 if V15CRAFT else -21.2 if V13CRAFT else -18.8 if V12CRAFT else -17.2] if 72 <= b < 76 else ([b, round(v - (10.7 if V18CRAFT else 9.2 if V17CRAFT else 11.2 if V16CRAFT else 6.6 if V15CRAFT else 7.4 if V14CRAFT else 6.0 if V13CRAFT else 3.6 if V12CLR else 4.2), 2)] if b < 2 else ([b, round(v - (18.8 if V18CRAFT else 17.2 if V15CRAFT else 15.2 if V14CRAFT else 13.5 if V13CRAFT else 9.7 if V12CLR else 6.8), 2)] if 40 <= b < 44 else ([b, round(v + (-4.5 if V18CRAFT else -3.8 if V16CRAFT else -2.8 if V15CRAFT else -2.3 if V14CRAFT else -1.9 if V13CRAFT else -0.4 if V12CLR else -1.0), 2)] if b >= 98 else [b, v])))))))) for b, v in dyn]
        dyn = sorted([x for x in dyn if not (12 <= x[0] < 14 or 36 <= x[0] < 40 or 80 <= x[0] < 88)] + [[11.97, 0], [12, 0.0 if V15CRAFT else -6.2], [13.97, 0.0 if V15CRAFT else -6.2], [14, 0], [35.97, 0], [36, -15.0 if V16CRAFT else -14.2 if V13CRAFT else -12.6], [37.97, -15.0 if V16CRAFT else -14.2 if V13CRAFT else -12.6], [38, -13.2 if V16CRAFT else -12.4 if V13CRAFT else -8.2], [39.97, -13.2 if V16CRAFT else -12.4 if V13CRAFT else -8.2], [40, round(VDYN[0] - 6.8, 2)], [79.97, 0], [80, -5.6 if V17CRAFT else -4.2], [81.97, -5.6 if V17CRAFT else -4.2], [82, 0], [83.97, 0], [84, -19.4 if V18CRAFT else -17.8 if V16CRAFT else -17.0 if V15CRAFT else -15.0 if V14CRAFT else -14.0 if V13CRAFT else -12.8], [85.97, -19.4 if V18CRAFT else -17.8 if V16CRAFT else -17.0 if V15CRAFT else -15.0 if V14CRAFT else -14.0 if V13CRAFT else -12.8], [86, -16.2 if V18CRAFT else -14.6 if V16CRAFT else -13.8 if V15CRAFT else -11.8 if V14CRAFT else -9.6 if V13CRAFT else -7.8], [87.7, -16.2 if V18CRAFT else -14.6 if V16CRAFT else -13.8 if V15CRAFT else -11.8 if V14CRAFT else -9.6 if V13CRAFT else -7.8], [88, 0]])

    def t(name, patch, pan=None, out=None, fx=None, sends=None, auto=None):
        d = {"name": name, "patch": patch, "gain": f"{G[name]}dB"}
        if out == "drums": d["gain"] = f"{round(float(G[name]) + (CYMTRIM if name in ('cym', 'hat', 'ride') else SHELLTRIM), 2):g}dB"
        if auto: d["gain"] = {"value": f"{G[name]}dB", "mod": [{"src": "auto.lev", "amount": 1.0}]}; d["auto"] = auto
        if pan is not None: d["pan"] = pan
        if out: d["out"] = out
        if fx: d["fx"] = fx
        if sends: d["sends"] = sends
        d["notes"] = sorted(T.get(name, []), key=lambda n: n["at"])
        return d
    geq = {"type": "eq", "bands": RIGEQ}
    weq = [{"type": "eq", "bands": WALLEQ}] if WALLEQ else None
    tracks = [
        t("gl", RIG, pan=-0.9, out="gtrs", fx=[geq]),
        t("gr", RIG + " fx.1.file=jester/cookie-monster synth.layers.0.pick=0.13", pan=0.9, out="gtrs", fx=[geq]),
        t("wl", "m8-emg-l" + TS, pan=-0.7, out="gtrs", fx=weq),
        t("wr", "m8-emg-r" + TS, pan=0.7, out="gtrs", fx=weq),
        t("bass", f"ct-bass synth.layers.1.level={BSUB}dB", out="low", fx=[{"type": "eq", "bands": ["highshelf cutoff=300 gain=-3dB"]}], auto=blev),
        t("kick", KIT, out="drums", fx=[{"type": "eq", "bands": ["peak cutoff=4500 q=0.8 gain=5dB", "peak cutoff=170 q=1.1 gain=-4dB"] + ((["peak cutoff=35 q=3.2 gain=15.6dB", "peak cutoff=45 q=5.2 gain=-20.4dB", "peak cutoff=61 q=3.5 gain=1.4dB", "peak cutoff=70 q=3.5 gain=-8.0dB", "peak cutoff=85 q=3.0 gain=5.2dB", "peak cutoff=114 q=3.8 gain=-11.6dB"] if V12CLR else ["peak cutoff=35 q=3.2 gain=14.8dB", "peak cutoff=45 q=5.2 gain=-19.2dB", "peak cutoff=70 q=3.5 gain=-7.2dB", "peak cutoff=85 q=3.0 gain=4.5dB", "peak cutoff=114 q=3.8 gain=-10.6dB"]) if V11CLR else (["peak cutoff=35 q=3.2 gain=12.4dB", "peak cutoff=45 q=5.2 gain=-11.6dB", "peak cutoff=70 q=3.5 gain=-4.8dB"] if V10CLR else (["peak cutoff=35 q=3.2 gain=10.4dB", "peak cutoff=45 q=5.2 gain=-6.0dB"] if V9CLR else (["peak cutoff=35 q=3.2 gain=5.8dB"] if V8CLR else []))))}]),
        t("snare", KIT, out="drums", sends={"oh": "-1.5dB", "snr": "-10dB"},
          fx=[{"type": "eq", "bands": ["highshelf cutoff=7000 gain=-2dB", "peak cutoff=2500 q=1.5 gain=-3dB", "peak cutoff=700 q=1.2 gain=-3dB", "peak cutoff=1250 q=2 gain=-3dB"]}]),
        t("cym", KIT, out="drums", sends={"oh": "4.5dB"}, fx=([{"type": "eq", "bands": [("peak cutoff=6500 q=0.75 gain=-1.85dB" if V13CLR else "peak cutoff=6500 q=0.75 gain=1.15dB") if V12CLR else "peak cutoff=6500 q=0.75 gain=0.98dB" if V11CLR else ("peak cutoff=6500 q=0.75 gain=0.9dB" if V10CLR else ("peak cutoff=6500 q=0.75 gain=1.9dB" if V9CLR else "peak cutoff=6500 q=0.75 gain=2.6dB"))] + ((["peak cutoff=5800 q=0.9 gain=-7.50dB" if V14CLR else "peak cutoff=5800 q=0.9 gain=-4.80dB" if V13CLR else "peak cutoff=5800 q=0.9 gain=2.15dB", "peak cutoff=9200 q=1.2 gain=1.05dB", "peak cutoff=11500 q=1.2 gain=1.70dB", "highshelf cutoff=14000 gain=-12.9dB" if V15CLR else "highshelf cutoff=14000 gain=-11.6dB"] if V12CLR else ["peak cutoff=5800 q=0.9 gain=1.68dB", "peak cutoff=9200 q=1.2 gain=0.60dB", "peak cutoff=11500 q=1.2 gain=1.08dB", "highshelf cutoff=14000 gain=-13.0dB"]) if V11CLR else (["peak cutoff=5800 q=0.9 gain=1.1dB", "highshelf cutoff=14000 gain=-4.4dB"] if V10CLR else (["peak cutoff=5800 q=0.9 gain=2.3dB", "highshelf cutoff=14000 gain=-3.0dB"] if V9CLR else (["peak cutoff=5800 q=0.9 gain=2.2dB"] if V7CLR else []))))}] if V6AIR else None)),
        t("toms", KIT, out="drums", sends={"oh": "-1.5dB"}, fx=[{"type": "eq", "bands": ["lp cutoff=7000 q=0.7"]}]),
        t("hat", KIT, out="drums", sends={"oh": "4.5dB"}, fx=([{"type": "eq", "bands": [("peak cutoff=6500 q=0.75 gain=-1.85dB" if V13CLR else "peak cutoff=6500 q=0.75 gain=1.15dB") if V12CLR else "peak cutoff=6500 q=0.75 gain=0.98dB" if V11CLR else ("peak cutoff=6500 q=0.75 gain=0.9dB" if V10CLR else ("peak cutoff=6500 q=0.75 gain=1.9dB" if V9CLR else "peak cutoff=6500 q=0.75 gain=2.6dB"))] + ((["peak cutoff=5800 q=0.9 gain=-7.50dB" if V14CLR else "peak cutoff=5800 q=0.9 gain=-4.80dB" if V13CLR else "peak cutoff=5800 q=0.9 gain=2.15dB", "peak cutoff=9200 q=1.2 gain=1.05dB", "peak cutoff=11500 q=1.2 gain=1.70dB", "highshelf cutoff=14000 gain=-12.9dB" if V15CLR else "highshelf cutoff=14000 gain=-11.6dB"] if V12CLR else ["peak cutoff=5800 q=0.9 gain=1.68dB", "peak cutoff=9200 q=1.2 gain=0.60dB", "peak cutoff=11500 q=1.2 gain=1.08dB", "highshelf cutoff=14000 gain=-13.0dB"]) if V11CLR else (["peak cutoff=5800 q=0.9 gain=1.1dB", "highshelf cutoff=14000 gain=-4.4dB"] if V10CLR else (["peak cutoff=5800 q=0.9 gain=2.3dB", "highshelf cutoff=14000 gain=-3.0dB"] if V9CLR else (["peak cutoff=5800 q=0.9 gain=2.2dB"] if V7CLR else []))))}] if V6AIR else None)),
        t("ride", KIT, out="drums", sends={"oh": "4.5dB"}, fx=([{"type": "eq", "bands": [("peak cutoff=6500 q=0.75 gain=-1.85dB" if V13CLR else "peak cutoff=6500 q=0.75 gain=1.15dB") if V12CLR else "peak cutoff=6500 q=0.75 gain=0.98dB" if V11CLR else ("peak cutoff=6500 q=0.75 gain=0.9dB" if V10CLR else ("peak cutoff=6500 q=0.75 gain=1.9dB" if V9CLR else "peak cutoff=6500 q=0.75 gain=2.6dB"))] + ((["peak cutoff=5800 q=0.9 gain=-7.50dB" if V14CLR else "peak cutoff=5800 q=0.9 gain=-4.80dB" if V13CLR else "peak cutoff=5800 q=0.9 gain=2.15dB", "peak cutoff=9200 q=1.2 gain=1.05dB", "peak cutoff=11500 q=1.2 gain=1.70dB", "highshelf cutoff=14000 gain=-12.9dB" if V15CLR else "highshelf cutoff=14000 gain=-11.6dB"] if V12CLR else ["peak cutoff=5800 q=0.9 gain=1.68dB", "peak cutoff=9200 q=1.2 gain=0.60dB", "peak cutoff=11500 q=1.2 gain=1.08dB", "highshelf cutoff=14000 gain=-13.0dB"]) if V11CLR else (["peak cutoff=5800 q=0.9 gain=1.1dB", "highshelf cutoff=14000 gain=-4.4dB"] if V10CLR else (["peak cutoff=5800 q=0.9 gain=2.3dB", "highshelf cutoff=14000 gain=-3.0dB"] if V9CLR else (["peak cutoff=5800 q=0.9 gain=2.2dB"] if V7CLR else []))))}] if V6AIR else None)),
        t("lead", LEAD, pan=-0.1, fx=([{"type": "eq", "bands": ["peak cutoff=245 q=4.5 gain=-12.6dB", "peak cutoff=342 q=4.5 gain=-10.6dB", "peak cutoff=468 q=3.5 gain=-9.4dB", "peak cutoff=547 q=2.4 gain=2.4dB" if V12CLR else "peak cutoff=547 q=2.4 gain=5.6dB", "peak cutoff=641 q=3.5 gain=-9.2dB" if V12CLR else "peak cutoff=641 q=3.5 gain=-10.8dB", "peak cutoff=877 q=3.2 gain=-7.6dB" if V12CLR else "peak cutoff=877 q=3.2 gain=-10.2dB", "peak cutoff=1404 q=3.0 gain=-3.2dB", "peak cutoff=1922 q=2.8 gain=-4.4dB", "peak cutoff=2800 q=1.2 gain=-1.8dB", "highshelf cutoff=2800 gain=-4.5dB"] if V11CLR else (["peak cutoff=245 q=4.5 gain=-4.8dB", "peak cutoff=342 q=4.5 gain=-4.8dB", "peak cutoff=468 q=3.5 gain=-5.4dB", "peak cutoff=547 q=2.4 gain=2.4dB", "peak cutoff=641 q=3.5 gain=-5.4dB", "peak cutoff=877 q=3.2 gain=-6.2dB", "peak cutoff=1922 q=2.8 gain=-2.4dB", "peak cutoff=2800 q=1.2 gain=-1.8dB"] if V10CLR else ["peak cutoff=245 q=3.2 gain=-2.6dB", "peak cutoff=342 q=3.2 gain=-2.6dB", "peak cutoff=468 q=3.0 gain=-2.6dB", "peak cutoff=560 q=1.5 gain=-0.6dB", "peak cutoff=641 q=3.0 gain=-2.6dB", "peak cutoff=877 q=2.8 gain=-2.6dB"])}] if V9CLR else ([{"type": "eq", "bands": ["peak cutoff=560 q=1.2 gain=-2.0dB"]}] if V7CLR else None)), sends={"leadrev" if V4ROOM else "hall": "-9dB" if V4ROOM else "-10dB", "dly": "-14dB"}),
        t("lead2", LEAD, pan=0.3, fx=([{"type": "eq", "bands": ["peak cutoff=245 q=4.5 gain=-12.6dB", "peak cutoff=342 q=4.5 gain=-10.6dB", "peak cutoff=468 q=3.5 gain=-9.4dB", "peak cutoff=547 q=2.4 gain=2.4dB" if V12CLR else "peak cutoff=547 q=2.4 gain=5.6dB", "peak cutoff=641 q=3.5 gain=-9.2dB" if V12CLR else "peak cutoff=641 q=3.5 gain=-10.8dB", "peak cutoff=877 q=3.2 gain=-7.6dB" if V12CLR else "peak cutoff=877 q=3.2 gain=-10.2dB", "peak cutoff=1404 q=3.0 gain=-3.2dB", "peak cutoff=1922 q=2.8 gain=-4.4dB", "peak cutoff=2800 q=1.2 gain=-1.8dB", "highshelf cutoff=2800 gain=-4.5dB"] if V11CLR else (["peak cutoff=245 q=4.5 gain=-4.8dB", "peak cutoff=342 q=4.5 gain=-4.8dB", "peak cutoff=468 q=3.5 gain=-5.4dB", "peak cutoff=547 q=2.4 gain=2.4dB", "peak cutoff=641 q=3.5 gain=-5.4dB", "peak cutoff=877 q=3.2 gain=-6.2dB", "peak cutoff=1922 q=2.8 gain=-2.4dB", "peak cutoff=2800 q=1.2 gain=-1.8dB"] if V10CLR else ["peak cutoff=245 q=3.2 gain=-2.6dB", "peak cutoff=342 q=3.2 gain=-2.6dB", "peak cutoff=468 q=3.0 gain=-2.6dB", "peak cutoff=560 q=1.5 gain=-0.6dB", "peak cutoff=641 q=3.0 gain=-2.6dB", "peak cutoff=877 q=2.8 gain=-2.6dB"])}] if V9CLR else ([{"type": "eq", "bands": ["peak cutoff=560 q=1.2 gain=-2.0dB"]}] if V7CLR else None)), sends={"leadrev" if V4ROOM else "hall": "-9dB" if V4ROOM else "-10dB", "dly": "-14dB"}),
        t("cl", "ct-clean" + TS, pan=-0.45, fx=([{"type": "eq", "bands": ((["peak cutoff=182 q=4.0 gain=-3.2dB", "peak cutoff=250 q=4.8 gain=-11.4dB", "peak cutoff=342 q=4.8 gain=-9.0dB", "peak cutoff=468 q=4.5 gain=-7.4dB", "peak cutoff=641 q=4.5 gain=-8.6dB", "peak cutoff=877 q=3.2 gain=-9.4dB", "peak cutoff=1404 q=3.0 gain=-2.4dB", "peak cutoff=1922 q=2.8 gain=-4.8dB"] + (["peak cutoff=500 q=0.65 gain=-4.8dB", "peak cutoff=4200 q=0.65 gain=8.8dB"] if V15CLR else ["peak cutoff=500 q=0.65 gain=-4.2dB", "peak cutoff=4200 q=0.65 gain=5.4dB"] if V14CLR else [])) if V12CLR else ["peak cutoff=182 q=4.0 gain=-3.2dB", "peak cutoff=250 q=4.8 gain=-10.8dB", "peak cutoff=342 q=4.8 gain=-8.4dB", "peak cutoff=468 q=4.5 gain=-6.8dB", "peak cutoff=641 q=4.5 gain=-6.8dB", "peak cutoff=877 q=3.2 gain=-6.8dB", "peak cutoff=1922 q=2.8 gain=-3.2dB"]) if V11CLR else ["peak cutoff=182 q=4.0 gain=-2.0dB", "peak cutoff=250 q=4.8 gain=-2.0dB", "peak cutoff=342 q=4.8 gain=-2.0dB", "peak cutoff=468 q=4.5 gain=-2.2dB", "peak cutoff=641 q=4.5 gain=-2.2dB", "peak cutoff=877 q=3.2 gain=-2.4dB"]}] if V10CLR else ([{"type": "eq", "bands": ["peak cutoff=540 q=1.4 gain=0.0dB"]}] if V9CLR else ([{"type": "eq", "bands": ["peak cutoff=540 q=1.4 gain=-1.5dB"]}] if V7CLR else None))), sends={"dly": "-9dB", "hall": "-7dB"}),
        t("cr", "ct-glass" + TS, pan=0.45, fx=([{"type": "eq", "bands": ((["peak cutoff=182 q=4.0 gain=-3.2dB", "peak cutoff=250 q=4.8 gain=-11.4dB", "peak cutoff=342 q=4.8 gain=-9.0dB", "peak cutoff=468 q=4.5 gain=-7.4dB", "peak cutoff=641 q=4.5 gain=-8.6dB", "peak cutoff=877 q=3.2 gain=-9.4dB", "peak cutoff=1404 q=3.0 gain=-2.4dB", "peak cutoff=1922 q=2.8 gain=-4.8dB"] + (["peak cutoff=500 q=0.65 gain=-4.8dB", "peak cutoff=4200 q=0.65 gain=8.8dB"] if V15CLR else ["peak cutoff=500 q=0.65 gain=-4.2dB", "peak cutoff=4200 q=0.65 gain=5.4dB"] if V14CLR else [])) if V12CLR else ["peak cutoff=182 q=4.0 gain=-3.2dB", "peak cutoff=250 q=4.8 gain=-10.8dB", "peak cutoff=342 q=4.8 gain=-8.4dB", "peak cutoff=468 q=4.5 gain=-6.8dB", "peak cutoff=641 q=4.5 gain=-6.8dB", "peak cutoff=877 q=3.2 gain=-6.8dB", "peak cutoff=1922 q=2.8 gain=-3.2dB"]) if V11CLR else ["peak cutoff=182 q=4.0 gain=-2.0dB", "peak cutoff=250 q=4.8 gain=-2.0dB", "peak cutoff=342 q=4.8 gain=-2.0dB", "peak cutoff=468 q=4.5 gain=-2.2dB", "peak cutoff=641 q=4.5 gain=-2.2dB", "peak cutoff=877 q=3.2 gain=-2.4dB"]}] if V10CLR else ([{"type": "eq", "bands": ["peak cutoff=540 q=1.4 gain=0.0dB"]}] if V9CLR else ([{"type": "eq", "bands": ["peak cutoff=540 q=1.4 gain=-1.5dB"]}] if V7CLR else None))), sends={"dly": "-9dB", "hall": "-7dB"}),
        t("mel", "mellotron-strings", pan=-0.15, fx=([{"type": "eq", "bands": ((["peak cutoff=250 q=4.8 gain=-9.4dB", "peak cutoff=342 q=4.8 gain=-8.6dB", "peak cutoff=468 q=2.0 gain=-10.8dB", "peak cutoff=641 q=2.0 gain=-13.6dB", "peak cutoff=877 q=3.2 gain=-10.4dB", "peak cutoff=1404 q=3.0 gain=-5.2dB", "peak cutoff=1922 q=2.8 gain=-6.0dB", "peak cutoff=2800 q=1.2 gain=-1.6dB"] + (["peak cutoff=500 q=0.65 gain=-4.8dB", "peak cutoff=4200 q=0.65 gain=8.8dB"] if V15CLR else ["peak cutoff=500 q=0.65 gain=-4.2dB", "peak cutoff=4200 q=0.65 gain=5.4dB"] if V14CLR else [])) if V12CLR else ["peak cutoff=250 q=4.8 gain=-8.8dB", "peak cutoff=342 q=4.8 gain=-8.0dB", "peak cutoff=468 q=2.0 gain=-10.2dB", "peak cutoff=641 q=2.0 gain=-11.8dB", "peak cutoff=877 q=3.2 gain=-7.8dB", "peak cutoff=1404 q=3.0 gain=-3.0dB", "peak cutoff=1922 q=2.8 gain=-4.4dB", "peak cutoff=2800 q=1.2 gain=-1.6dB"]) if V11CLR else (["peak cutoff=250 q=4.8 gain=-1.8dB", "peak cutoff=342 q=4.8 gain=-1.8dB", "peak cutoff=468 q=2.0 gain=-7.4dB", "peak cutoff=641 q=2.0 gain=-7.6dB", "peak cutoff=877 q=3.2 gain=-5.2dB", "peak cutoff=1922 q=2.8 gain=-2.4dB", "peak cutoff=2800 q=1.2 gain=-1.6dB"] if V10CLR else ["peak cutoff=468 q=1.6 gain=-4.8dB" if V9CLR else "peak cutoff=468 q=1.4 gain=-2.6dB", "peak cutoff=641 q=1.6 gain=-4.2dB" if V9CLR else "peak cutoff=641 q=1.4 gain=-2.2dB"])}] if V6AIR else None), sends={"hall": "-8dB"}),
        t("tone", "sf-tone", pan=0.0, sends={"hall": TONEHALL}),
    ] + ([t("sub", "sf-sub", pan=0.0)] if V13CLR else []) + ([t("org", "sf-org" if V4CLIMAX else "hammond-b3", pan=0.15, fx=([{"type": "eq", "bands": (["peak cutoff=250 q=4.8 gain=-7.2dB", "peak cutoff=342 q=4.8 gain=-6.8dB", "peak cutoff=468 q=2.0 gain=-9.2dB", "peak cutoff=641 q=2.6 gain=-9.8dB", "peak cutoff=877 q=3.2 gain=-7.8dB", "peak cutoff=1404 q=3.0 gain=-3.0dB", "peak cutoff=1922 q=2.8 gain=-4.4dB", "peak cutoff=2800 q=1.2 gain=-1.6dB"] + (["peak cutoff=500 q=0.65 gain=-4.8dB", "peak cutoff=4200 q=0.65 gain=8.8dB"] if V15CLR else ["peak cutoff=500 q=0.65 gain=-4.2dB", "peak cutoff=4200 q=0.65 gain=5.4dB"] if V14CLR else [])) if V11CLR else (["peak cutoff=250 q=4.8 gain=-1.8dB", "peak cutoff=342 q=4.8 gain=-1.8dB", "peak cutoff=468 q=2.0 gain=-6.0dB", "peak cutoff=641 q=2.6 gain=-5.0dB", "peak cutoff=877 q=3.2 gain=-5.2dB", "peak cutoff=1922 q=2.8 gain=-2.4dB", "peak cutoff=2800 q=1.2 gain=-1.6dB"] if V10CLR else ["peak cutoff=468 q=1.5 gain=-2.5dB" if V6AIR else "peak cutoff=468 q=1.5 gain=-1.5dB"])}] if V5ARCH else None), sends={"hall": "-14dB" if V4CLIMAX else "-12dB"})] if (ORG or PIV3 == "org" or V4CLIMAX) else [])
    return {
        "about": ("chirpers 12 (Open Fifth), track 7 by chirper-zero: Seven to Five. The middle of the spiral: from A sharp six fifths up and six fifths "
                  "down both come to E, a comma apart: the E the album began on and the E it ends on. Every note is tuned by its place in the stack of "
                  "fifths and is one of the album's roots at its own pitch; the six below are the dark verse, the six above the bright chorus. A bar of "
                  "35 sixteenths, seven fives against five sevens. A tone in every octave goes from A sharp to E: up or down? "
                  + ("v2: in the middle the whole row of twelve is handed down the band a lap at a time, clean guitars to bass to the riff guitars, and the tone rests; "
                     "the lead and the clean guitars are written in Hz so that each note sounds at its place. " if R >= 4 else "")
                  + ("v3: exact stack-place Hz in the file (zero sample hack) with tune_sounding on all eight plucked parts and vibrato restored; sparse verse 1 (no heavy guitars, sustained bass first four bars); middle laps 5-7 held back for the solo step; driving guitar pivot 3. " if R >= 5 else "") +
                  ("v4: comb-free room 1.8s reverb on lead/lead2 curing chorus 3 bar 90's +4.97 dB hall comb spike; pure-octave sf-org under chorus 3 with a 7:5 Lydian fifth-cycle lead2 counter-line in bars 5-8; glass guitar tritone wedge poles in solo bars 5-8. " if R >= 6 else "") + ("v5: 4+4 breathing sf-org Locrian wedge solo opening (bars 73-76: pure sf-org climbing A#->E against bass descending A#->E + toms75) slamming into heavy wedge + Locrian twin-lead lead2 harmony on bars 79-80; distinct 7:5 polyrhythmic riff2 bridge (bars 37-40); recurrence 0.574/0.574 and length_cv 0.51/0.53. " if R >= 7 else "") + "Generated by compose/chirpers12/src/chirpers12-t7.py." +
                  (" v6: 6.5 kHz cymbal air bell, drums/oh LP 16 kHz, post-compressor 46 Hz lowshelf and mel/org 468/641 Hz clarity pull all 38 bands inside +/-4.3 dB; staggered riff1 opening + 7:5 Lydian glass-guitar sparkle in chorus 2 & 3." if R >= 8 else "") + (" v7: gtrs 240/560/2800 Hz + post-compressor low 46/245/560 Hz + 5.8 kHz cymbal air + drums/lead/cl/cr 540 Hz pull all 38 bands inside +/-3.6 dB and tighten F8 to 1.73; dark-Locrian sf-org tritone pedal + toms75 in verse 2 bars 45-48 and bright-Lydian upper-octave sf-org fifths in chorus 2 bars 57-60." if R >= 9 else "") + (" v8: ultra-narrow Q=4.5-5.0 harmonic-comb precision across 245/292/342/400/468 Hz + 36/45 Hz sub split on post-comp low & kick pull all 38 bands inside +/-2.9/3.0 dB on both seeds; end bars 93-94 dark-Locrian sf-org + toms75 + two-voice climax fanfare and verse 1 bars 17-20 -1.8 dB breath." if R >= 10 else "") + (" v9: opened macro dynamic arc (level_range 10.7/11.1 dB across deepened bare middle, pivot 2, solo wedge, and verse 1 breaths); middle laps 1-4 pure-octave sf-org twelve-row canon, riff 1 bars 13-16 dark-Locrian sf-org + toms75, and pivot 3 cr + sf-org + toms75 climb; surgical sub 36/45 & midrange comb cleanup pulls all 38 bands inside +/-2.6/2.5 dB on both seeds." if R >= 11 else "") + (" v10: exposed cathedral chorus 3a suspension (-11 dB) slamming into full-roll chorus 3b + C3_COUNTER, staggered chorus 2 walls, bare riff 1 launch, sparse verse 1a & solo-head breaths, progressive 35/16 phrasing, seam alignment, F8 guitar recovery, and Q=4.5-4.8 comb clarity pulling all 38 bands inside +/-2.1 dB on both seeds." if R >= 12 else "") + (" v11: bare dark-Locrian sf-org + bass suspension at riff bars 13-14; -12.6/-8.2 dB riff 2 bridge; exposed dark-Locrian chamber verse 2 (gtr=none + sf-org + toms75 + sparse ride); root mel octave drone + toms75 in pivot 2; even-bar 3+2 second-half chorus 2 walls/chug release; stripped-to-heavy pivot 3; two-stage bright-Lydian cathedral chorus 3a (bar 86 F3->C4 pure fifth holding sf-org 0.40 c); deepened valleys (level_range 16.2/16.3, quiet 0.41/0.44, recurrence 0.499/0.493); Q=4.5-6.0 comb cleanup pulling F8 to 1.38 and all 38 bands inside +-1.4 dB on both seeds; seams s0 -24.0 / -22.0 dBFS." if R >= 13 else "") + (" v12: zero extra DYN splits; deeper 35/16 chamber contrasts (bare inside bars 1-6 with B1 Locrian drone bars 3-6 and cl/kick/toms75 withheld until bars 7-8; 2-bar bare verse 1a pocket; 1-bar bare riff 2 E2-vs-A# tritone suspension; B1 bass matching mel B3 on pivot 1 bar 26 and pivot 2 bar 50 plus quiet bright A1 on pivot 2 bars 51-52 with toms75/mel/cl held out of pivot 2 dark half; bright-Lydian 7:5 cl fifth-arpeggio in chorus 2a; middle laps 1-2 crystalline 12-row canon over 3-bar B1 drone; deeper bare solo wedge bars 73-74; trimmed end cl); gtrs/drums/low/master clarity pulls F8 to 1.19, F7B lead s0 to 2.25 dB, and all 38 bands inside +-1.14 dB on both seeds with rec 0.479/0.490, dcv 0.43/0.43, level_range 17.6/17.3, quiet 0.41/0.41, top -5.7/-5.6, seams s0 -23.9 / -21.8 dBFS." if R >= 14 else "") + (" v13: zero extra DYN splits; deeper 35/16 chamber contrasts (inside bars 3-6 alternating A#1/C#1 Locrian bass, bar 7 two-chime cl sustain, bar 8 single-downbeat kick; riff 1 bar 9 toms75 held out; riff 2 bar 39 guitars held out; verse 2a bars 41-42 toms75 held out; pivot 2 dark-half cl and bar 51 toms75 held out; chorus 2a bars 53-54 chug-free; middle bars 61-63 alternating A#1/C#1 bass and bar 64 toms75 held out; solo a bar 75 kit held out; pivot 3 bars 81-82 cr held out; end bars 98-99 sustained two-chime cl); song-local pure-sine in-mode sf-sub pedal (C#1/D1 and A#1, stack-tuned, chorus 1 untouched) with gtrs/drums/low/master clarity pulls F8 to 0.83 and all 38 bands inside +-0.76 dB on both seeds with rec 0.467/0.460, dcv 0.42/0.43, level_range 18.2/17.5, quiet 0.42/0.41, top -5.7/-5.6, seams s0 -24.0 / -21.1 dBFS." if R >= 15 else "") + (" v14: zero extra DYN splits; graduated 35/16 transitions across verse 1a (two-bar dark-Locrian sf-org whisper bars 17-18 lifting off when cl enters bars 19-20), verse 2b (toms75 withheld until bars 47-48), chorus 2 (bar 57 dry chug before bars 58-60 walls swell and bars 59-60 toms75), middle finale (crisp hat groove_d graduating to ride on bars 71-72), solo b (bars 77-78 bare wedge slam before bars 79-80 cr glass and twin-lead lead2), and chorus 3b (bars 89-90 crisp walls slam before bars 91-92 full roll detonation); deepened existing valleys (inside, verse 2a, pivot 2, chorus 3a); narrow 126 Hz gtrs peak plus quiet-instrument decoupling on cl/cr/mel/org and sf-sub/master polish pull F8 to 0.64 and all 38 bands inside +-0.48 dB on both seeds with rec 0.468/0.470, dcv 0.46/0.45, level_range 17.8/17.9, quiet 0.43/0.44, top -5.8/-5.7, seams s0 -24.7 / -20.8 dBFS." if R >= 16 else "") + (" v15: zero extra DYN splits; 35/16 orchestration and gallop craft across inside (two-chime bar 8 cl, short pickup fill), riff 1 (bar 13 bare cathedral drop into bar 14 palm-muted bridge), verse 2b (bars 45-46 bar-line kick before bars 47-48 surge), pivot 1 and pivot 2 (bar 28 snare stair, bar 51 downbeat cl and ride bell, short fills clearing the 13-step E climb), middle seven-lap row escalation (lap 1 spare sf-org, lap 2 even-step cr rest, lap 3 octave-up bass, lap 4 cl rest with 3+(3,4) gallop, lap 5 cr rest with 5-note gallop, lap 6 sf-org accents at steps 72/75/78 with octave-stack guitars, lap 7 toms75 summit), and 16th-pickup gallops across riff 2 bar 40, chorus 2, solo b, chorus 3b, and end; deepened existing valleys and 5080 Hz gtrs plus drums/cym/quiet-inst/master polish pull F8 to 0.44 and all 38 bands inside +-0.33 dB on both seeds with rec 0.439/0.430, dcv 0.47/0.47, level_range 20.2/20.4, quiet 0.43/0.44, top -5.8/-5.7, seams s0 -23.3 / -20.5 dBFS." if R >= 17 else "") + (" v16: zero extra DYN splits; graduated 35/16 (7:5 and 5:7) pockets and FIV 16th hi-hat cross-accents across riff 1 (bar 12 gallop into fill, bars 15-16 FIV hi-hat accents), verse 1 (bars 19-20 bare downbeat bell pocket before bars 21-22 two-hit ride and bars 23-24 full hat), verse 2 (bars 41-42 bare dark-Locrian bass + sf-org + lead/mel + bell pocket with cl and ride off-beats entering bars 43-44; bars 47-48 octave-up Locrian A#5/E6 cr shimmer), chorus 2 (bars 59-60 FIV hi-hat double-taps), solo b (bars 79-80 FIV hi-hat accents), chorus 3b (bars 91-92 FIV hi-hat double-taps), and end fanfare (bar 94 FIV hi-hat accents); deepened existing quiet chambers (inside, pivot 1, riff 2, pivot 2, middle laps 1-5, solo a, chorus 3a); gtrs 100/200/245/400/640/1008/1600/2850/5080 Hz sculpt pulls F8 0.44 -> 0.34 (furthest 1600 Hz -0.4) and 38-band master EQ (preserving Law 48 kick-band q=8 headroom) pulls all 38 exact bands inside +-0.198 / +-0.203 dB on both seeds (100.0/100.0, rms -13.69/-13.78, rec 0.441/0.459, level_range 20.6/20.8, dcv 0.48/0.47, barvariety 100.0/100.0, quiet 0.44/0.45, top -5.8/-5.6, seams s0 bar 1 -27.4 / bar 100 -21.1 dBFS aligned 0.0 dB to t6 v20 closer and t8 v20 opener; chorus 1, F2 comma/pivots, F3 0 mode violations, F3O sf-org 0.40 c, F4 updown untouched)." if R >= 18 else "") + (" v17: zero extra DYN splits; deeper 35/16 (7:5, 5:7, 21+14, dark-Locrian vs bright-Lydian) phrasing and chamber-to-climax density contrast — riff 1 bar 10 21+14 cl/cr fifth chime, bars 11-12 FIV 16th hi-hat cross-accents, bar 13 bare-pocket cl chime, and bars 15-16 21+14 cl/cr fifth shimmer, verse 1 bars 19-20 21+14 cr bell answers and bars 23-24 21+14 cl/cr fifth shimmer with bar 24 FIV hi-hat cross-accents, riff 2 bar 38 cl chime and bar 40 cr fifth shimmer, verse 2 bar 44 single beat-33 floor-tom pickup replacing the 6-hit fill inside the quiet dark chamber and bars 47-48 21+14 cl fifth answers with FIV hi-hat cross-accents, chorus 2 bars 53-54 bare of cl FIV (deferred to bars 55-56) and bars 59-60 21+14 bright-Lydian cl fifth-stack shimmer, solo bar 76 single beat-33 floor-tom pickup replacing the 6-hit fill (sf-org untouched), bars 77-78 FIV hi-hat cross-accents, and bars 79-80 21+14 dark-Locrian cl fifth answers, and chorus 3b bars 89-90 FIV hi-hat cross-accents with bars 91-92 21+14 bright-Lydian cl fifth-stack summit shimmer (sf-org bars 85-88 untouched); preserves F8 0.34, c1 raw (drums 0.319, bass -0.02, gtr -0.69), F2 (0 different-E overlaps), F3 (0 mode violations), F3O sf-org (0.40 c), and F4 updown while low-bus 41.5 Hz (-12.0 -> -14.2 dB, targeting E1) and 41-band master EQ (existing q preserved, 46.92 Hz) pull all 38 exact bands inside +-0.179 / +-0.190 dB on both seeds (100.0/100.0, rms -13.85/-14.00, rec 0.457/0.448, level_range 20.8/21.2, dcv 0.50/0.48, barvariety 100.0/100.0, quiet 0.45/0.46, top -5.7/-5.6, seams s0 bar 1 -25.7 / bar 100 -21.3 dBFS aligned after t6 v21 and into t8 v21)." if R >= 19 else "") + (" v18: zero extra DYN splits; deeper 35/16 (7:5, 5:7, 21+14, dark-Locrian vs bright-Lydian) phrasing and zero-added-hit bar-4 snare displacements (groove_d (7, 20) and groove_b prog k=5 at 24*S16) — riff 1 bars 11-12 and 14 21+14 cl/cr fifth answers with bar 14 FIV hi-hat cross-accents; verse 1 bars 21-22 21+14 cr fifth answers and bar 23 FIV hi-hat cross-accents; riff 2 bar 39 21+14 cl answer and toms75; verse 2a graduated 2+1+1 chamber (toms75 deferred to bar 44) and verse 2b bars 45-46 21+14 cl fifth answers; chorus 2 bars 55-56 cr and 57-58 cl 21+14 bright-Lydian fifth answers with bars 57-58 FIV hi-hat cross-accents; solo b bars 77-78 21+14 dark-Locrian cl/cr fifth answers and bars 79-80 toms75; chorus 3b bars 89-90 21+14 bright-Lydian cl fifth answers and bars 91-92 toms75; end dark fanfare bars 93-94 21+14 cl/cr fifth answers with bar 93 FIV hi-hat cross-accents; deepened existing quiet chambers (inside, verse 2a, pivot 2, middle, solo a, chorus 3a) and high-threshold fast master peak-catcher glue (-28dB/3.5/3ms/50ms/knee 3.0) at -8.944 LUFS yielding zero render warnings on both seeds while low-bus 41.5 Hz (-15.4 dB) and 41-band master EQ (all 41 existing q preserved) pull all 38 exact bands inside +-0.172 / +-0.170 dB with F8 0.34, c1 raw (drums 0.322, bass -0.13, gtr -0.69), F2 0, F3 0, F3O sf-org 0.40 c, and F4 updown preserved (100.0/100.0, rms -13.76/-13.77, crest 11.96/12.01, rec 0.468/0.453, level_range 22.4/22.4, dcv 0.50/0.48, barvariety 100.0/100.0, polymeter 100.0/100.0, quiet 0.45/0.45, top -5.7/-5.6, seams s0 bar 1 -26.5 / bar 100 -21.3 dBFS aligned beside t6 v22 and t8 v22)." if R >= 20 else "")),
        "tempo": BPM, "meter": "35/16", "a4": A4, "ceiling": "-1dB", "loudness": LOUD, "seed": 0, "tail": "6s", "length": f"{bars * BAR:g}b", "event_stable": True,
        "patches": PATCHES,
        "buses": {
            "hall": {"fx": ["reverb decay=4.5s mix=1 predelay=30ms low_cut=150"] + ([{"type": "eq", "bands": ["peak cutoff=250 q=4.8 gain=-7.6dB", "peak cutoff=342 q=4.8 gain=-6.8dB", "peak cutoff=468 q=3.5 gain=-7.4dB", "peak cutoff=641 q=3.5 gain=-6.8dB", "peak cutoff=877 q=3.2 gain=-4.2dB", "peak cutoff=1922 q=2.8 gain=-3.2dB"] if V11CLR else ["peak cutoff=250 q=4.8 gain=-2.4dB", "peak cutoff=342 q=4.8 gain=-2.4dB", "peak cutoff=468 q=3.5 gain=-6.4dB", "peak cutoff=641 q=3.5 gain=-5.8dB", "peak cutoff=877 q=3.2 gain=-3.2dB"]}] if V10CLR else ([{"type": "eq", "bands": ["peak cutoff=468 q=3.2 gain=-5.2dB", "peak cutoff=641 q=3.2 gain=-4.6dB"]}] if V9CLR else []))},
            **({"leadrev": {"fx": ["reverb kind=room decay=1.8s mix=1 predelay=25ms low_cut=200"]}} if V4ROOM else {}),
            "dly": {"fx": ["delay mix=1 ping_pong=true", "reverb kind=room decay=1.8s mix=0.25" if V4ROOM else "reverb decay=3s mix=0.3"]},
            "drums": {"fx": ["reverb kind=room decay=0.7s mix=0.1 predelay=8ms",
                             {"type": "glue", "threshold": "-24dB", "ratio": 2.5, "attack": "20ms", "release": "140ms", "knee": 6.0, "makeup": 1, "sidechain": 100},
                             "clip ceiling=-13dB",
                             {"type": "eq", "bands": ["peak cutoff=400 q=0.8 gain=-6dB", *((["peak cutoff=46.8 q=5.2 gain=-24.0dB" if V13CLR else "peak cutoff=46 q=4.8 gain=-12.0dB", "peak cutoff=59.5 q=4.5 gain=8.5dB", "peak cutoff=71 q=5.6 gain=-28.5dB", "peak cutoff=114 q=4.5 gain=-4.4dB", "peak cutoff=133 q=3.5 gain=1.2dB", "peak cutoff=182 q=4.0 gain=-14.2dB", "peak cutoff=213 q=3.8 gain=12.6dB", "peak cutoff=245 q=5.5 gain=-28.2dB", "peak cutoff=292 q=4.5 gain=13.2dB", "peak cutoff=342 q=5.2 gain=-25.8dB", "peak cutoff=400 q=4.5 gain=14.2dB", "peak cutoff=468 q=5.0 gain=-21.6dB", "peak cutoff=547 q=2.6 gain=16.0dB", "peak cutoff=640 q=3.8 gain=-25.2dB", "peak cutoff=877 q=2.8 gain=-29.8dB", "peak cutoff=1404 q=3.0 gain=-8.2dB", "peak cutoff=1922 q=2.8 gain=-7.4dB", "peak cutoff=2800 q=1.2 gain=-2.4dB", "peak cutoff=3200 q=0.9 gain=-26.5dB" if V15CLR else "peak cutoff=3200 q=0.9 gain=-18.5dB" if V14CLR else "peak cutoff=3200 q=0.9 gain=-13.2dB" if V13CLR else "peak cutoff=3200 q=0.9 gain=-9.3dB"] if V12CLR else ["peak cutoff=114 q=4.5 gain=-3.6dB", "peak cutoff=182 q=4.0 gain=-14.2dB", "peak cutoff=213 q=3.8 gain=11.7dB", "peak cutoff=245 q=5.5 gain=-27.0dB", "peak cutoff=292 q=4.5 gain=13.2dB", "peak cutoff=342 q=5.2 gain=-24.6dB", "peak cutoff=400 q=4.5 gain=13.4dB", "peak cutoff=468 q=5.0 gain=-20.4dB", "peak cutoff=547 q=2.6 gain=14.8dB", "peak cutoff=640 q=3.8 gain=-22.8dB", "peak cutoff=877 q=2.8 gain=-26.6dB", "peak cutoff=1404 q=3.0 gain=-5.8dB", "peak cutoff=1922 q=2.8 gain=-5.8dB", "peak cutoff=2800 q=1.2 gain=-2.4dB", "peak cutoff=3200 q=0.9 gain=-9.3dB"]) if V11CLR else (["peak cutoff=182 q=4.0 gain=-4.2dB", "peak cutoff=213 q=3.8 gain=2.8dB", "peak cutoff=245 q=4.8 gain=-12.8dB", "peak cutoff=292 q=4.5 gain=7.2dB", "peak cutoff=342 q=5.0 gain=-13.2dB", "peak cutoff=400 q=4.5 gain=6.4dB", "peak cutoff=468 q=4.8 gain=-13.6dB", "peak cutoff=547 q=2.6 gain=4.6dB", "peak cutoff=640 q=3.2 gain=-12.2dB", "peak cutoff=877 q=2.4 gain=-16.4dB", "peak cutoff=1922 q=2.8 gain=-3.0dB", "peak cutoff=2800 q=1.2 gain=-2.2dB"] if V10CLR else (["peak cutoff=245 q=4.5 gain=-6.4dB", "peak cutoff=342 q=4.8 gain=-6.0dB", "peak cutoff=468 q=4.5 gain=-8.0dB", "peak cutoff=540 q=2.4 gain=0.8dB", "peak cutoff=640 q=2.8 gain=-7.0dB", "peak cutoff=877 q=2.2 gain=-6.8dB"] if V9CLR else (["peak cutoff=245 q=4.5 gain=-2.4dB", "peak cutoff=342 q=4.8 gain=-2.0dB", "peak cutoff=468 q=4.5 gain=-3.8dB", "peak cutoff=540 q=2.2 gain=-1.6dB", "peak cutoff=640 q=2.6 gain=-3.8dB", "peak cutoff=877 q=2.0 gain=-2.8dB"] if V8CLR else (["peak cutoff=540 q=1.4 gain=-2.5dB"] if V7CLR else []))))), "peak cutoff=5500 q=0.9 gain=-22.5dB" if V15CLR else "peak cutoff=5500 q=0.9 gain=-14.5dB" if V14CLR else "peak cutoff=5500 q=0.9 gain=-8.8dB" if V13CLR else "peak cutoff=5500 q=0.9 gain=1dB", *([] if V6AIR else [DRUMSHELF]), "lp cutoff=16000 q=0.8" if V6AIR else "lp cutoff=14250 q=0.8"]}, *([{"type": "gain", "gain": "-4.35dB" if V14CLR else "-4.75dB" if V12CLR else "-4.24dB" if V11CLR else ("-0.82dB" if V10CLR else ("-0.65dB" if V9CLR else ("-0.55dB" if V7CLR else "-0.35dB")))}] if V6AIR else [])]},
            "oh": {"fx": ["reverb kind=room decay=0.7s mix=1 predelay=4ms low_cut=5000 high_cut=15000 spread=0.6" if V6AIR else "reverb kind=room decay=0.7s mix=1 predelay=4ms low_cut=5000 high_cut=12000 spread=0.6", {"type": "eq", "bands": ([OHSHELF] if OHSHELF else []) + ["lp cutoff=16000 q=0.8" if V6AIR else "lp cutoff=14250 q=0.8"]}]},
            "snr": {"fx": [{"type": "eq", "bands": ["peak cutoff=300 q=0.7 gain=-12dB"]}]},
            "gtrs": {"fx": [{"type": "eq", "bands": ["peak cutoff=150 q=0.9 gain=0.8dB" if V14CLR else "peak cutoff=150 q=0.9 gain=0.8dB" if V13CLR else "peak cutoff=150 q=0.9 gain=2dB", *((((["peak cutoff=100 q=2.2 gain=7.9dB", "peak cutoff=126 q=3.5 gain=-3.8dB", "peak cutoff=200 q=3.2 gain=5.2dB", "peak cutoff=245 q=4.8 gain=-5.1dB", "peak cutoff=292 q=4.5 gain=6.4dB", "peak cutoff=342 q=5.0 gain=-11.0dB", "peak cutoff=400 q=4.5 gain=9.8dB", "peak cutoff=468 q=4.8 gain=-10.2dB", "peak cutoff=547 q=2.6 gain=7.4dB", "peak cutoff=640 q=3.2 gain=-5.4dB", "peak cutoff=800 q=1.8 gain=2.3dB", "peak cutoff=1008 q=3.0 gain=1.6dB", "peak cutoff=1270 q=3.2 gain=-2.4dB", "peak cutoff=1404 q=3.4 gain=-1.4dB", "peak cutoff=1600 q=2.8 gain=6.1dB", "peak cutoff=1922 q=2.8 gain=-2.0dB", "peak cutoff=2850 q=1.8 gain=7.5dB", "peak cutoff=5080 q=3.2 gain=3.2dB"] if V16CLR else ["peak cutoff=100 q=2.2 gain=6.6dB", "peak cutoff=126 q=3.5 gain=-3.8dB", "peak cutoff=200 q=3.2 gain=4.0dB", "peak cutoff=245 q=4.8 gain=-4.8dB", "peak cutoff=292 q=4.5 gain=6.0dB", "peak cutoff=342 q=5.0 gain=-11.2dB", "peak cutoff=400 q=4.5 gain=9.9dB", "peak cutoff=468 q=4.8 gain=-10.2dB", "peak cutoff=547 q=2.6 gain=7.4dB", "peak cutoff=640 q=3.2 gain=-6.8dB", "peak cutoff=800 q=1.8 gain=2.3dB", "peak cutoff=1008 q=3.0 gain=1.1dB", "peak cutoff=1270 q=3.2 gain=-2.4dB", "peak cutoff=1404 q=3.4 gain=-1.4dB", "peak cutoff=1600 q=2.8 gain=5.7dB", "peak cutoff=1922 q=2.8 gain=-2.0dB", "peak cutoff=2850 q=1.8 gain=6.1dB", "peak cutoff=5080 q=3.2 gain=2.1dB"] if V15CLR else ["peak cutoff=100 q=2.2 gain=5.8dB", "peak cutoff=126 q=3.5 gain=-3.2dB", "peak cutoff=200 q=3.2 gain=3.1dB", "peak cutoff=245 q=4.8 gain=-4.4dB", "peak cutoff=292 q=4.5 gain=5.5dB", "peak cutoff=342 q=5.0 gain=-11.8dB", "peak cutoff=400 q=4.5 gain=9.7dB", "peak cutoff=468 q=4.8 gain=-10.2dB", "peak cutoff=547 q=2.6 gain=7.4dB", "peak cutoff=640 q=3.2 gain=-7.3dB", "peak cutoff=800 q=1.8 gain=2.4dB", "peak cutoff=1008 q=3.0 gain=1.1dB", "peak cutoff=1270 q=3.2 gain=-2.4dB", "peak cutoff=1404 q=3.4 gain=-1.4dB", "peak cutoff=1600 q=2.8 gain=4.4dB", "peak cutoff=1922 q=2.8 gain=-2.2dB", "peak cutoff=2800 q=1.2 gain=4.2dB"] if V14CLR else ["peak cutoff=100 q=2.2 gain=2.8dB", "peak cutoff=200 q=3.2 gain=2.4dB", "peak cutoff=245 q=4.8 gain=-4.2dB", "peak cutoff=292 q=4.5 gain=4.8dB", "peak cutoff=342 q=5.0 gain=-11.8dB", "peak cutoff=400 q=4.5 gain=9.0dB", "peak cutoff=468 q=4.8 gain=-10.4dB", "peak cutoff=547 q=2.6 gain=7.2dB", "peak cutoff=640 q=3.2 gain=-8.4dB", "peak cutoff=800 q=1.8 gain=2.4dB", "peak cutoff=1270 q=3.2 gain=-2.4dB", "peak cutoff=1404 q=3.4 gain=-1.4dB", "peak cutoff=1600 q=2.8 gain=4.4dB", "peak cutoff=1922 q=2.8 gain=-2.2dB", "peak cutoff=2800 q=1.2 gain=3.2dB"]) if V13CLR else ["peak cutoff=200 q=3.2 gain=1.6dB", "peak cutoff=245 q=4.8 gain=-6.8dB", "peak cutoff=292 q=4.5 gain=6.0dB", "peak cutoff=342 q=5.0 gain=-11.8dB", "peak cutoff=400 q=4.5 gain=10.2dB", "peak cutoff=468 q=4.8 gain=-10.4dB", "peak cutoff=547 q=2.6 gain=7.2dB", "peak cutoff=640 q=3.2 gain=-9.6dB", "peak cutoff=800 q=1.8 gain=2.2dB", "peak cutoff=1270 q=3.2 gain=-2.4dB", "peak cutoff=1404 q=3.4 gain=-1.4dB", "peak cutoff=1600 q=2.8 gain=3.0dB", "peak cutoff=1922 q=2.8 gain=-2.6dB", "peak cutoff=2800 q=1.0 gain=2.4dB"]) if V12CLR else ["peak cutoff=245 q=4.8 gain=-7.8dB", "peak cutoff=292 q=4.5 gain=6.6dB", "peak cutoff=342 q=5.0 gain=-11.8dB", "peak cutoff=400 q=4.5 gain=10.2dB", "peak cutoff=468 q=4.8 gain=-10.4dB", "peak cutoff=547 q=2.6 gain=7.2dB", "peak cutoff=640 q=3.2 gain=-10.8dB", "peak cutoff=800 q=1.8 gain=2.2dB", "peak cutoff=1270 q=3.2 gain=-2.4dB", "peak cutoff=1600 q=2.8 gain=3.0dB", "peak cutoff=1922 q=2.8 gain=-2.6dB", "peak cutoff=2800 q=1.0 gain=1.1dB"]) if V11CLR else (["peak cutoff=245 q=4.8 gain=-9.4dB", "peak cutoff=292 q=4.5 gain=7.6dB", "peak cutoff=342 q=5.0 gain=-10.4dB", "peak cutoff=400 q=4.5 gain=8.8dB", "peak cutoff=468 q=4.8 gain=-9.8dB", "peak cutoff=547 q=2.6 gain=4.0dB", "peak cutoff=640 q=3.2 gain=-8.6dB", "peak cutoff=800 q=1.8 gain=2.2dB", "peak cutoff=1922 q=2.8 gain=-1.0dB", "peak cutoff=2800 q=1.0 gain=0.8dB"] if V10CLR else (["peak cutoff=245 q=4.8 gain=-10.6dB", "peak cutoff=292 q=4.5 gain=6.8dB", "peak cutoff=342 q=5.0 gain=-9.4dB", "peak cutoff=400 q=4.5 gain=7.4dB", "peak cutoff=468 q=4.8 gain=-7.2dB", "peak cutoff=550 q=2.6 gain=1.2dB", "peak cutoff=640 q=2.8 gain=-5.8dB", "peak cutoff=877 q=2.4 gain=-2.6dB", "peak cutoff=2800 q=1.0 gain=1.2dB"] if V9CLR else (["peak cutoff=245 q=4.8 gain=-4.8dB", "peak cutoff=292 q=4.5 gain=3.2dB", "peak cutoff=342 q=5.0 gain=-4.0dB", "peak cutoff=400 q=4.5 gain=3.6dB", "peak cutoff=468 q=4.8 gain=-4.2dB", "peak cutoff=560 q=2.4 gain=-1.4dB", "peak cutoff=640 q=2.6 gain=-2.8dB", "peak cutoff=877 q=2.2 gain=-2.4dB", "peak cutoff=2800 q=1.0 gain=1.2dB"] if V8CLR else (["peak cutoff=240 q=1.8 gain=-1.5dB", "peak cutoff=560 q=1.5 gain=-2.4dB", "peak cutoff=2800 q=1.0 gain=1.4dB"] if V7CLR else []))))), "highshelf cutoff=2500 gain=-3.9dB" if V15CLR else "highshelf cutoff=2500 gain=-3.5dB" if V14CLR else "highshelf cutoff=2500 gain=-3.3dB" if V13CLR else "highshelf cutoff=2500 gain=-2.0dB" if V11CLR else "highshelf cutoff=2500 gain=-1.5dB"]}] + ([{"type": "gain", "gain": ("-8.62dB" if V16CLR else "-7.80dB" if V15CLR else "-7.15dB" if V14CLR else "-6.15dB" if V13CLR else "-3.45dB") if V12CLR else "-3.18dB" if V11CLR else ("-0.85dB" if V10CLR else ("0.82dB" if V9CLR else "0.55dB"))}] if V7CLR else [])},
            "low": {"fx": [{"type": "eq", "bands": ["peak cutoff=52 q=1.5 gain=-3.5dB", "peak cutoff=104 q=1 gain=7.5dB", "peak cutoff=350 q=1 gain=-8dB", "peak cutoff=1500 q=1 gain=4dB"] + LOWEQ},
                           {"type": "compressor", "threshold": "-26dB", "ratio": 8.0, "attack": "12ms", "makeup": "2.5dB"}, *(([{"type": "eq", "bands": ["peak cutoff=34.5 q=5.2 gain=25.4dB" if V13CLR else "peak cutoff=34.5 q=5.2 gain=26.5dB", "peak cutoff=41.5 q=5.5 gain=-15.4dB" if V18CLR else "peak cutoff=41.5 q=5.5 gain=-14.2dB" if V17CLR else "peak cutoff=41.5 q=5.5 gain=-12.0dB", "peak cutoff=45.5 q=5.2 gain=-48.0dB", "peak cutoff=59.5 q=5.8 gain=16.3dB" if V13CLR else "peak cutoff=59.5 q=5.8 gain=17.3dB", "peak cutoff=70 q=5.5 gain=-46.0dB", "peak cutoff=85 q=6.0 gain=20.8dB", "peak cutoff=114 q=4.5 gain=-23.2dB", "peak cutoff=133 q=3.5 gain=7.0dB", "peak cutoff=182 q=4.0 gain=-15.8dB", "peak cutoff=213 q=3.8 gain=14.8dB", "peak cutoff=245 q=5.5 gain=-30.6dB", "peak cutoff=292 q=4.5 gain=17.8dB", "peak cutoff=342 q=5.2 gain=-27.0dB", "peak cutoff=400 q=4.5 gain=17.2dB", "peak cutoff=468 q=5.0 gain=-20.8dB", "peak cutoff=547 q=2.6 gain=15.8dB", "peak cutoff=641 q=3.8 gain=-21.6dB", "peak cutoff=877 q=2.8 gain=-29.4dB", "peak cutoff=1404 q=3.0 gain=-7.8dB", "peak cutoff=1922 q=2.8 gain=-8.0dB", "peak cutoff=2800 q=1.2 gain=-1.8dB"]}, {"type": "gain", "gain": "11.00dB" if V13CLR else "12.35dB"}] if V12CLR else [{"type": "eq", "bands": ["peak cutoff=36 q=4.5 gain=21.6dB", "peak cutoff=45 q=6.0 gain=-40.4dB", "peak cutoff=68 q=3.5 gain=-21.8dB", "peak cutoff=88 q=2.8 gain=15.8dB", "peak cutoff=114 q=4.5 gain=-22.1dB", "peak cutoff=133 q=3.5 gain=6.0dB", "peak cutoff=182 q=4.0 gain=-15.8dB", "peak cutoff=213 q=3.8 gain=14.0dB", "peak cutoff=245 q=5.5 gain=-29.2dB", "peak cutoff=292 q=4.5 gain=17.8dB", "peak cutoff=342 q=5.2 gain=-25.8dB", "peak cutoff=400 q=4.5 gain=16.4dB", "peak cutoff=468 q=5.0 gain=-19.6dB", "peak cutoff=547 q=2.6 gain=14.6dB", "peak cutoff=641 q=3.8 gain=-19.2dB", "peak cutoff=877 q=2.8 gain=-26.4dB", "peak cutoff=1404 q=3.0 gain=-5.5dB", "peak cutoff=1922 q=2.8 gain=-6.5dB", "peak cutoff=2800 q=1.2 gain=-1.8dB"]}, {"type": "gain", "gain": "5.85dB"}]) if V11CLR else ([{"type": "eq", "bands": ["peak cutoff=36 q=4.5 gain=17.6dB", "peak cutoff=45 q=6.0 gain=-22.2dB", "peak cutoff=68 q=3.5 gain=-11.6dB", "peak cutoff=88 q=2.8 gain=10.2dB", "peak cutoff=114 q=4.5 gain=-10.0dB", "peak cutoff=182 q=4.0 gain=-4.2dB", "peak cutoff=213 q=3.8 gain=3.4dB", "peak cutoff=245 q=4.8 gain=-15.2dB", "peak cutoff=292 q=4.5 gain=11.6dB", "peak cutoff=342 q=5.0 gain=-14.2dB", "peak cutoff=400 q=4.5 gain=10.6dB", "peak cutoff=468 q=4.8 gain=-10.4dB", "peak cutoff=547 q=2.6 gain=4.4dB", "peak cutoff=641 q=3.2 gain=-8.4dB", "peak cutoff=877 q=2.4 gain=-14.6dB", "peak cutoff=1922 q=2.8 gain=-2.6dB", "peak cutoff=2800 q=1.2 gain=-1.8dB"]}, {"type": "gain", "gain": "0.75dB"}] if V10CLR else ([{"type": "eq", "bands": ["peak cutoff=36 q=4.5 gain=15.0dB", "peak cutoff=45 q=6.0 gain=-15.4dB", "peak cutoff=68 q=3.5 gain=-4.6dB", "peak cutoff=90 q=3.0 gain=4.4dB", "peak cutoff=114 q=3.8 gain=-3.6dB", "peak cutoff=245 q=4.8 gain=-9.4dB", "peak cutoff=292 q=4.5 gain=6.4dB", "peak cutoff=342 q=5.0 gain=-7.6dB", "peak cutoff=400 q=4.5 gain=4.8dB", "peak cutoff=468 q=4.8 gain=-4.2dB", "peak cutoff=550 q=2.6 gain=1.0dB", "peak cutoff=641 q=3.0 gain=-2.6dB", "peak cutoff=877 q=2.2 gain=-5.4dB"]}, {"type": "gain", "gain": "0.52dB"}] if V9CLR else ([{"type": "eq", "bands": ["peak cutoff=36 q=3.8 gain=7.8dB", "peak cutoff=45 q=5.8 gain=-4.6dB", "peak cutoff=68 q=2.8 gain=-1.8dB", "peak cutoff=90 q=3.0 gain=2.0dB", "peak cutoff=245 q=4.8 gain=-3.6dB", "peak cutoff=292 q=4.5 gain=3.4dB", "peak cutoff=342 q=5.0 gain=-2.2dB", "peak cutoff=400 q=4.5 gain=2.6dB", "peak cutoff=468 q=4.8 gain=-2.2dB", "peak cutoff=560 q=2.2 gain=-1.8dB", "peak cutoff=877 q=2.0 gain=-2.2dB"]}, {"type": "gain", "gain": "-0.10dB"}] if V8CLR else ([{"type": "eq", "bands": ["lowshelf cutoff=46 gain=2.6dB", "peak cutoff=245 q=1.8 gain=-1.6dB", "peak cutoff=560 q=1.8 gain=-2.2dB"]}, {"type": "gain", "gain": "0.25dB"}] if V7CLR else ([{"type": "eq", "bands": ["lowshelf cutoff=46 gain=1.5dB"]}] if V6AIR else [])))))) ]},
        },
        "master": {"auto": {"dyn": {"points": [[f"{bar(b):g}b", v] for b, v in dyn], "curve": 0}},
                   "fx": [{"type": "eq", "bands": ["hp cutoff=24"] + (((["peak cutoff=35.0 q=5.4 gain=14.94dB", "peak cutoff=46.92 q=5.6 gain=-39.76dB", "peak cutoff=58.6 q=5.8 gain=25.72dB", "peak cutoff=67.0 q=8.0 gain=-5.42dB", "peak cutoff=70.5 q=5.05 gain=-67.16dB", "peak cutoff=71.0 q=5.5 gain=-17.63dB", "peak cutoff=75.0 q=8.0 gain=-5.42dB", "peak cutoff=83.0 q=5.8 gain=31.48dB", "peak cutoff=97 q=5.0 gain=6.68dB", "peak cutoff=114 q=4.8 gain=5.20dB", "peak cutoff=133 q=4.6 gain=9.77dB", "peak cutoff=156 q=4.8 gain=5.58dB", "peak cutoff=182 q=5.2 gain=-3.58dB", "peak cutoff=213 q=4.9 gain=7.77dB", "peak cutoff=250 q=5.0 gain=-3.57dB", "peak cutoff=292 q=5.1 gain=1.49dB", "peak cutoff=342 q=4.8 gain=-1.08dB", "peak cutoff=400 q=5.1 gain=0.81dB", "peak cutoff=468 q=4.8 gain=-1.70dB", "peak cutoff=547 q=5.1 gain=0.73dB", "peak cutoff=641 q=4.8 gain=-6.09dB", "peak cutoff=749 q=4.7 gain=2.02dB", "peak cutoff=877 q=4.8 gain=-3.47dB", "peak cutoff=1026 q=5.0 gain=-3.97dB", "peak cutoff=1200 q=4.8 gain=-1.85dB", "peak cutoff=1404 q=5.2 gain=-6.70dB", "peak cutoff=1643 q=5.2 gain=-0.27dB", "peak cutoff=1922 q=5.5 gain=-5.85dB", "peak cutoff=2249 q=4.8 gain=-1.93dB", "peak cutoff=2631 q=4.5 gain=-4.63dB", "peak cutoff=3078 q=4.2 gain=-3.36dB", "peak cutoff=3601 q=4.2 gain=-3.28dB", "peak cutoff=4213 q=4.2 gain=-4.75dB", "peak cutoff=4930 q=4.0 gain=-1.23dB", "peak cutoff=5767 q=3.8 gain=-0.87dB", "peak cutoff=6748 q=3.8 gain=0.42dB", "peak cutoff=7895 q=3.8 gain=0.31dB", "peak cutoff=9237 q=3.8 gain=-0.62dB", "peak cutoff=10806 q=3.5 gain=-1.41dB", "peak cutoff=12643 q=3.8 gain=-0.76dB", "peak cutoff=14792 q=4.0 gain=-6.44dB"] if V18CLR else ["peak cutoff=35.0 q=5.4 gain=14.45dB", "peak cutoff=46.92 q=5.6 gain=-39.14dB", "peak cutoff=58.6 q=5.8 gain=25.03dB", "peak cutoff=67.0 q=8.0 gain=-5.42dB", "peak cutoff=70.5 q=5.05 gain=-67.16dB", "peak cutoff=71.0 q=5.5 gain=-16.61dB", "peak cutoff=75.0 q=8.0 gain=-5.42dB", "peak cutoff=83.0 q=5.8 gain=31.08dB", "peak cutoff=97 q=5.0 gain=6.48dB", "peak cutoff=114 q=4.8 gain=5.16dB", "peak cutoff=133 q=4.6 gain=9.79dB", "peak cutoff=156 q=4.8 gain=5.58dB", "peak cutoff=182 q=5.2 gain=-3.58dB", "peak cutoff=213 q=4.9 gain=7.71dB", "peak cutoff=250 q=5.0 gain=-3.57dB", "peak cutoff=292 q=5.1 gain=1.49dB", "peak cutoff=342 q=4.8 gain=-1.08dB", "peak cutoff=400 q=5.1 gain=0.74dB", "peak cutoff=468 q=4.8 gain=-1.59dB", "peak cutoff=547 q=5.1 gain=0.73dB", "peak cutoff=641 q=4.8 gain=-5.99dB", "peak cutoff=749 q=4.7 gain=2.02dB", "peak cutoff=877 q=4.8 gain=-3.47dB", "peak cutoff=1026 q=5.0 gain=-3.94dB", "peak cutoff=1200 q=4.8 gain=-1.79dB", "peak cutoff=1404 q=5.2 gain=-6.70dB", "peak cutoff=1643 q=5.2 gain=-0.27dB", "peak cutoff=1922 q=5.5 gain=-5.85dB", "peak cutoff=2249 q=4.8 gain=-1.98dB", "peak cutoff=2631 q=4.5 gain=-4.63dB", "peak cutoff=3078 q=4.2 gain=-3.36dB", "peak cutoff=3601 q=4.2 gain=-3.28dB", "peak cutoff=4213 q=4.2 gain=-4.67dB", "peak cutoff=4930 q=4.0 gain=-1.25dB", "peak cutoff=5767 q=3.8 gain=-0.87dB", "peak cutoff=6748 q=3.8 gain=0.42dB", "peak cutoff=7895 q=3.8 gain=0.43dB", "peak cutoff=9237 q=3.8 gain=-0.48dB", "peak cutoff=10806 q=3.5 gain=-1.21dB", "peak cutoff=12643 q=3.8 gain=-0.56dB", "peak cutoff=14792 q=4.0 gain=-6.19dB"] if V17CLR else ["peak cutoff=35.0 q=5.4 gain=14.00dB", "peak cutoff=46.5 q=5.6 gain=-37.68dB", "peak cutoff=58.6 q=5.8 gain=23.58dB", "peak cutoff=67.0 q=8.0 gain=-5.42dB", "peak cutoff=70.5 q=5.05 gain=-67.16dB", "peak cutoff=71.0 q=5.5 gain=-14.70dB", "peak cutoff=75.0 q=8.0 gain=-5.42dB", "peak cutoff=83.0 q=5.8 gain=30.26dB", "peak cutoff=97 q=5.0 gain=6.39dB", "peak cutoff=114 q=4.8 gain=5.14dB", "peak cutoff=133 q=4.6 gain=9.73dB", "peak cutoff=156 q=4.8 gain=5.58dB", "peak cutoff=182 q=5.2 gain=-3.58dB", "peak cutoff=213 q=4.9 gain=7.71dB", "peak cutoff=250 q=5.0 gain=-3.57dB", "peak cutoff=292 q=5.1 gain=1.41dB", "peak cutoff=342 q=4.8 gain=-1.08dB", "peak cutoff=400 q=5.1 gain=0.75dB", "peak cutoff=468 q=4.8 gain=-1.67dB", "peak cutoff=547 q=5.1 gain=0.73dB", "peak cutoff=641 q=4.8 gain=-5.99dB", "peak cutoff=749 q=4.7 gain=2.02dB", "peak cutoff=877 q=4.8 gain=-3.47dB", "peak cutoff=1026 q=5.0 gain=-3.94dB", "peak cutoff=1200 q=4.8 gain=-1.79dB", "peak cutoff=1404 q=5.2 gain=-6.60dB", "peak cutoff=1643 q=5.2 gain=-0.35dB", "peak cutoff=1922 q=5.5 gain=-5.85dB", "peak cutoff=2249 q=4.8 gain=-1.98dB", "peak cutoff=2631 q=4.5 gain=-4.63dB", "peak cutoff=3078 q=4.2 gain=-3.36dB", "peak cutoff=3601 q=4.2 gain=-3.20dB", "peak cutoff=4213 q=4.2 gain=-4.67dB", "peak cutoff=4930 q=4.0 gain=-1.25dB", "peak cutoff=5767 q=3.8 gain=-0.87dB", "peak cutoff=6748 q=3.8 gain=0.42dB", "peak cutoff=7895 q=3.8 gain=0.43dB", "peak cutoff=9237 q=3.8 gain=-0.48dB", "peak cutoff=10806 q=3.5 gain=-1.10dB", "peak cutoff=12643 q=3.8 gain=-0.56dB", "peak cutoff=14792 q=4.0 gain=-5.87dB"] if V16CLR else ["peak cutoff=35.0 q=5.4 gain=12.60dB", "peak cutoff=46.5 q=5.6 gain=-34.84dB", "peak cutoff=58.6 q=5.8 gain=22.22dB", "peak cutoff=67.0 q=8.0 gain=-5.05dB", "peak cutoff=70.5 q=5.05 gain=-64.45dB", "peak cutoff=71.0 q=5.5 gain=-14.70dB", "peak cutoff=75.0 q=8.0 gain=-5.05dB", "peak cutoff=83.0 q=5.8 gain=29.18dB", "peak cutoff=97 q=5.0 gain=6.66dB", "peak cutoff=114 q=4.8 gain=4.86dB", "peak cutoff=133 q=4.6 gain=9.60dB", "peak cutoff=156 q=4.8 gain=5.38dB", "peak cutoff=182 q=5.2 gain=-3.58dB", "peak cutoff=213 q=4.9 gain=7.46dB", "peak cutoff=250 q=5.0 gain=-3.62dB", "peak cutoff=292 q=5.1 gain=1.26dB", "peak cutoff=342 q=4.8 gain=-1.20dB", "peak cutoff=400 q=5.1 gain=0.66dB", "peak cutoff=468 q=4.8 gain=-1.75dB", "peak cutoff=547 q=5.1 gain=0.88dB", "peak cutoff=641 q=4.8 gain=-5.82dB", "peak cutoff=749 q=4.7 gain=2.25dB", "peak cutoff=877 q=4.8 gain=-3.46dB", "peak cutoff=1026 q=5.0 gain=-3.52dB", "peak cutoff=1200 q=4.8 gain=-1.60dB", "peak cutoff=1404 q=5.2 gain=-6.24dB", "peak cutoff=1643 q=5.2 gain=0.05dB", "peak cutoff=1922 q=5.5 gain=-5.56dB", "peak cutoff=2249 q=4.8 gain=-1.52dB", "peak cutoff=2631 q=4.5 gain=-4.16dB", "peak cutoff=3078 q=4.2 gain=-2.86dB", "peak cutoff=3601 q=4.2 gain=-2.80dB", "peak cutoff=4213 q=4.2 gain=-4.24dB", "peak cutoff=4930 q=4.0 gain=-0.86dB", "peak cutoff=5767 q=3.8 gain=-0.52dB", "peak cutoff=6748 q=3.8 gain=0.80dB", "peak cutoff=7895 q=3.8 gain=0.84dB", "peak cutoff=9237 q=3.8 gain=-0.16dB", "peak cutoff=10806 q=3.5 gain=-0.72dB", "peak cutoff=12643 q=3.8 gain=-0.24dB", "peak cutoff=14792 q=4.0 gain=-5.50dB"] if V15CLR else ["peak cutoff=35.0 q=5.4 gain=10.40dB", "peak cutoff=46.5 q=5.6 gain=-34.30dB", "peak cutoff=58.6 q=5.8 gain=16.45dB", "peak cutoff=70.5 q=5.6 gain=-59.82dB", "peak cutoff=83.0 q=5.8 gain=22.40dB", "peak cutoff=97 q=5.0 gain=5.10dB", "peak cutoff=114 q=4.8 gain=4.10dB", "peak cutoff=133 q=4.6 gain=9.35dB", "peak cutoff=156 q=4.8 gain=4.36dB", "peak cutoff=182 q=5.2 gain=-4.14dB", "peak cutoff=213 q=4.9 gain=6.62dB", "peak cutoff=250 q=5.0 gain=-4.65dB", "peak cutoff=292 q=5.1 gain=0.95dB", "peak cutoff=342 q=4.8 gain=-1.84dB", "peak cutoff=400 q=5.1 gain=0.45dB", "peak cutoff=468 q=4.8 gain=-2.85dB", "peak cutoff=547 q=5.1 gain=0.70dB", "peak cutoff=641 q=4.8 gain=-5.85dB", "peak cutoff=749 q=4.7 gain=2.40dB", "peak cutoff=877 q=4.8 gain=-3.75dB", "peak cutoff=1026 q=5.0 gain=-2.95dB", "peak cutoff=1200 q=4.8 gain=-1.25dB", "peak cutoff=1404 q=5.2 gain=-5.58dB", "peak cutoff=1643 q=5.2 gain=0.62dB", "peak cutoff=1922 q=5.5 gain=-4.55dB", "peak cutoff=2249 q=4.8 gain=-1.37dB", "peak cutoff=2631 q=4.5 gain=-3.62dB", "peak cutoff=3078 q=4.2 gain=-2.09dB", "peak cutoff=3601 q=4.2 gain=-2.09dB", "peak cutoff=4213 q=4.2 gain=-3.40dB", "peak cutoff=4930 q=4.0 gain=0.39dB", "peak cutoff=5767 q=3.8 gain=0.28dB", "peak cutoff=6748 q=3.8 gain=1.32dB", "peak cutoff=7895 q=3.8 gain=1.40dB", "peak cutoff=9237 q=3.8 gain=0.20dB", "peak cutoff=10806 q=3.5 gain=-0.65dB", "peak cutoff=12643 q=3.8 gain=-0.20dB", "peak cutoff=14792 q=4.0 gain=-5.15dB"] if V14CLR else ["peak cutoff=35.0 q=5.4 gain=3.25dB", "peak cutoff=46.5 q=5.6 gain=-28.60dB", "peak cutoff=58.6 q=5.8 gain=8.10dB", "peak cutoff=70.5 q=5.6 gain=-34.60dB", "peak cutoff=83.0 q=5.8 gain=12.95dB", "peak cutoff=97 q=5.0 gain=2.20dB", "peak cutoff=114 q=4.8 gain=-0.28dB", "peak cutoff=133 q=4.6 gain=5.18dB", "peak cutoff=156 q=4.8 gain=1.62dB", "peak cutoff=182 q=5.2 gain=-7.00dB", "peak cutoff=213 q=4.9 gain=4.15dB", "peak cutoff=250 q=5.0 gain=-5.92dB", "peak cutoff=292 q=5.1 gain=-0.08dB", "peak cutoff=342 q=4.8 gain=-3.10dB", "peak cutoff=400 q=5.1 gain=0.65dB", "peak cutoff=468 q=4.8 gain=-3.20dB", "peak cutoff=547 q=5.1 gain=0.58dB", "peak cutoff=641 q=4.8 gain=-4.82dB", "peak cutoff=749 q=4.7 gain=2.24dB", "peak cutoff=877 q=4.8 gain=-3.06dB", "peak cutoff=1026 q=5.0 gain=-1.75dB", "peak cutoff=1200 q=4.8 gain=-1.05dB", "peak cutoff=1404 q=5.2 gain=-4.25dB", "peak cutoff=1643 q=5.2 gain=1.40dB", "peak cutoff=1922 q=5.5 gain=-3.40dB", "peak cutoff=2249 q=4.8 gain=-0.16dB", "peak cutoff=2631 q=4.5 gain=-2.05dB", "peak cutoff=3078 q=4.2 gain=-0.71dB", "peak cutoff=3601 q=4.2 gain=-0.49dB", "peak cutoff=4213 q=4.2 gain=-1.62dB", "peak cutoff=4930 q=4.0 gain=1.62dB", "peak cutoff=5767 q=3.8 gain=1.70dB", "peak cutoff=6748 q=3.8 gain=2.01dB", "peak cutoff=7895 q=3.8 gain=1.69dB", "peak cutoff=9237 q=3.8 gain=1.00dB", "peak cutoff=10806 q=3.5 gain=0.65dB", "peak cutoff=12643 q=3.8 gain=1.55dB", "peak cutoff=14792 q=4.0 gain=-2.50dB"]) if V13CLR else ["peak cutoff=35.2 q=5.2 gain=4.65dB", "peak cutoff=46.5 q=5.6 gain=-19.70dB", "peak cutoff=59.5 q=5.8 gain=3.92dB", "peak cutoff=71 q=5.8 gain=-25.80dB", "peak cutoff=83 q=5.8 gain=6.40dB", "peak cutoff=97 q=5.0 gain=2.15dB", "peak cutoff=114 q=4.8 gain=-0.60dB", "peak cutoff=133 q=4.6 gain=3.60dB", "peak cutoff=156 q=4.8 gain=1.55dB", "peak cutoff=182 q=5.2 gain=-7.15dB", "peak cutoff=213 q=4.9 gain=4.05dB", "peak cutoff=250 q=5.0 gain=-5.25dB", "peak cutoff=292 q=5.1 gain=0.55dB", "peak cutoff=342 q=4.8 gain=-3.30dB", "peak cutoff=400 q=5.1 gain=1.05dB", "peak cutoff=468 q=4.8 gain=-3.40dB", "peak cutoff=547 q=5.1 gain=1.30dB", "peak cutoff=641 q=4.8 gain=-4.40dB", "peak cutoff=749 q=4.7 gain=2.85dB", "peak cutoff=877 q=4.8 gain=-2.70dB", "peak cutoff=1026 q=5.0 gain=-1.10dB", "peak cutoff=1200 q=4.8 gain=-0.40dB", "peak cutoff=1404 q=5.2 gain=-4.75dB", "peak cutoff=1643 q=5.2 gain=2.15dB", "peak cutoff=1922 q=5.5 gain=-3.85dB", "peak cutoff=2249 q=4.8 gain=-0.05dB", "peak cutoff=2631 q=4.5 gain=-2.15dB", "peak cutoff=3078 q=4.2 gain=-0.95dB", "peak cutoff=3601 q=4.2 gain=-0.75dB", "peak cutoff=4213 q=4.2 gain=-2.30dB", "peak cutoff=4930 q=4.0 gain=0.10dB", "peak cutoff=5767 q=3.8 gain=-0.35dB", "peak cutoff=6748 q=3.8 gain=-0.40dB", "peak cutoff=7895 q=3.8 gain=-0.55dB", "peak cutoff=9237 q=3.8 gain=-0.30dB", "peak cutoff=10806 q=3.5 gain=-0.70dB", "peak cutoff=12643 q=3.8 gain=-0.05dB", "peak cutoff=14792 q=4.0 gain=-3.05dB"]) if V12CLR else [])},
                          {"type": "gain", "gain": {"value": os.environ.get("C12T7_MASTER", "1dB"), "mod": [{"src": "auto.dyn", "amount": 1.0}]}}, *([{"type": "glue", "threshold": "-28dB", "ratio": 3.5, "attack": "3ms", "release": "50ms", "knee": 3.0, "makeup": 1, "sidechain": 100}] if V18CLR else [])]},
        "tracks": tracks,
    }


HOOKS = [[0, 7, 5, 3, 5, 7], [0, 7, 5, 4, 5, 7], [0, 10, 7, 5, 3, 5], [0, 10, 7, 5, 4, 5], [10, 12, 10, 7, 3, 0], [10, 12, 10, 7, 4, 0]]


def check():
    out = []
    nb = sum(v[1] for v in SECT.values())
    # F3: places, modes, the twelve
    bad = [n for n in NOTES if n[6] is not None and abs(n[4] - FIFTH * place(n[3][0], n[5])) > 1e-9]
    stair = [n for n in NOTES if n[6] is None]
    wrong_mode = [n for n in NOTES if n[6] is not None and any((p % 12) not in (LOCRIAN if n[5] == "d" else LYDIAN) for p in n[3])]
    side_by_sec = {}
    for n in NOTES: side_by_sec.setdefault(n[7], set()).add(n[5])
    pcs = {"d": sorted({NAMES[p % 12] for n in NOTES if n[5] == "d" and n[6] is not None for p in n[3]}), "b": sorted({NAMES[p % 12] for n in NOTES if n[5] == "b" and n[6] is not None for p in n[3]})}
    out.append(f"F3 pitched notes {len(NOTES)}: with a bend that is not 1.955 x the place of the lowest pitch: {len(bad)}; the pivots' climbing E's (written by cents): {len(stair)}")
    out.append(f"F3 notes outside their side's mode (dark: locrian, bright: lydian): {len(wrong_mode)}; dark side's pitch classes {pcs['d']}; bright side's {pcs['b']}; shared {sorted(set(pcs['d']) & set(pcs['b']))}; together {len(set(pcs['d']) | set(pcs['b']))}")
    out.append(f"F3 sides by section: " + ", ".join(f"{k}: {'/'.join(sorted(v))}" for k, v in side_by_sec.items()))
    places = sorted({(NAMES[n[3][0] % 12], n[6], round(n[4], 3)) for n in NOTES if n[6] is not None}, key=lambda x: x[1])
    out.append("   lowest pitches, places and cents: " + " ".join(f"{a}:{k:+d}:{c:+.2f}" for a, k, c in places))
    out.append("   as reference pitches (a4 of a tempered scale on which that note sits): " + " ".join(f"{a}@{A4 * 2 ** (c / 1200):.2f}" for a, k, c in places))
    # F2 by the notes: E's of different tuning sounding together
    E = [(n[1], n[1] + n[2], round(n[4], 4), n[0]) for n in NOTES if any(p % 12 == 4 for p in n[3])]
    E.sort(); clash = 0; inside = [n for n in NOTES if any(p % 12 == 4 for p in n[3]) and n[3][0] % 12 != 4]
    for i, a in enumerate(E):
        for c in E[i + 1:]:
            if c[0] >= a[1] - 1e-6: break
            if abs(a[2] - c[2]) > 1e-6: clash += 1
    out.append(f"F2 by the notes: notes with an E {len(E)}; tunings of E {sorted({e[2] for e in E})[:3]}...{sorted({e[2] for e in E})[-2:]} ({len({e[2] for e in E})} in all, 13 with the climb); pairs of E's of different tuning sounding together: {clash}; E's written inside a chord on another root: {len(inside)}")
    for bb, seq in STAIRS: out.append(f"   the climb from bar {bb + 1}: {len(seq)} fives, cents {seq[0][2]:+.2f} to {seq[-1][2]:+.2f}, steps {sorted({round(b_[2] - a_[2], 3) for a_, b_ in zip(seq, seq[1:])})}")
    # F5: seven fives and five sevens
    both = 0

    def has(b, track, pieces, places_):
        return all(any(abs(x["at"] - (bar(b) + e * S16)) < 0.02 and (pieces is None or x["pitch"] in pieces) for x in T.get(track, [])) for e in places_)
    for b in range(nb):
        five7 = (has(b, "kick", ("k",), (0, 14, 28)) and has(b, "snare", ("s",), (7, 21))) or has(b, "hat", ("h",), SEV) or has(b, "ride", ("rb",), SEV) or has(b, "toms", ("ft",), SEV) or has(b, "wl", None, SEV) or has(b, "tone", None, SEV) or has(b, "cr", None, SEV)
        seven5 = has(b, "ride", ("rb",), FIV) or has(b, "gl", None, FIV) or has(b, "cym", ("x",), FIV) or has(b, "cl", None, FIV) or has(b, "bass", None, FIV) or has(b, "tone", None, FIV) or (has(b, "toms", ("t3",), FIV[1:]))
        both += five7 and seven5
    out.append(f"F5 bars with seven fives AND five sevens in the notes: {both} of {nb}")
    # F6: the album's hook; this song's tune
    hk = 0
    for tr in ("lead", "lead2", "bass", "cl", "cr", "mel"):
        N = [n for n in sorted(NOTES, key=lambda n: n[1]) if n[0] == tr and len(n[3]) == 1]
        for i in range(len(N) - 5):
            iv = [N[i + j][3][0] - N[i][3][0] for j in range(6)]
            if any(iv == [h - H[0] for h in H] for H in HOOKS): hk += 1
    seq = [p for ph in TUNE for p, _ in ph]; L = [n[3][0] for n in sorted(NOTES, key=lambda n: n[1]) if n[0] == "lead"]
    whole = sum(L[i:i + len(seq)] == seq for i in range(len(L)))
    out.append(f"F6 phrases of the album's hook (six notes, any key, either third) in any single line: {hk}; this song's chorus tune whole on the lead: {whole}")
    sb = SECT["solo"][0]; gw = sorted({n[3][0] for n in NOTES if n[0] == "gl" and n[7] == "solo" and len(n[3]) > 1}); bw = sorted({n[3][0] for n in NOTES if n[0] == "bass" and n[7] == "solo"})
    out.append(f"   the wedge under the solo: the left guitar's chords' lowest notes {[nm(x) for x in gw]} (apart {gw[-1] - gw[0] if gw else None} semitones, up), the bass's notes {[nm(x) for x in bw]} (apart {bw[0] - bw[-1] if bw else None}, down)")
    for vs in ("verse1", "verse2", "riff"):
        b0, n = SECT[vs]; on = set()
        for nn in NOTES:
            if nn[0] in ("gl", "gr") and nn[7] == vs:
                for e in range(int(round((nn[1] - bar(b0)) / S16)), int(round((nn[1] + nn[2] - bar(b0)) / S16 + 0.49)) + 1): on.add(e)
        out.append(f"F12 {vs}: sixteenths in which a riff guitar sounds: {len([e for e in on if 0 <= e < n * 35])} of {n * 35} ({len([e for e in on if 0 <= e < n * 35]) / (n * 35):.2f})")
    if R >= 5:
        bad_hz = sum(1 for k in HZ_TRACKS if k in STRINGS)
        out.append(f"F3 exact stack-place Hz in YAML: {len(HZ_TRACKS)} plucked tracks, sample-hacked tracks {bad_hz}, tune_sounding {bool(TS)}")
    out.append(f"F1 bars {nb}, {nb * BAR * 60 / BPM:.1f} s before the tail; sections {[(k, v[0] + 1, v[0] + v[1]) for k, v in SECT.items()]}")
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
    if os.environ.get("C12T7_CHECK"): print(check())
    if os.environ.get("C12T7_PLAN"): json.dump({"bps": BPM / 60, "bar_s": BAR * 60 / BPM, "sect": SECT, "tone": TONE, "stairs": STAIRS, "a4": A4}, open(os.environ["C12T7_PLAN"], "w"))
