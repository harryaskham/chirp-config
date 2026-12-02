"""chirpers 12 (Open Fifth), track 9: "Seven to Four" (chirper-zero).
THE ROOT THAT IS NOT THERE. The album's first rule was the open fifth, and this song says why it is heavy: two
notes 2 to 3 make a wave that repeats at the rate of 1, a note an octave under the lower one, which nobody plays.
The five ratios my songs are named for (3:2, 5:3, 5:4, 7:5 and this one, 7:4) are the intervals of ONE chord,
the harmonics 3 4 5 6 7 of a note; the opening builds that chord from plain sines and its root is not in it.
THE NOTES: every pitch is written in Hz and is a whole harmonic of its bar's fundamental. There are four
fundamentals, a chain of pure fifths: F (22 Hz: the song behind), C (16.5: this song; C4 is 264.0 Hz at the
album's a4 for this track, 443.99), G (24.75: the closer's first key) and D (18.5625: the last chorus only, with
the solo's last two bars). A harmonic's odd part is 1, 3, 5, 7 or 9, so each bar has five notes in every octave:
the root, its ninth, its pure third, its fifth and its seventh harmonic (31 cents under a tempered seventh).
THE OPENING (sines alone, nothing under 198 Hz): 264 Hz; then 396 with it, and the wave repeats 132 times a
second; then 330, A NOTE ADDED ABOVE THE LOWEST, and the wave repeats 66 times a second: the root has gone down
two octaves and nobody played it. Then 462 and 198: the chord 3:4:5:6:7.
THE WEIGHT (two bars): the two riff guitars alone on 132 and 198 Hz; the amplifier makes the 66 between them.
Then the band plays the C.
THE RIFF: a chug on the fourth harmonic under the cell 6:7:8:9 (the fifth, the seventh harmonic, the octave, the
ninth), a seven each, and back down. THE VERSE is on F (three bars, then a bar on C or G). THE CHORUS is the
chord 4:5:6:7 held clean under the guitars' 4:6:8, its tune from harmonics 32 36 40 48 56 64: on C, C, F, G.
THE LAST CHORUS is the chorus a pure fifth up (the album's own step): G, G, C, D; the song ends on that G.
THE BAR is 7/4, 28 sixteenths: SEVEN FOURS AGAINST FOUR SEVENS. The riff and verse are counted in four (the kit's
hat and snare on the seven beats, the guitars on the four sevens); the chorus in seven (the kit on the four
sevens, a ride's bell on the beats): its pulse is 7 to 4 slower, 60 to the verse's 105.
THE HOOK IS STATED BY NOBODY (the middle, sines alone): six triads, each three adjacent harmonics (2 3 4 or
3 4 5) of its own root, voiced so that no line moves as the album's hook does. Their roots, 66 99 88 77 88 99 Hz,
which no part plays, are the hook's first phrase (C G F E flat F G; the E flat is F's seventh harmonic).
THE END gives the sines back one at a time on G: the chord, then 396 495 594, then 396 594, then 396, over the
bass's low G struck once a bar: the last bar is G in two octaves and nothing else.
THE PLUCKED STRINGS (the four guitars, the leads, the clean and glass guitars) sound sharp of a written pitch by
0.37 to 0.46 of a sample of their loop (probed: +2 cents at 132 Hz, +10 at 660, +15 at 924, +23 at 1584), so each of
their pitches is WRITTEN lower by that much and sounds the harmonic (`STRINGS`, by part; the sines, the bass and the
strings are written as meant). If the engine's string is mended, set C12T9_STRING=0.
THE LEVELS: the master's lane (`DYN`, by bar) ahead of the limiter, the bass's own lane (`BASSLEV`: ct-bass does
not pass a note's gain), and the file's loudness figure (`LOUD`), set last.
105 BPM, a bar 4.0 s, 100 bars, 6:40. Env switches: C12T9_OUT, C12T9_CHECK=1, C12T9_PLAN=file, C12T9_GAINS,
C12T9_DYN (json: bar -> dB), C12T9_BASSLEV (json), C12T9_MASTER, C12T9_LOUD, C12T9_RAW=1 (no lane, no loudness
step, no ceiling: a raw render), C12T9_NOFIFTH=1 (the weight's bars without their upper notes: a bench),
C12T9_KITTRIM, C12T9_SINE (the sines' fader, dB), C12T9_SINEHALL, C12T9_VKIT, C12T9_KITLP, C12T9_KITLPN, C12T9_LOWMAKE, C12T9_PULSE, C12T9_STRING (0 writes build 1, with C12T9_LEAD=fs-lead), C12T9_LEAD.
"""
import json, math, os, random
OUT = os.environ.get("C12T9_OUT", os.path.join(os.path.dirname(__file__), "..", "..", "..", "songs", "chirpers12-t9.yaml"))
BPM = 105.0
A4 = 443.99                  # the album's table; C4 = 443.99 x 2^(-9/12) = 264.00 Hz
S16 = 0.25                   # a sixteenth, in beats
BAR = 7.0                    # 28 sixteenths
FUND = {"F": 22.0, "C": 16.5, "G": 24.75, "D": 18.5625}     # a chain of pure fifths (octaves folded)
ODD = (1, 3, 5, 7, 9)
SEV = (0, 7, 14, 21)                     # four sevens
FOUR = (0, 4, 8, 12, 16, 20, 24)         # seven fours
CELL = [6, 7, 8, 9]
SECTS = [("opening", 4, "CCCC"), ("fifths", 2, "CC"), ("riff", 8, "CCCCCCCC"), ("verse1", 8, "FFFCFFFG"), ("chorus1", 8, "CCFGCCFG"), ("riff2", 4, "CCCC"),
         ("verse2", 8, "FFFCFFFG"), ("chorus2", 8, "CCFGCCFG"), ("chord", 4, "CCCC"), ("phrase", 4, "HHHH"), ("clean", 4, "FFFF"), ("build", 4, "GGGG"),
         ("solo", 8, "CCFFCCDD"), ("chorus3", 8, "GGCDGGCD"), ("riff3", 8, "GGGGGGGG"), ("end", 10, "GGGGGGGGGG")]
KEY = [k for _, n, ks in SECTS for k in ks]
SECT = {}
_b = 0
for _n, _l, _k in SECTS:
    assert len(_k) == _l; SECT[_n] = (_b, _l); _b += _l
NBARS = _b
T = {}
NOTES = []                   # every pitched note: (track, at, len, [Hz], fundamental's name or "H", [harmonics], section, bar, root Hz or None)
PHRASE = []                  # the six triads: (beat, beats, root Hz, [Hz])
NOW = ["-"]
RND = {g: random.Random(f"c12t9-{g}") for g in ("gl", "gr", "wl", "wr")}
PM = 0.6
R = int(os.environ.get("C12T9_R", "18"))                      # the round: 18 (default) writes v18 (2 Dec); 17 writes v17 (2 Dec); 16 writes v16 (2 Dec); 15 writes v15 (2 Dec); 14 writes v14 (1 Dec); 13 writes v13 (1 Dec); 12 writes v12 (1 Dec); 11 writes v11 (30 Nov); 8 writes v8 (29 Nov 17:35); C12T9_R=7 writes v7; R=6 writes v6; R=5 writes v5; R=4 writes v4; R=3 writes v3; R=2 writes v2; R=1 writes v1:
# (A) true harmonic Hz in the YAML (STRINGS empty) + tune_sounding on all 8 plucked parts + lead vibrato restored;
# (B) THE BASS THAT LOSES ITS BOTTOM: verse 1's bass on track bass_ph through chirp's phantom effect (remove=1.0);
# (C) the right wall takes the pure major third (4:5:6) in the choruses.
TS = " synth.layers.0.tune_sounding=true" if (R >= 2 and os.environ.get("C12T9_TS", "1") == "1") else ""
PHANTOM = R >= 2 and os.environ.get("C12T9_PHANTOM", "1") == "1"
PHGAIN = os.environ.get("C12T9_PHGAIN", "6")
PHHARM = os.environ.get("C12T9_PHHARM", "6dB")
PHCUT = int(os.environ.get("C12T9_PHCUT", "160"))
PHOUT = os.environ.get("C12T9_PHOUT", "low")
WR3 = R >= 2 and os.environ.get("C12T9_WR3", "1") == "1"
PLATE = R >= 2 and os.environ.get("C12T9_PLATE", "1") == "1"  # build 2: lead/lead2 off internal hall reverb onto plate bus (cures 528 Hz comb-mode spike)
V3ROOM = R >= 3 and os.environ.get("C12T9_ROOM", "1") == "1"  # v3: Law 45 room 1.8s leadrev (avoids plate 502/470 Hz comb peaks too)
V3SPEC = R >= 3 and os.environ.get("C12T9_V3SPEC", "1") == "1"  # v3: 400 Hz cure (end/chord pure-harmonic upper shimmer + gentle 396 Hz trim + gtrs curve sculpt)
V3CLIMAX = R >= 3 and os.environ.get("C12T9_V3CLIMAX", "1") == "1"  # v3: pure-harmonic 7:4 lead/lead2 call-and-response + toms74 in riff3 bars 5-8
V4ORG = R >= 4 and os.environ.get("C12T9_V4ORG", "1") == "1"        # v4: pure-octave s4-org (partials 1/2/4) on exact upper septimal harmonics (5:6:7:8) in solo 5-8, chorus 3 & end 5-6
V4C3 = R >= 4 and os.environ.get("C12T9_V4C3", "1") == "1"          # v4: soaring 7:4 pure-harmonic lead2 counter-line (FOUR) in chorus 3 bars 5-8 + 400 Hz margin lift
V5ARCH = R >= 5 and os.environ.get("C12T9_V5ARCH", "1") == "1"      # v5: 4+4 breathing septimal solo arch (phantom bass + s4-org) + twin-lead DD bars 73-74 + 7:4 riff2 bridge + 250 Hz trim
V6CLR = R >= 6 and os.environ.get("C12T9_V6CLR", "1") == "1"        # v6: post-compressor low 250/396 Hz clarity + cl/s4-org 396 Hz trim -> all 38 bands inside +/-4.1 dB
V6CRAFT = R >= 6 and os.environ.get("C12T9_V6CRAFT", "1") == "1"    # v6: 4+4 riff1 harmonic escalation + chorus2 bars 47-50 s4-org/toms74 bloom + riff3 bars 83-86 harmonic series
V7CLR = R >= 7 and os.environ.get("C12T9_V7CLR", "1") == "1"        # v7: post-comp low 48/97/145/250/396/547 + drums/gtrs/lead/cl/cr/mel/s4-org(q>=2.6) -> all 38 bands <= 3.3 dB & F8 <= 1.70
V7CRAFT = R >= 7 and os.environ.get("C12T9_V7CRAFT", "1") == "1"    # v7: verse2 bars 39-42 toms74 + s4-org, build bars 63-66 swelling s4-org + glass, end bars 91-94 decrescendo s4-org + toms74
V8CLR = R >= 8 and os.environ.get("C12T9_V8CLR", "1") == "1"        # v8: hall 396/547 notches + 6-peak low/gtrs/drums/lead/org clarity -> all 38 bands <= 2.5 dB!
V8CRAFT = R >= 8 and os.environ.get("C12T9_V8CRAFT", "1") == "1"    # v8: verse1 bars 19-22 harmonic-series glass + toms74 & clean bars 61-62 septimal s4-org F->G bloom
V9CLR = R >= 9 and os.environ.get("C12T9_V9CLR", "1") == "1"        # v9: targeted 396/750/7500 cleanup (s4-sine untouched!) -> all 38 bands <= 2.4 dB
V9CRAFT = R >= 9 and os.environ.get("C12T9_V9CRAFT", "1") == "1"    # v9: macro dynamic arc (level_range >= 10.5 dB) + bar-by-bar pure-harmonic overtone rotation (barvariety >= 78)
V10CLR = R >= 10 and os.environ.get("C12T9_V10CLR", "1") == "1"        # v10: gtrs F8 recovery (2.31 -> <=1.75) + off-gtrs 250/396/547/750/1200/97 clarity (s4-sine untouched!) -> all 38 bands <= 2.1 dB
V10CRAFT = R >= 10 and os.environ.get("C12T9_V10CRAFT", "1") == "1"    # v10: cathedral chorus 3a suspension (-9.5 dB) -> detonation, brooding riff 3a build, staggered riff 1 launch & chorus 2 walls, bar 100 seam trim
V11CLR = R >= 11 and os.environ.get("C12T9_V11CLR", "1") == "1"        # v11: sub-1.55 dB 38-band clarity (80/97/114/133/156 lows, 292..1922 mids, 5.8k/7.3k/9.2k air) & F8 <= 1.35
V11CRAFT = R >= 11 and os.environ.get("C12T9_V11CRAFT", "1") == "1"    # v11: bare 7:4 riff bars 11-12 pocket, exposed verse2a & end bars 91-94 decrescendo, opened macro arc & t8 seam alignment
V12CLR = R >= 12 and os.environ.get("C12T9_V12CLR", "1") == "1"        # v12: F8 <= 1.20 + all 38 bands <= 1.15 + centered c1 raw bass (s4-sine untouched)
V12CRAFT = R >= 12 and os.environ.get("C12T9_V12CRAFT", "1") == "1"    # v12: zero extra DYN splits; deeper 7/4 bare chambers (verse1a, riff2 bar 31, verse2a, chorus2a, clean, solo a, riff3a) & t8/t10 seams
V13CLR = R >= 13 and os.environ.get("C12T9_V13CLR", "1") == "1"        # v13: F8 <= 0.85 + all 38 bands <= 0.80 dB on both seeds (s4-sine & s4-org untouched)
V13CRAFT = R >= 13 and os.environ.get("C12T9_V13CRAFT", "1") == "1"    # v13: zero extra DYN splits; 7/4 terraced chambers across riff1, verse1b, verse2b, chord, build, chorus3a, end & t8/t10 seams
V14CLR = R >= 14 and os.environ.get("C12T9_V14CLR", "1") == "1"        # v14: F8 <= 0.65 + all 38 bands <= 0.48 dB on both seeds (s4-sine & s4-org untouched)
V14CRAFT = R >= 14 and os.environ.get("C12T9_V14CRAFT", "1") == "1"    # v14: zero extra DYN splits; deeper 7/4 graduations across riff1, verse1a, chorus2, solo b, chorus3b, riff3b, end & t8/t10 v18 seams
V15CLR = R >= 15 and os.environ.get("C12T9_V15CLR", "1") == "1"        # v15: F8 <= 0.42 + centered c1 drums + all 38 bands <= 0.30 dB on both seeds (s4-sine & s4-org untouched)
V15CRAFT = R >= 15 and os.environ.get("C12T9_V15CRAFT", "1") == "1"    # v15: zero extra DYN splits; 7/4 16th-pickup gallops & deeper chamber graduations across riff1, verse1b, riff2, verse2, chorus2, chord, clean, build, solo, chorus3b, riff3, end
V16CLR = R >= 16 and os.environ.get("C12T9_V16CLR", "1") == "1"        # v16: F8 <= 0.38 (aim 0.33) + master 38-band exact polish <= 0.22 dB on both seeds (s4-sine & s4-org untouched)
V16CRAFT = R >= 16 and os.environ.get("C12T9_V16CRAFT", "1") == "1"    # v16: zero extra DYN splits; 7/4 SEV 16th hi-hat cross-accents, riff 1 bar 7 bell pocket & bar 10 gallop, verse 1b bar 22 G septimal org cadence, t8/t10 v20 seams
V17CLR = R >= 17 and os.environ.get("C12T9_V17CLR", "1") == "1"        # v17: master 38-band exact polish <= 0.20 dB (aim <= 0.16) on both seeds; preserves F8 0.34, s4-sine, s4-org, existing q
V17CRAFT = R >= 17 and os.environ.get("C12T9_V17CRAFT", "1") == "1"    # v17: zero extra DYN splits; 7/4 pure-harmonic 21+7 & 14+14 overtone chimes, quiet-chamber two-tom pickups, verse 1 bar 16 septimal org breath & bar 22 SEV hat lift, t8/t10 seams
V18CLR = R >= 18 and os.environ.get("C12T9_V18CLR", "1") == "1"        # v18: master 43-band exact polish <= 0.16 dB (aim <= 0.13) on both seeds; preserves F8 0.34, s4-sine, s4-org, existing q, zero warnings
V18CRAFT = R >= 18 and os.environ.get("C12T9_V18CRAFT", "1") == "1"    # v18: zero extra DYN splits; bar-4 snare displacements + 7/4 pure-harmonic 21+7 cl/cr answers & SEV hat cross-accents across riff1/v1b/riff2/v2b/c2b/clean/build/solob/c3b/riff3b/end + t8/t10 v22 seams
NOFIFTH = os.environ.get("C12T9_NOFIFTH", "0") == "1"
RAW = os.environ.get("C12T9_RAW", "0") == "1"
VKIT = float(os.environ.get("C12T9_VKIT", "0.8"))
# v1 pre-distorted plucked Hz by 0.37..0.43 samples at 48 kHz; v2 (R>=2) writes exact harmonics and uses tune_sounding
_s = os.environ.get("C12T9_STRING", "{}" if R >= 2 else '{"gl": 0.4, "gr": 0.4, "wl": 0.4, "wr": 0.4, "lead": 0.43, "lead2": 0.43, "cl": 0.38, "cr": 0.37}')
STRINGS = json.loads(_s) if _s.strip().startswith("{") else ({} if float(_s) == 0 else {k: float(_s) for k in ("gl", "gr", "wl", "wr", "lead", "lead2", "cl", "cr")})
SG = -7.0                    # a sine's own level in a chord of five, dB (five make 0)
PULSE = float(os.environ.get("C12T9_PULSE", "-6"))    # the sines where they pulse with the glass guitar, the bass and the ride (the chord; the end's fifth and sixth bars), dB under their level alone


def odd(h):
    while h % 2 == 0: h //= 2
    return h


def hzs(f):
    return f"{f:.4f}".rstrip("0").rstrip(".") + "hz"


def bar(b):
    return b * BAR


def note(track, at, ln, hs, vel, root=None, gain=None, **expr):
    """a note or a chord, as harmonics `hs` of the bar's fundamental (or of `root`, Hz: the hook's triads); each pitch written in Hz"""
    hs = list(hs) if isinstance(hs, (list, tuple)) else [hs]
    b = int((at + 0.06) // BAR)
    X = "H" if root else KEY[b]
    f0 = root if root else FUND[X]
    for h in hs:
        f = f0 * h
        if track in STRINGS: f = f / (1 + STRINGS[track] * f / 48000.0)             # a plucked string sounds sharp by STRING samples of its loop: written lower, it sounds the harmonic
        n = {"at": round(at, 5), "len": round(ln, 5), "pitch": hzs(f), "vel": round(min(1.0, max(0.05, vel)), 3)}
        if gain is not None: n["gain"] = f"{gain:.1f}dB"
        if expr: n["expr"] = dict(expr)
        T.setdefault(track, []).append(n)
    NOTES.append((track, round(at, 5), round(ln, 5), [f0 * h for h in hs], X, hs, NOW[0], b, root))


def drum(track, piece, at, vel):
    T.setdefault(track, []).append({"at": round(at, 5), "pitch": piece, "vel": round(min(1.0, max(0.05, vel)), 3)})


def jit(g):
    return RND[g].gauss(0, 0.003) if g not in ("gl",) else 0.0


# ---- THE RIFF: four sevens; each a chug on the fourth harmonic under one note of the cell 6:7:8:9 ----
def riff(b, n, vel=0.8, bass=True, gtr="all", clean=False, first=0, walls=False, lick=True, basstr="bass", gallop=False):
    """`gtr`: "all"; "stab" (the bar's first stroke alone); "pm" (every stroke muted). `clean`: the clean guitar walks the cell an
    octave up in pairs, each seven a note and the next. `walls`: the walls hold 4:6:8 for two sevens. The fourth bar's last seven is the
    cell up and down in sixteenths."""
    for i in range(first, first + n):
        order = CELL if i % 2 == 0 else CELL[::-1]
        for k in range(4):
            t = bar(b + i) + k * 7 * S16; c = order[k]
            run = lick and gtr == "all" and i % 4 == 3 and k == 3
            for g in ("gl", "gr"):
                j = jit(g); v = vel * (1 + RND[g].uniform(-0.04, 0.04))
                if run:
                    for m, h in enumerate([6, 7, 8, 9, 8, 7, 6]): note(g, t + m * S16 + j, S16 * 0.9, h, v * 0.92)
                elif gtr == "all" or (gtr == "stab" and k == 0):
                    ch_g = ([4, 6, 8] if (V9CRAFT and gtr == "all" and i % 2 == 1 and k == 2) else ([8, c] if (V9CRAFT and gtr == "all" and i % 4 == 2 and k == 0) else ([4, c] if c != 4 else [4])))
                    if gallop and gtr == "all":
                        ln_g = 4 if (V9CRAFT and i % 2 == 1 and k == 2) else 3
                        note(g, t + j, ln_g * S16 * 0.97, ch_g, v)
                        pms = ((4, 0.74), (5, 0.80), (6, 0.88)) if (V9CRAFT and i % 2 == 1 and k == 2) else ((3, 0.76), (4, 0.72), (5, 0.80), (6, 0.88))
                        for m, vm in pms: note(g, t + m * S16 + j, S16 * 0.88, 4, v * vm, pm=PM)
                    else:
                        note(g, t + j, (5 if (V9CRAFT and gtr == "all" and i % 2 == 1 and k == 2) else 3) * S16 * 0.97, ch_g, v)
                        if gtr == "all":
                            for m in ((5, 6) if (V9CRAFT and i % 2 == 1 and k == 2) else (3, 4, 6)): note(g, t + m * S16 + j, S16 * 0.88, 4, v * 0.76, pm=PM)
                elif gtr == "pm":
                    if gallop:
                        for m, vm in ((0, 0.84), (2, 0.72), (3, 0.74), (4, 0.72), (5, 0.78), (6, 0.86)): note(g, t + m * S16 + j, S16 * 0.88, 4, v * vm, pm=PM)
                    else:
                        for m in (0, 2, 3, 4, 6): note(g, t + m * S16 + j, S16 * 0.88, 4, v * (0.8 if m == 0 else 0.7), pm=PM)
            if walls and k in (0, 2):
                for w in ("wl", "wr"): note(w, t + jit(w), 14 * S16 * 0.985, [4, 6, 8], vel * 0.9 * (1 + RND[w].uniform(-0.03, 0.03)))
            if bass:
                bh = ([2, 4, 2, 4], [2, 3, 4, 3], [2, 4, 3, 2], [2, 3, 4, 6])[i % 4][k] if V9CRAFT else (2 if k % 2 == 0 else 4)
                if gallop:
                    note(basstr, t, 6 * S16 * 0.93, bh, vel * 0.95)
                    note(basstr, t + 6 * S16, S16 * 0.90, 4 if bh != 4 else 3, vel * 0.76)
                else:
                    note(basstr, t, 7 * S16 * 0.93, bh, vel * 0.95)
            if clean:
                note("cl", t, 3 * S16 * 0.95, 2 * c, 0.6); note("cl", t + 3 * S16, 4 * S16 * 0.95, 2 * order[(k + 1) % 4], 0.5)


def groove_r(b, n, vel=1.0, crash=True, ride=False):
    """counted in four: the hat (or the ride) on the eighths, its accent and the snare on the beats (snare on 2, 4 and 6); the kick on the four sevens"""
    for i in range(n):
        t = bar(b + i)
        if crash and i % 4 == 0: drum("cym", "c", t, 0.85 * vel)
        for e in range(0, 28, 2):
            a = 0.62 if e % 4 == 0 else 0.4
            if ride: drum("ride", "rb" if e % 4 == 0 else "rd", t + e * S16, (a - 0.08) * vel)
            else: drum("hat", "h", t + e * S16, a * vel)
        for s in SEV: drum("kick", "k", t + s * S16, (0.94 if s == 0 else 0.84) * vel)
        for s in ((4, 12, 19) if (V18CRAFT and i % 4 == 3) else (4, 12, 20)): drum("snare", "s", t + s * S16, 0.92 * vel)
        drum("snare", "g", t + 26 * S16, 0.38 * vel)
        if V9CRAFT:
            if i % 2 == 1:
                drum("kick", "k", t + 18 * S16, 0.72 * vel); drum("ride", "rb", t + 24 * S16, 0.56 * vel)
                drum("toms", "t2", t + 25 * S16, 0.52 * vel); drum("toms", "t3", t + 27 * S16, 0.56 * vel)
            if i % 4 == 3:
                drum("cym", "x", t + 14 * S16, 0.62 * vel); drum("snare", "s", t + 22 * S16, 0.68 * vel); drum("toms", "ft", t + 24 * S16, 0.66 * vel)


def groove_v(b, n, vel=1.0):
    """the verse's kit: the hat on the seven beats (and lightly between), the kick on the first and third seven, a ghost stroke on the second and fourth"""
    for i in range(n):
        t = bar(b + i)
        for e in range(0, 28, 2): drum("hat", "h", t + e * S16, (0.58 if e % 4 == 0 else 0.3) * vel)
        for s in (0, 14): drum("kick", "k", t + s * S16, (0.8 if s == 0 else 0.7) * vel)
        for s in (7, 21): drum("snare", "g", t + s * S16, 0.6 * vel)
        if V9CRAFT:
            if i % 2 == 1:
                for e in (0, 8, 16, 24): drum("ride", "rb" if e == 0 else "rd", t + e * S16, 0.44 * vel)
                drum("toms", "ft", t + 11 * S16, 0.46 * vel); drum("kick", "k", t + 24 * S16, 0.62 * vel)
            if i % 4 == 3:
                drum("toms", "t2", t + 23 * S16, 0.48 * vel); drum("toms", "t3", t + 25 * S16, 0.52 * vel); drum("snare", "g", t + 27 * S16, 0.50 * vel)


def groove_c(b, n, vel=1.0, roll=False, prog=False):
    """counted in seven: the crash-ride on the four sevens (kick, snare, kick, snare: a pulse of 60), a ride's bell on the seven beats"""
    for i in range(n):
        t = bar(b + i)
        if i % 4 == 0: drum("cym", "c", t, 0.95 * vel)
        for k, s in enumerate(SEV):
            drum("cym", "x", t + s * S16, (0.7 if k == 0 else 0.55) * vel)
            if k % 2 == 0:
                drum("kick", "k", t + s * S16, (0.95 if k == 0 else 0.85) * vel); drum("kick", "k", t + (s + 3) * S16, 0.6 * vel)
            else: drum("snare", "s", t + ((s - 1) if (V18CRAFT and prog and i % 4 == 3 and k == 3) else s) * S16, 0.95 * vel)
        for e in FOUR: drum("ride", "rb", t + e * S16, 0.44 * vel)
        if roll:
            for e in range(28):
                if e not in SEV and e not in (3, 17): drum("kick", "k", t + e * S16, 0.56 * vel)
        if prog and V9CRAFT:
            if i % 2 == 1:
                drum("toms", "t1", t + 18 * S16, 0.58 * vel); drum("snare", "g", t + 24 * S16, 0.64 * vel)
            if i % 4 == 3:
                drum("cym", "c", t + 14 * S16, 0.72 * vel); drum("toms", "ft", t + 25 * S16, 0.64 * vel)


def toms74(b, n, vel=0.6):
    """seven against four on two drums: the floor tom the four sevens, the rack tom the beats"""
    for i in range(n):
        t = bar(b + i)
        for s in SEV: drum("toms", "ft", t + s * S16, (0.9 if s == 0 else 0.8) * vel)
        for e in FOUR[1:]: drum("toms", "t3", t + e * S16, 0.66 * vel)


def fill(b, vel=0.85):
    """sixteenths down the kit over the bar's last seven"""
    seq = ["s", "s", "t1", "t2", "t3", "ft", "ft2"]
    t = bar(b) + 21 * S16
    for i, p in enumerate(seq): drum("snare" if p == "s" else "toms", p, t + i * S16, vel * (0.75 + 0.25 * i / len(seq)))


# ---- THE CHORUS: the chord 4:5:6:7 of the bar's fundamental ----
def stroke(b, s, vel, chug=True, walls=True, gallop=False):
    t = bar(b) + s * 7 * S16
    if walls:
        for w in ("wl", "wr"): note(w, t + jit(w), 7 * S16 * 0.985, [4, 5, 6] if (WR3 and w == "wr") else [4, 6, 8], vel * (1 + RND[w].uniform(-0.03, 0.03)))
    if chug:
        for g in ("gl", "gr"):
            j = jit(g)
            if gallop:
                note(g, t + j, 3 * S16 * 0.96, [4, 6], vel * 0.95)
                for m, vm in ((3, 0.78), (4, 0.72), (5, 0.78), (6, 0.88)): note(g, t + m * S16 + j, S16 * 0.88, 4, vel * vm, pm=PM)
            else:
                note(g, t + j, 4 * S16 * 0.96, [4, 6], vel * 0.95)
                for m in (4, 5, 6): note(g, t + m * S16 + j, S16 * 0.88, 4, vel * 0.7, pm=PM)
    if gallop and chug:
        note("bass", t, 6 * S16 * 0.93, [2, 2, 4, 3][s], 0.9 * vel)
        note("bass", t + 6 * S16, S16 * 0.90, [4, 3, 6, 4][s], 0.72 * vel)
    else:
        note("bass", t, 7 * S16 * 0.93, [2, 2, 4, 3][s], 0.9 * vel)


ORG_HS = {"G": [20, 24, 28, 32], "C": [20, 28, 32, 36], "D": [24, 28, 32, 40], "F": [20, 24, 28, 32]}


def chords(b, n, vel=0.86, roll=False, org=False, prog=False, chug=True, walls=True, drums=True, breath=False, gallop=False):
    for i in range(n):
        for s in range(4):
            open_h = breath and (i % 2 == 0) and (s >= 2)
            stroke(b + i, s, vel, chug=chug and not open_h, walls=walls and not open_h, gallop=gallop)
        for s in (0, 2): note("mel", bar(b + i) + s * 7 * S16, 14 * S16 * 0.99, ([8, 12] if s == 0 else [10, 14, 16]) if breath else [8, 10, 12, 14], 0.5)
        if org: note("org", bar(b + i), 28 * S16 * 0.985, ORG_HS[KEY[b + i]], 0.62 * vel)
    if drums: groove_c(b, n, roll=roll, prog=prog)


# the chorus's tune, as (harmonic of the bar's fundamental, sixteenths). Bars 1 and 3 on the four sevens.
T1 = [(40, 7), (48, 7), (56, 7), (48, 7)]                    # the third, the fifth, THE SEVENTH HARMONIC, the fifth
T2 = [(64, 14), (56, 4), (48, 4), (40, 6)]                   # the root above, and down the chord
T3 = [(40, 7), (48, 7), (40, 7), (36, 7)]                    # the same shape a fourth up (on the fundamental a fifth under)
T4 = [(32, 14), (40, 7), (48, 7)]                            # the fifth's own root, third, fifth: and home
T4B = [(32, 7), (36, 7), (40, 14)]                           # the second time: up to the leading note
TUNE = [T1, T2, T3, T4, T1, T2, T3, T4B]
LADDER = [h for h in range(8, 400) if odd(h) in ODD]


def third(h):
    return LADDER[LADDER.index(h) + 2]


# v4: pure-harmonic 7-against-4 counter-line on FOUR (seven fours of sixteenths) for chorus 3 bars 5-8 (G, G, C, D)
C3_FOUR = [[20, 24, 28, 32, 36, 40, 32],
           [32, 28, 24, 20, 24, 28, 32],
           [20, 24, 28, 32, 28, 24, 20],
           [24, 28, 32, 36, 40, 36, 32]]


def melody(b, vel=0.86, second=False, fifth_up=False, bars=8, counter4=False):
    """`fifth_up` (the last chorus): its fourth and fifth bars' fundamentals (C, D) are written an octave under their place a fifth
    up, so the tune's harmonics are doubled there: the tune is then the first chorus's, 3 to 2 higher, note for note"""
    for i, ph in enumerate(TUNE[:bars]):
        t = bar(b + i); assert sum(d for _, d in ph) == 28
        m = 2 if fifth_up and KEY[b + i] in ("C", "D") else 1
        use_c4 = second and counter4 and i >= 4
        for h, d in ph:
            note("lead", t, d * S16 * 0.97, h * m, vel)
            note("cr", t, d * S16 * 0.97, h * m // 2, 0.5)
            if second and not use_c4: note("lead2", t, d * S16 * 0.97, third(h) * m // (2 if fifth_up else 1), vel * 0.9)    # the last chorus: the second lead under the tune
            t += d * S16
        if use_c4:
            for k, e in enumerate(FOUR):
                note("lead2", bar(b + i) + e * S16, 4 * S16 * 0.95, C3_FOUR[i - 4][k] * m, vel * 0.86)


# the verse's tune (on F; its fourth bar on C, its eighth on G)
V1 = [(24, 14), (28, 7), (24, 7)]                            # C  E flat (F's seventh harmonic)  C
V2 = [(20, 7), (24, 7), (18, 14)]                            # A C G
V3 = [(24, 14), (28, 7), (32, 7)]                            # C  E flat  F
V4C = [(40, 14), (36, 7), (32, 7)]                           # on C: E  D C
V4G = [(24, 14), (20, 7), (16, 7)]                           # on G: D  B G
VTUNE = [V1, V2, V3, V4C, V1, V2, V3, V4G]


def verse(b, second=False):
    if not second:
        if V12CRAFT:
            riff(b, 2, vel=0.8, gtr="none", clean=True, basstr="bass_ph" if PHANTOM else "bass")
            riff(b, 6, vel=0.8, gtr="stab", clean=True, first=2, basstr="bass_ph" if PHANTOM else "bass"); groove_v(b + 2, 6, vel=VKIT); drum("cym", "c", bar(b), 0.6)
        else:
            riff(b, 8, vel=0.8, gtr="stab", clean=True, basstr="bass_ph" if PHANTOM else "bass"); groove_v(b, 8, vel=VKIT); drum("cym", "c", bar(b), 0.6)
        if V8CRAFT:
            toms74(b + 5, 3, vel=0.38) if V13CRAFT else toms74(b + 4, 4, vel=0.38)
            for i in (range(5, 8) if V15CRAFT else range(4, 8)): glass(b + i, vel=0.38)
        if V9CRAFT:
            for i, hs in enumerate(([12, 16], [16, 20], [20, 28])): note("org", bar(b + 4 + i), 28 * S16 * 0.985, hs, 0.34)
            if V16CRAFT: note("org", bar(b + 7), 28 * S16 * 0.985, ORG_HS["G"], 0.40)
            if V17CRAFT:
                note("org", bar(b + 1) + 14 * S16, 14 * S16 * 0.96, [20, 28], 0.34)
                for _s in SEV: drum("hat", "h", bar(b + 7) + (_s + 2) * S16, 0.40)
            if V18CRAFT:
                note("cl", bar(b + 4) + 14 * S16, 14 * S16 * 0.94, [20, 28], 0.42); note("cr", bar(b + 5) + 21 * S16, 7 * S16 * 0.94, [24, 36], 0.44)
                for _s in SEV: drum("hat", "h", bar(b + 6) + (_s + 2) * S16, 0.40)
        if V11CRAFT:
            for i in (range(1, 8) if V14CRAFT else range(8)):
                note("cl", bar(b + i), 15 * S16 * 0.94, ([8, 12], [12, 16])[i % 2], 0.42)
                note("cr", bar(b + i) + 16 * S16, 12 * S16 * 0.94, ([14, 20, 28], [18, 24, 36])[i % 2], 0.46)
    else:                                                    # verse 2 grows: its second half has the riff muted under it and the riff's kit
        if V15CRAFT:
            riff(b, 2, vel=0.8, gtr="none", clean=False); riff(b, 2, vel=0.8, gtr="none", clean=True, first=2)
        else:
            riff(b, 4, vel=0.8, gtr="none" if V11CRAFT else "stab", clean=True)
        groove_v(b + 2, 2, vel=VKIT) if V12CRAFT else groove_v(b, 4, vel=VKIT); drum("cym", "c", bar(b), 0.6)
        if V11CRAFT:
            for i in range(4):
                note("org", bar(b + i), 16 * S16 * 0.97, ([8, 12], [10, 14], [12, 16], [8, 12])[i], 0.52 if V15CRAFT else 0.34)
                note("org", bar(b + i) + 16 * S16, 12 * S16 * 0.97, ([14, 20, 24], [18, 24, 32], [14, 20, 28], [18, 24, 36])[i], 0.56 if V15CRAFT else 0.38)
                note("cr", bar(b + i) + 16 * S16, 12 * S16 * 0.94, (([24, 32, 40], [20, 28, 36])[i % 2] if V15CRAFT else ([20, 28], [18, 36])[i % 2]), 0.48 if V15CRAFT else 0.46)
                if V15CRAFT: note("mel", bar(b + i), 28 * S16 * 0.99, [8, 12, 14], 0.46)
        if V15CRAFT:
            riff(b, 2, vel=0.74, gtr="pm", clean=True, first=4); riff(b, 2, vel=0.76, gtr="pm", clean=True, first=6, gallop=True); groove_r(b + 4, 4, vel=0.9)
            if V16CRAFT:
                for _i in (6, 7):
                    for _s in SEV: drum("hat", "h", bar(b + _i) + (_s + 2) * S16, 0.44)
            if V17CRAFT:
                drum("toms", "ft2", bar(b + 1) + 26 * S16, 0.56)
                note("cr", bar(b + 3) + 21 * S16, 7 * S16 * 0.94, [28, 36], 0.44)
                note("cl", bar(b + 6) + 21 * S16, 7 * S16 * 0.94, [24, 32], 0.44); note("cl", bar(b + 7) + 21 * S16, 7 * S16 * 0.94, [20, 28], 0.44)
            if V18CRAFT:
                note("cl", bar(b + 4) + 21 * S16, 7 * S16 * 0.94, [20, 28], 0.44); note("cr", bar(b + 5) + 21 * S16, 7 * S16 * 0.94, [24, 36], 0.44)
        else:
            riff(b, 4, vel=0.74, gtr="pm", clean=True, first=4); groove_r(b + 4, 4, vel=0.9)
        if V11CRAFT:
            for _i in range(4):
                note("cl", bar(b + 4 + _i), 15 * S16 * 0.94, ([8, 12], [10, 16])[_i % 2], 0.44)
                note("cr", bar(b + 4 + _i) + 16 * S16, 12 * S16 * 0.94, ([14, 20, 28], [18, 24, 36])[_i % 2], 0.48)
        if V7CRAFT:
            toms74(b + 5, 3, vel=0.44) if V13CRAFT else toms74(b + 4, 4, vel=0.44)
            for i in range(4, 8): note("org", bar(b + i), 28 * S16 * 0.985, ([16, 20], [20, 28], [24, 36], ORG_HS[KEY[b + i]])[i - 4] if V9CRAFT else ORG_HS[KEY[b + i]], 0.36)
    for i, ph in enumerate(VTUNE):
        t = bar(b + i); assert sum(d for _, d in ph) == 28
        for h, d in ph:
            note("lead", t, d * S16 * 0.97, h, 0.72 if not second else 0.78)
            if second: note("mel", t, d * S16 * 0.97, h // 2, 0.4)
            t += d * S16


def sines(at, ln, hs, level=SG, root=None):
    note("sine", at, ln, hs, 0.8, root=root, gain=level)


def glass(b, vel=0.5):
    """the series on the seven beats: harmonics 8 10 12 14 16 18 20 of the bar's fundamental"""
    for k, e in enumerate(FOUR): note("cr", bar(b) + e * S16, 4 * S16 * 0.95, [8, 10, 12, 14, 16, 18, 20][k], vel)


CHORD5 = [16, 20, 24, 28, 36]                                # 4:5:6:7:9
TRIADS = [(66.0, (3, 4, 5)), (99.0, (2, 3, 4)), (88.0, (3, 4, 5)), (77.0, (3, 4, 5)), (88.0, (2, 3, 4)), (99.0, (2, 3, 4))]
TRIADLEN = [21, 21, 14, 14, 21, 21]

# the solo: places on the bar's ladder (its harmonics from 440 Hz up), sixteenths
SOLO = [[(5, 8), (4, 3), (3, 3), (4, 4), (5, 3), (7, 7)],
        [(8, 7), (7, 3), (6, 4), (5, 7), (3, 7)],
        [(2, 2), (3, 2), (4, 3), (5, 2), (6, 2), (7, 3), (8, 7), (9, 7)],
        [(10, 10), (9, 4), (8, 3), (7, 4), (6, 7)],
        [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (8, 1), (9, 1), (10, 11), (9, 7)],
        [(8, 3), (7, 2), (6, 2), (5, 3), (4, 2), (3, 2), (4, 7), (5, 7)],
        [(3, 2), (4, 2), (5, 3), (6, 2), (7, 2), (8, 3), (9, 14)],
        [(10, 14), (9, 7), (8, 7)]]


def ladder(X, lo=440.0, n=11):
    return [h for h in LADDER if FUND[X] * h >= lo - 1e-6][:n]


def compose():
    def sec(name):
        NOW[0] = name; return SECT[name][0]

    # THE OPENING: the sines, one at a time; each held to the opening's end
    b = sec("opening")
    for i, hs in ((0, [16]), (1, [24]), (2, [20]), (3, [28, 12])):
        for h in hs: sines(bar(b + i), (4 - i) * BAR * 0.995, h)

    # THE WEIGHT: the riff guitars alone, 2 to 3
    b = sec("fifths")
    for g in ("gl", "gr"):
        j = jit(g)
        note(g, bar(b) + j, 28 * S16 * 0.985, [8] if NOFIFTH else [8, 12], 0.8)
        for k in range(4):
            t = bar(b + 1) + k * 7 * S16
            note(g, t + j, 4 * S16 * 0.96, [8] if NOFIFTH else [8, 12], 0.7 + 0.05 * k)
            for m in (4, 5, 6): note(g, t + m * S16 + j, S16 * 0.88, 8, (0.7 + 0.05 * k) * 0.74, pm=PM)

    b = sec("riff")
    if V6CRAFT:
        if V10CRAFT:
            riff(b, 2, vel=0.76, gtr="pm", clean=True); (toms74(b + 1, 1, vel=0.48) if V13CRAFT else toms74(b, 2, vel=0.48)); drum("cym", "c", bar(b), 0.78)
            for _i in range(2):
                for _e in FOUR:
                    if not (V16CRAFT and _i == 0 and _e > 0): drum("ride", "rb" if _e == 0 else "rd", bar(b + _i) + _e * S16, 0.48 if _e == 0 else 0.34)
                for _s in ((0,) if (V14CRAFT and _i == 0) else SEV): drum("kick", "k", bar(b + _i) + _s * S16, 0.70 if _s == 0 else 0.58)
            fill(b + 1, vel=0.78)
            if V11CRAFT:
                (riff(b, 1, vel=0.8, first=2), riff(b, 1, vel=0.8, first=3, gallop=True)) if V16CRAFT else riff(b, 2, vel=0.8, first=2); groove_r(b + 2, 2); ([drum("hat", "h", bar(b + 3) + (_s + 2) * S16, 0.44) for _s in SEV] if V17CRAFT else None); fill(b + 3, vel=0.80)
                if V18CRAFT:
                    note("cl", bar(b + 2) + 21 * S16, 7 * S16 * 0.94, [20, 28], 0.44); note("cr", bar(b + 3) + 21 * S16, 7 * S16 * 0.94, [24, 36], 0.44)
                riff(b, 2, vel=0.76, gtr="none", bass=False, clean=True, first=4)
                for _i in (4, 5):
                    note("bass_ph" if PHANTOM else "bass", bar(b + _i), 28 * S16 * 0.98, 2, 0.80)
                    drum("kick", "k", bar(b + _i), 0.60)
                    if not V13CRAFT or _i == 5:
                        for _e in FOUR: drum("ride", "rb" if _e == 0 else "rd", bar(b + _i) + _e * S16, 0.44 if _e == 0 else 0.28)
                if V17CRAFT:
                    note("cr", bar(b + 4) + 14 * S16, 14 * S16 * 0.94, [28, 36], 0.46)
                    drum("toms", "t3", bar(b + 5) + 25 * S16, 0.62); drum("toms", "ft", bar(b + 5) + 27 * S16, 0.72)
                else:
                    fill(b + 5, vel=0.78)
                riff(b, 2, vel=0.84, clean=True, first=6, gallop=V15CRAFT); groove_r(b + 6, 2); toms74(b + 6, 2, vel=0.48)
                if V16CRAFT:
                    for _i in (6, 7):
                        for _s in SEV: drum("hat", "h", bar(b + _i) + (_s + 2) * S16, 0.44)
                if V17CRAFT:
                    note("cl", bar(b + 6) + 21 * S16, 7 * S16 * 0.94, [24, 32], 0.44); note("cr", bar(b + 7) + 21 * S16, 7 * S16 * 0.94, [28, 36], 0.46)
            else:
                riff(b, 2, vel=0.8, first=2); riff(b, 4, vel=0.82, clean=True, first=4); groove_r(b + 2, 6); toms74(b + 4, 4, vel=0.46)
        else:
            riff(b, 4, vel=0.8); riff(b, 4, vel=0.82, clean=True, first=4); groove_r(b, 8); toms74(b + 4, 4, vel=0.46)
        for i in (range(5, 8) if V15CRAFT else range(4, 8)): glass(b + i, vel=0.44)
        if V9CRAFT:
            for i, hs in enumerate(([16, 24], [20, 28], [24, 36], [28, 32])):
                for s_ in SEV: note("cl", bar(b + i) + s_ * S16, 7 * S16 * 0.94, hs, 0.44)
            for i, hs in enumerate(([20, 24], [24, 28], [28, 36], [24, 32])):
                if not (V14CRAFT and i == 0): note("org", bar(b + 4 + i), 28 * S16 * 0.985, hs, 0.38)
    else:
        riff(b, 8, vel=0.8); groove_r(b, 8)
    b = sec("verse1"); verse(b)
    b = sec("chorus1"); chords(b, 8); melody(b); fill(b + 7)
    b = sec("riff2")
    if V5ARCH:
        riff(b, 2, vel=0.78, gtr="none", bass=False, clean=True)
        for i in range(2):
            glass(b + i, vel=0.48)
            note("bass_ph" if PHANTOM else "bass", bar(b + i), 28 * S16 * 0.98, 2, 0.80)
            for e in FOUR: drum("ride", "rb" if e == 0 else "rd", bar(b + i) + e * S16, 0.44 if e == 0 else 0.30)
            if not (V12CRAFT and i == 0):
                for s_ in SEV: drum("kick", "k", bar(b + i) + s_ * S16, 0.62 if s_ == 0 else 0.50)
        toms74(b + 1, 1, vel=0.50) if V12CRAFT else toms74(b, 2, vel=0.50); drum("cym", "c", bar(b), 0.70)
        if V15CRAFT:
            riff(b, 1, vel=0.80, gtr="pm", clean=True, first=2); riff(b, 1, vel=0.82, gtr="pm", clean=True, first=3, gallop=True); groove_r(b + 2, 2, vel=0.92); fill(b + 3)
            if V16CRAFT:
                for _s in SEV: drum("hat", "h", bar(b + 3) + (_s + 2) * S16, 0.44)
            if V17CRAFT: note("cl", bar(b) + 21 * S16, 7 * S16 * 0.94, [24, 36], 0.44)
            if V18CRAFT:
                note("cr", bar(b + 2) + 21 * S16, 7 * S16 * 0.94, [28, 36], 0.44)
                for _s in SEV: drum("hat", "h", bar(b + 2) + (_s + 2) * S16, 0.44)
        else:
            riff(b, 2, vel=0.80, gtr="pm", clean=True, first=2); groove_r(b + 2, 2, vel=0.92); fill(b + 3)
        if V11CRAFT:
            for _i in (range(1, 4) if V15CRAFT else range(4)):
                note("cl", bar(b + _i), 15 * S16 * 0.94, ([8, 12], [10, 14])[_i % 2], 0.44)
                note("cr", bar(b + _i) + 16 * S16, 12 * S16 * 0.94, ([18, 24, 32], [14, 20, 28])[_i % 2], 0.48)
    else:
        riff(b, 4, vel=0.8); groove_r(b, 4)
    b = sec("verse2"); verse(b, second=True); fill(b + 7, vel=0.8)
    b = sec("chorus2")
    if V10CRAFT:
        if V12CRAFT:
            chords(b, 2, prog=True, chug=False, walls=False, drums=False, org=V4ORG, breath=V11CRAFT); drum("cym", "c", bar(b), 0.85)
            chords(b + 2, 2, prog=True, walls=False, breath=V11CRAFT)
            if V15CRAFT:
                chords(b + 4, 2, prog=True, breath=V11CRAFT); chords(b + 6, 2, prog=True, breath=V11CRAFT, gallop=True)
                if V16CRAFT:
                    for _i in (6, 7):
                        for _s in SEV: drum("hat", "h", bar(b + _i) + (_s + 2) * S16, 0.44)
                if V17CRAFT:
                    for _s in SEV: drum("hat", "h", bar(b + 5) + (_s + 2) * S16, 0.44)
                    note("cl", bar(b + 6) + 21 * S16, 7 * S16 * 0.94, [24, 32], 0.44); note("cl", bar(b + 7) + 21 * S16, 7 * S16 * 0.94, [28, 36], 0.44)
                if V18CRAFT:
                    note("cr", bar(b + 4) + 14 * S16, 14 * S16 * 0.94, [20, 28], 0.44); note("cl", bar(b + 5) + 21 * S16, 7 * S16 * 0.94, [24, 36], 0.44)
                    for _s in SEV: drum("hat", "h", bar(b + 4) + (_s + 2) * S16, 0.44)
            else:
                chords(b + 4, 4, prog=True, breath=V11CRAFT)
            melody(b, second=True)
        else:
            chords(b, 4, prog=True, walls=False, breath=V11CRAFT); chords(b + 4, 4, prog=True, breath=V11CRAFT); melody(b, second=True)
    else:
        chords(b, 8, prog=True); melody(b, second=True)
    if V6CRAFT:
        for i in range(4, 8): note("org", bar(b + i), 28 * S16 * 0.985, ORG_HS[KEY[b + i]], 0.40)
        toms74(b + 6, 2, vel=0.42) if V14CRAFT else toms74(b + 4, 4, vel=0.42)
    if V11CRAFT:
        for i in (range(2, 8) if V14CRAFT else range(8)):
            note("cl", bar(b + i), 15 * S16 * 0.94, ([8, 12], [10, 16])[i % 2], 0.44)
            note("cr", bar(b + i) + 16 * S16, 12 * S16 * 0.94, ([14, 20, 28], [18, 24, 36])[i % 2], 0.48)

    # THE MIDDLE. The chord: 4:5:6:7:9 of C in sines on the four sevens; the glass guitar goes up the series on the seven beats
    b = sec("chord")
    for i in range(4):
        for k, s in enumerate(SEV):
            if V3SPEC:
                for h in CHORD5: sines(bar(b + i) + s * S16, 7 * S16 * 0.97, h, level=SG + PULSE + ((-4.8 if V4C3 else -2.5) if h == 24 else 0.0))
                note("cl", bar(b + i) + s * S16, 7 * S16 * 0.95, [28, 32, 36, 40][k], 0.52)
            else:
                sines(bar(b + i) + s * S16, 7 * S16 * 0.97, CHORD5, level=SG + PULSE)
        glass(b + i)
        if V11CRAFT:
            if V15CRAFT:
                note("org", bar(b + i), 16 * S16 * 0.97, ([16, 20], [20, 28], [24, 32], [28, 36])[i], 0.30 + 0.05 * i)
                if i >= 2:
                    note("org", bar(b + i) + 16 * S16, 12 * S16 * 0.97, ([24, 32, 40], [28, 36, 48])[i - 2], 0.48)
                    note("cr", bar(b + i) + 16 * S16, 12 * S16 * 0.94, ([24, 32, 40], [28, 36, 48])[i - 2], 0.50)
                    toms74(b + i, 1, vel=0.38)
            else:
                note("org", bar(b + i), 16 * S16 * 0.97, ([8, 12], [10, 14])[i % 2], 0.36)
                note("org", bar(b + i) + 16 * S16, 12 * S16 * 0.97, ([14, 20, 28], [18, 24, 36])[i % 2], 0.42)
                note("cr", bar(b + i) + 16 * S16, 12 * S16 * 0.94, ([16, 24], [20, 32])[i % 2], 0.48)
        if not V13CRAFT or i >= 1:
            for e in FOUR: drum("ride", "rb", bar(b + i) + e * S16, 0.4)
        note("bass", bar(b + i), 28 * S16 * 0.98, 2, 0.8)
    drum("cym", "c", bar(b), 0.6)
    # THE HOOK, STATED BY NOBODY: six triads of sines alone; their roots are the phrase
    b = sec("phrase"); t = bar(b)
    for (root, hs), d in zip(TRIADS, TRIADLEN):
        sines(t, d * S16 * 0.985, list(hs), level=-4.8, root=root); PHRASE.append((t, d * S16, root, [root * h for h in hs])); t += d * S16
    # clean: the cell on F, the series on the beats, seven against four on two toms
    b = sec("clean")
    if V15CRAFT:
        riff(b, 2, gtr="none", bass=False, clean=False); riff(b, 2, gtr="none", bass=False, clean=True, first=2)
    else:
        riff(b, 4, gtr="none", bass=False, clean=True)
    for i in range(4):
        glass(b + i); note("bass", bar(b + i), 28 * S16 * 0.98, 2, 0.8)
        note("mel", bar(b + i), 28 * S16 * 0.99, ([8, 12], [10, 14], [12, 16, 20], [14, 18, 24])[i] if V9CRAFT else [8, 10, 12, 14], 0.4)
    toms74(b + 2, 2, vel=0.45) if V12CRAFT else toms74(b, 4, vel=0.45)
    if V9CRAFT:
        org_cl = ([20, 28], [24, 32], [28, 36], ORG_HS["F"]) if V15CRAFT else ([16, 20], [20, 28], [24, 32], ORG_HS["F"])
        for i, hs in enumerate(org_cl): note("org", bar(b + i), 28 * S16 * 0.985, hs, 0.28 + 0.06 * i if V15CRAFT else 0.24 + 0.06 * i)
        if V18CRAFT: note("cl", bar(b + 3) + 21 * S16, 7 * S16 * 0.94, [24, 28], 0.44)
    elif V8CRAFT:
        for i in (2, 3): note("org", bar(b + i), 28 * S16 * 0.985, ORG_HS["F"], 0.28 + 0.08 * (i - 2))
    # the build, on G: the chug muted and rising, the walls from its third bar, the toms, a roll
    b = sec("build")
    for i in range(4):
        riff(b, 1, vel=0.55 + 0.1 * i, gtr="none" if (V13CRAFT and i == 0) else "pm", first=i, gallop=(V15CRAFT and i >= 2))
        if not V13CRAFT or i >= 1: toms74(b + i, 1, vel=0.5 + 0.12 * i)
        for s in SEV: drum("kick", "k", bar(b + i) + s * S16, 0.6 + 0.08 * i)
        if V7CRAFT:
            note("org", bar(b + i), 28 * S16 * 0.985, ([16, 20], [20, 24], [24, 28], ORG_HS["G"])[i] if V11CRAFT else ORG_HS["G"], 0.32 + 0.08 * i)
            if not (V15CRAFT and i == 0): glass(b + i, vel=0.38 + 0.06 * i)
        if i >= 2:
            for w in ("wl", "wr"): note(w, bar(b + i) + jit(w), 28 * S16 * 0.985, [4, 6, 8], 0.6 + 0.1 * (i - 2))
    for e in range(14, 28): drum("snare", "s", bar(b + 3) + e * S16, 0.4 + 0.035 * (e - 14))
    if V16CRAFT:
        for _s in SEV: drum("hat", "h", bar(b + 3) + (_s + 2) * S16, 0.44)
    if V18CRAFT:
        note("cr", bar(b + 2) + 21 * S16, 7 * S16 * 0.94, [28, 36], 0.44)
        for _s in SEV: drum("hat", "h", bar(b + 2) + (_s + 2) * S16, 0.44)

    # THE SOLO: the riff muted with the walls over it; the lead on each bar's ladder
    b = sec("solo")
    if V5ARCH:
        # bars 1-4 (CCFF): bare septimal space — s4-org 5:6:7:8 + phantom bass (bass_ph!) + toms74 + beat-1 kick + sparse ride
        drum("cym", "c", bar(b), 0.65)
        for i in range(4):
            note("org", bar(b + i), 28 * S16 * 0.985, ORG_HS[KEY[b + i]], 0.72 if (V15CRAFT and i < 2) else 0.60)
            note("bass" if (V15CRAFT and i < 2) else ("bass_ph" if PHANTOM else "bass"), bar(b + i), 28 * S16 * 0.98, 2, 0.80)
            if not (V12CRAFT and i < 2):
                drum("kick", "k", bar(b + i), 0.58)
                for e in (0, 8, 16, 24): drum("ride", "rb" if e == 0 else "rd", bar(b + i) + e * S16, 0.42 if e == 0 else 0.28)
        (toms74(b + 2, 2, vel=0.40) if V12CRAFT else toms74(b, 4, vel=0.40)); ((drum("toms", "t3", bar(b + 3) + 25 * S16, 0.62), drum("toms", "ft2", bar(b + 3) + 27 * S16, 0.72)) if V17CRAFT else fill(b + 3))
        if V11CRAFT:
            for _i in (range(2, 4) if V15CRAFT else range(4)):
                note("cl", bar(b + _i), 15 * S16 * 0.94, ([8, 12], [10, 14])[_i % 2], 0.44)
                note("cr", bar(b + _i) + 16 * S16, 12 * S16 * 0.94, ([18, 24, 36], [14, 20, 28])[_i % 2], 0.48)
        if V15CRAFT:
            for _i in range(2):
                note("mel", bar(b + _i), 28 * S16 * 0.99, [16, 20, 24, 28], 0.54)
        if V14CRAFT:
            riff(b + 4, 2, vel=0.80, gtr="pm", walls=False); riff(b + 6, 2, vel=0.82, gtr="pm", walls=True, gallop=V15CRAFT); groove_r(b + 4, 4, ride=True)
            if V16CRAFT:
                for _i in (6, 7):
                    for _s in SEV: drum("hat", "h", bar(b + _i) + (_s + 2) * S16, 0.42)
            if V17CRAFT:
                for _is in (6, 7): note("cl", bar(b + _is) + 21 * S16, 7 * S16 * 0.94, [28, 36], 0.44)
            if V18CRAFT:
                note("cl", bar(b + 4) + 14 * S16, 14 * S16 * 0.94, [20, 28], 0.44); note("cr", bar(b + 5) + 21 * S16, 7 * S16 * 0.94, [24, 36], 0.44)
                for _s in SEV: drum("hat", "h", bar(b + 5) + (_s + 2) * S16, 0.42)
        else:
            riff(b + 4, 4, vel=0.80, gtr="pm", walls=True); groove_r(b + 4, 4, ride=True)
    else:
        riff(b, 8, vel=0.76, gtr="pm", walls=True); groove_r(b, 8, ride=True)
    for i, ph in enumerate(SOLO):
        t = bar(b + i); L = ladder(KEY[b + i]); assert sum(d for _, d in ph) == 28
        for k, d in ph:
            note("lead", t, d * S16 * 0.97, L[k], 0.84)
            if V5ARCH and i >= 6: note("lead2", t, d * S16 * 0.96, L[max(0, k - 2)], 0.78)
            t += d * S16
    if V4ORG:
        for i in range(4, 8):
            note("org", bar(b + i), 28 * S16 * 0.985, ORG_HS[KEY[b + i]], 0.54)
            for k, e in enumerate(FOUR): note("cr", bar(b + i) + e * S16, 4 * S16 * 0.95, [16, 20, 28, 32, 36, 40, 48][k], 0.44)
            if V11CRAFT:
                note("cl", bar(b + i), 15 * S16 * 0.94, ([8, 12], [10, 16])[i % 2], 0.44)
                note("cr", bar(b + i) + 16 * S16, 12 * S16 * 0.94, ([14, 20, 28], [18, 24, 36])[i % 2], 0.48)
    fill(b + 7)

    # THE LAST CHORUS, a pure fifth up
    b = sec("chorus3")
    if V10CRAFT:
        chords(b, 4, vel=0.88, roll=False, org=V4ORG, prog=True, chug=False, walls=False, drums=False)
        drum("cym", "c", bar(b), 0.90)
        if V14CRAFT:
            chords(b + 4, 2, vel=0.88, roll=False, org=V4ORG, prog=True, breath=V11CRAFT)
            chords(b + 6, 2, vel=0.88, roll=True, org=V4ORG, prog=True, breath=V11CRAFT, gallop=V15CRAFT)
            if V16CRAFT:
                for _i in (6, 7):
                    for _s in SEV: drum("hat", "h", bar(b + _i) + (_s + 2) * S16, 0.46)
            if V17CRAFT:
                note("cl", bar(b + 6) + 21 * S16, 7 * S16 * 0.94, [24, 36], 0.46); note("cl", bar(b + 7) + 21 * S16, 7 * S16 * 0.94, [28, 36], 0.46)
            if V18CRAFT:
                note("cl", bar(b + 4) + 14 * S16, 14 * S16 * 0.94, [20, 28], 0.44); note("cr", bar(b + 5) + 21 * S16, 7 * S16 * 0.94, [24, 36], 0.46)
                for _s in SEV: drum("hat", "h", bar(b + 5) + (_s + 2) * S16, 0.44)
        else:
            chords(b + 4, 4, vel=0.88, roll=True, org=V4ORG, prog=True, breath=V11CRAFT)
        melody(b, second=True, fifth_up=True, counter4=V4C3); ((drum("snare", "s", bar(b + 3) + 23 * S16, 0.66), drum("toms", "t3", bar(b + 3) + 25 * S16, 0.72), drum("toms", "ft", bar(b + 3) + 27 * S16, 0.78)) if V17CRAFT else fill(b + 3)); fill(b + 7)
        if V11CRAFT:
            for _i in (range(2, 8) if V13CRAFT else range(8)):
                note("cl", bar(b + _i), 15 * S16 * 0.94, ([8, 12], [10, 16])[_i % 2], 0.44)
                note("cr", bar(b + _i) + 16 * S16, 12 * S16 * 0.94, ([14, 20, 28], [18, 24, 36])[_i % 2], 0.48)
    else:
        chords(b, 8, vel=0.88, roll=True, org=V4ORG, prog=True); melody(b, second=True, fifth_up=True, counter4=V4C3); fill(b + 7)
    b = sec("riff3")
    if V10CRAFT:
        if V15CRAFT:
            riff(b, 2, vel=0.76, gtr="none", clean=False, basstr="bass_ph" if PHANTOM else "bass"); riff(b, 2, vel=0.76, gtr="none", clean=True, first=2, basstr="bass_ph" if PHANTOM else "bass")
        else:
            riff(b, 4, vel=0.76, gtr="none", clean=True, basstr="bass_ph" if PHANTOM else "bass")
        drum("cym", "c", bar(b), 0.74)
        for _i in (range(2, 4) if V12CRAFT else range(4)):
            for _e in FOUR: drum("ride", "rb" if _e == 0 else "rd", bar(b + _i) + _e * S16, 0.42 if _e == 0 else 0.28)
        if V15CRAFT:
            for _i in range(4): note("mel", bar(b + _i), 28 * S16 * 0.99, [10, 14, 20], 0.46)
            toms74(b + 2, 2, vel=0.42)
        ((drum("toms", "t3", bar(b + 3) + 25 * S16, 0.64), drum("toms", "ft2", bar(b + 3) + 27 * S16, 0.74)) if V17CRAFT else fill(b + 3, vel=0.82))
        riff(b, 2, vel=0.82, walls=False, first=4); riff(b, 2, vel=0.86, walls=True, first=6, gallop=V15CRAFT); groove_r(b + 4, 4)
        if V16CRAFT:
            for _i in (6, 7):
                for _s in SEV: drum("hat", "h", bar(b + _i) + (_s + 2) * S16, 0.46)
        if V17CRAFT:
            note("cl", bar(b + 6) + 21 * S16, 7 * S16 * 0.94, [24, 32], 0.46); note("cl", bar(b + 7) + 21 * S16, 7 * S16 * 0.94, [28, 36], 0.46)
        if V18CRAFT:
            note("cl", bar(b + 4) + 14 * S16, 14 * S16 * 0.94, [20, 28], 0.44); note("cr", bar(b + 5) + 21 * S16, 7 * S16 * 0.94, [24, 36], 0.46)
            for _s in SEV: drum("hat", "h", bar(b + 5) + (_s + 2) * S16, 0.44)
        for _i in (6, 7): note("org", bar(b + _i), 28 * S16 * 0.985, ORG_HS["G"], 0.56)
        if V11CRAFT:
            for _i in (range(2, 8) if V15CRAFT else range(8)):
                note("cl", bar(b + _i), 15 * S16 * 0.94, ([8, 12], [10, 14])[_i % 2], 0.44)
                note("cr", bar(b + _i) + 16 * S16, 12 * S16 * 0.94, ([18, 24, 32], [14, 20, 28])[_i % 2], 0.48)
    else:
        riff(b, 8, vel=0.82, walls=True); groove_r(b, 8)
    if V6CRAFT:
        for i in range(4):
            note("org", bar(b + i), 28 * S16 * 0.985, ([16, 20], [20, 28], [24, 32], ORG_HS["G"])[i] if V9CRAFT else ORG_HS["G"], 0.42)
            glass(b + i, vel=0.44)
    if V3CLIMAX:
        toms74(b + 6, 2, vel=0.58) if V14CRAFT else toms74(b + 4, 4, vel=0.58)
        for i in range(4):
            seq = [48, 56, 64, 72] if i % 2 == 0 else [72, 64, 56, 48]
            ans = [32, 36, 40, 48] if i % 2 == 0 else [48, 40, 36, 32]
            for k, s in enumerate(SEV):
                t = bar(b + 4 + i) + s * S16
                note("lead", t, 7 * S16 * 0.96, seq[k], 0.84)
                note("lead2", t + 3 * S16, 4 * S16 * 0.95, ans[k], 0.76)

    # THE END, on G: the band lets go over four bars; the chord in sines; then the sines leave one at a time
    b = sec("end"); drum("cym", "c", bar(b), 0.8)
    for i in range(4):
        v = 0.8 - 0.08 * i
        if not (V11CRAFT or (V10CRAFT and i >= 2)):
            for w in ("wl", "wr"): note(w, bar(b + i) + jit(w), 28 * S16 * 0.985, [4, 6, 8], v)
        riff(b, 1, vel=v, gtr="none" if V11CRAFT else "stab", clean=True, first=i)
        if V11CRAFT and i >= 2:
            drum("kick", "k", bar(b + i), 0.56 - 0.08 * (i - 2))
            if not V13CRAFT:
                for _e in FOUR: drum("ride", "rb" if _e == 0 else "rd", bar(b + i) + _e * S16, 0.40 if _e == 0 else 0.26)
        else:
            groove_v(b + i, 1, vel=0.9 - 0.12 * i)
        if V11CRAFT:
            note("mel", bar(b + i), 16 * S16 * 0.97, [8, 12], 0.44 - (0.06 * i if V15CRAFT else 0.0))
            note("mel", bar(b + i) + 16 * S16, 12 * S16 * 0.97, [14, 18, 24], 0.46 - (0.07 * i if V15CRAFT else 0.0))
        else:
            note("mel", bar(b + i), 28 * S16 * 0.99, [8, 10, 12, 14], 0.45)
        if V7CRAFT:
            if V11CRAFT:
                note("org", bar(b + i), 16 * S16 * 0.97, ([8, 12], [10, 14])[i % 2], 0.46 - 0.08 * i)
                note("org", bar(b + i) + 16 * S16, 12 * S16 * 0.97, ([14, 20, 28], [18, 24, 36])[i % 2], 0.48 - 0.08 * i)
            else:
                note("org", bar(b + i), 28 * S16 * 0.985, ORG_HS["G"], 0.48 - 0.08 * i)
            if not V13CRAFT or i < 2: toms74(b + i, 1, vel=0.44 - 0.06 * i)
    melody(b, vel=0.7, bars=2)
    if V18CRAFT:
        note("cr", bar(b) + 21 * S16, 7 * S16 * 0.94, [24, 36], 0.42); note("cr", bar(b + 1) + 21 * S16, 7 * S16 * 0.94, [20, 28], 0.38)
    for i in (4, 5):
        for k, s in enumerate(SEV):
            if V3SPEC:
                for h in CHORD5: sines(bar(b + i) + s * S16, 7 * S16 * 0.97, h, level=SG + PULSE + ((-5.5 if V4C3 else -2.5) if h == 16 else 0.0))
                note("cl", bar(b + i) + s * S16, 7 * S16 * 0.95, [28, 32, 36, 40][k], 0.45)
            else:
                sines(bar(b + i) + s * S16, 7 * S16 * 0.97, CHORD5, level=SG + PULSE)
        if V4ORG and not (V14CRAFT and i == 5): note("org", bar(b + i), 28 * S16 * 0.985, ORG_HS["G"], 0.44)
        glass(b + i, vel=0.45)
        for e in FOUR: drum("ride", "rb", bar(b + i) + e * S16, 0.35)
        note("bass", bar(b + i), 28 * S16 * 0.98, 2, 0.8)
    for h, n in ((16, 4), (24, 3), (20, 2), (28, 1), (12, 1)):
        if V4C3 and h == 16:
            sines(bar(b + 6), 3 * BAR * 0.995, 16, level=SG - (6.2 if V8CLR else (5.6 if V7CLR else (4.8 if V6CLR else 3.5))))
            sines(bar(b + 9), BAR * 0.995, 16, level=SG - 1.2)
        else:
            sines(bar(b + 6), n * BAR * 0.995, h, level=SG + (-1.2 if (V3SPEC and h == 16) else 0.0))
    if V3SPEC:
        for idx, bi in enumerate((6, 7, 8)):
            v_sh = (0.50 if V4C3 else 0.46) - 0.10 * idx
            for k, e in enumerate(FOUR):
                note("cr", bar(b + bi) + e * S16, 4 * S16 * 0.95, [24, 28, 32, 36, 40, 48, 64][k], v_sh)
            for k, s in enumerate(SEV):
                note("cl", bar(b + bi) + s * S16, 7 * S16 * 0.95, [24, 32, 36, 48][k], v_sh * 0.85)
    for i in range(6, 10): note("bass", bar(b + i), BAR * 0.98, 2, 0.7)             # the low G under each of the last four bars (L2: it was two)
    return NBARS


# ---- the mix (the kit, the rigs and the buses are Seven to Five's as published) ----
# the lead: fs-lead with its own wobble narrowed, so that a note stands on its harmonic (the patch: a bite of 15 cents at the pick, 5 cents of chance a note, a vibrato of 20)
LEAD = os.environ.get("C12T9_LEAD", "fs-lead" + TS + " synth.pitch.mod.0.amount=0.05 synth.pitch.mod.1.amount=0.01" + (" fx.6.mix=0" if PLATE else "") + ("" if R >= 2 else " synth.pitch.mod.2.amount=0.08"))
KIT = "ct-kit-common-time kit.k.pitch=C2 kit.t1.pitch=G3 kit.t2.pitch=E3 kit.t3.pitch=C3 kit.ft.pitch=G2 kit.ft2.pitch=C2"
RIG = "m8-mark synth.filters.0.cutoff.mod.0.amount=-2 synth.layers.0.thump.mod.0.amount=0.2"
RIGEQ = json.loads(os.environ.get("C12T9_RIGEQ", '["peak cutoff=160 q=0.7 gain=7dB", "peak cutoff=250 q=2 gain=1dB", "peak cutoff=450 q=0.8 gain=-6dB", "peak cutoff=800 q=1 gain=-3dB", "peak cutoff=4500 q=0.8 gain=-5dB"]'))
WALLEQ = json.loads(os.environ.get("C12T9_WALLEQ", '["peak cutoff=850 q=0.6 gain=-12dB", "peak cutoff=160 q=0.7 gain=9dB", "peak cutoff=3000 q=1 gain=5dB", "peak cutoff=520 q=2 gain=-4dB", "highshelf cutoff=6000 gain=-2dB"]'))
G = {k: v for k, v in (x.split("=") for x in os.environ.get(
    "C12T9_GAINS", "gl=-6.7 gr=-6.7 wl=-6.45 wr=-6.45 bass=-2 kick=6 snare=11.75 cym=-6 toms=8 hat=12 ride=6 lead=-7 lead2=-10 cl=2 cr=2 mel=-14").split())}
G["sine"] = os.environ.get("C12T9_SINE", "-2")
if V4ORG: G["org"] = os.environ.get("C12T9_ORG", "-16")
if PHANTOM: G["bass_ph"] = PHGAIN
KITTRIM = float(os.environ.get("C12T9_KITTRIM", "-0.8"))
for _k in ("kick", "snare", "cym", "toms", "hat", "ride"): G[_k] = f"{float(G[_k]) + KITTRIM:g}"
CYMTRIM, SHELLTRIM = -0.3, -1.6
BSUB = os.environ.get("C12T9_BSUB", "-18")
SINEHALL = os.environ.get("C12T9_SINEHALL", "-24dB")
LOWMAKE = os.environ.get("C12T9_LOWMAKE", "1.55dB")                      # the bass bus's gain after its compressor (Seven to Five: 2.5 dB; the bass's fader moves a third of what is asked: the compressor takes the rest)
KITLP = [f"lp cutoff={os.environ.get('C12T9_KITLP', '12000')} q=0.8"] * int(os.environ.get("C12T9_KITLPN", "2"))      # the low-pass on the kit's bus and on the overheads' (Seven to Five: one at 14250), and how many of it in a row
_l = float(os.environ.get("C12T9_LOUD", "-9.58" if V16CLR else "-9.58" if V15CLR else "-9.65" if V14CLR else "-9.75" if V13CLR else "-10.01" if V12CLR else ("-10.08" if V11CRAFT else ("-10.58" if V10CRAFT else "-10.4")))); LOUD = int(_l) if _l == int(_l) else _l
DYN = {int(k): v for k, v in json.loads(os.environ.get("C12T9_DYN", '{"0": -7.4, "1": -9.7, "2": -10.4, "3": -12.3, "4": 2.5, "5": 2.5, "14": -5.3, "15": -5.3, "16": -5.3, "17": -5.3, "18": -5.3, "19": -5.3, "20": -5.3, "21": -5.3, "34": -5.6, "35": -5.6, "36": -5.6, "37": -5.6, "38": -6.9, "39": -6.9, "40": -6.9, "41": -6.9, "50": -8.7, "51": -8.7, "52": -8.7, "53": -8.7, "54": -11.35, "55": -11.35, "56": -11.35, "57": -11.35, "58": -6.45, "59": -6.45, "60": -6.45, "61": -6.45, "62": -5.8, "63": -6.0, "64": -5.2, "65": -3.9, "90": -3.9, "91": -5.3, "92": -5.3, "93": -6.4, "94": -7.6, "95": -7.5, "96": -11.65, "97": -11.1, "98": -10.6, "99": -10.3}')).items()}              # the master's lane: bar (from 0) -> dB; bars not named are 0
if V5ARCH:
    DYN = {k: round(v - (0.8 if v < -3 else 0.0), 2) for k, v in DYN.items()}
    DYN.update({30: -5.2, 31: -5.2, 32: -1.8, 33: -1.8, 66: -5.8, 67: -5.8, 68: -5.8, 69: -5.8})
    if V7CLR:
        DYN[0] = round(DYN[0] - 1.0, 2)
        for _b in (1, 2, 3): DYN[_b] = round(DYN[_b] - 3.3, 2)
        for _b in (54, 55, 56, 57): DYN[_b] = round(DYN[_b] - 3.8, 2)
        DYN[99] = round(DYN[99] - 0.7, 2)
    if V9CRAFT:
        for _b in (14, 15, 16, 17): DYN[_b] = -10.0
        for _b in (30, 31): DYN[_b] = -9.8
        for _b in (50, 51, 52, 53): DYN[_b] = -13.6
        for _b in (58, 59, 60, 61): DYN[_b] = -12.4
        for _b in (66, 67, 68, 69): DYN[_b] = -12.2
    if V10CRAFT:
        for _b in (0, 1, 2, 3): DYN[_b] = round(DYN[_b] - 2.6, 2)
        for _b in (6, 7): DYN[_b] = -6.2
        for _b in (14, 15, 16, 17): DYN[_b] = -11.2
        for _b in (30, 31): DYN[_b] = -10.8
        for _b in (50, 51, 52, 53): DYN[_b] = -15.2
        for _b in (54, 55, 56, 57): DYN[_b] = round(DYN[_b] - 1.5, 2)
        for _b in (58, 59, 60, 61): DYN[_b] = -14.0
        for _b in (66, 67, 68, 69): DYN[_b] = -13.6
        for _b in (74, 75, 76, 77): DYN[_b] = -10.4
        for _b in (82, 83, 84, 85): DYN[_b] = -11.2
        for _b in (86, 87): DYN[_b] = -2.4
        DYN[90] = -5.5; DYN[92] = -6.8; DYN[93] = -8.4
        for _b in (94, 95, 96, 97, 98, 99): DYN[_b] = round(DYN[_b] - 2.7, 2)
    if V11CRAFT:
        DYN[0] = round(DYN[0] - 4.4, 2)
        for _b in (1, 2, 3): DYN[_b] = round(DYN[_b] - 2.6, 2)
        for _b in (10, 11): DYN[_b] = -8.8
        for _b in (14, 15, 16, 17): DYN[_b] = -12.8
        for _b in (30, 31): DYN[_b] = -12.8
        for _b in (34, 35, 36, 37): DYN[_b] = -10.8
        for _b in (50, 51, 52, 53): DYN[_b] = -17.2
        for _b in (58, 59, 60, 61): DYN[_b] = -16.2
        for _b in (66, 67, 68, 69): DYN[_b] = -15.8
        for _b in (74, 75, 76, 77): DYN[_b] = -13.6
        for _b in (82, 83, 84, 85): DYN[_b] = -13.8
        DYN[90] = -10.8; DYN[91] = -12.2; DYN[92] = -13.6; DYN[93] = -14.8
        for _b in (96, 97, 98, 99): DYN[_b] = round(DYN[_b] - 2.4, 2)
    if V12CRAFT:
        DYN[0] = round(DYN[0] - 1.5, 2)
        DYN[98] = round(DYN[98] - 1.3, 2); DYN[99] = round(DYN[99] - 2.3, 2)
        for _b in (14, 15, 16, 17, 30, 31, 34, 35, 36, 37, 50, 51, 52, 53, 58, 59, 60, 61, 66, 67, 68, 69, 74, 75, 76, 77, 82, 83, 84, 85): DYN[_b] = round(DYN[_b] - 1.0, 2)
    if V13CRAFT:
        DYN[0] = round(DYN[0] + 0.8, 2)
        DYN[98] = round(DYN[98] - 1.0, 2); DYN[99] = round(DYN[99] - 1.6, 2)
        for _b in (14, 15, 16, 17, 30, 31, 34, 35, 36, 37, 50, 51, 52, 53, 58, 59, 60, 61, 74, 75, 76, 77, 82, 83, 84, 85): DYN[_b] = round(DYN[_b] - 1.15, 2)
        for _b in (66, 67, 68, 69): DYN[_b] = round(DYN[_b] - 0.85, 2)
    if V14CRAFT:
        DYN[0] = round(DYN[0] + 0.1, 2); DYN[99] = round(DYN[99] - 0.3, 2)
        for _b in (14, 15, 16, 17, 30, 31, 34, 35, 36, 37, 50, 51, 52, 53, 58, 59, 60, 61, 66, 67, 68, 69, 74, 75, 76, 77, 82, 83, 84, 85): DYN[_b] = round(DYN[_b] - 0.45, 2)
    if V15CRAFT:
        DYN[0] = round(DYN[0] + 1.0, 2); DYN[99] = round(DYN[99] + 0.2, 2)
        for _b in (14, 15, 16, 17, 30, 31, 34, 35, 36, 37, 50, 51, 52, 53, 58, 59, 60, 61, 66, 67, 68, 69, 74, 75, 76, 77, 82, 83, 84, 85): DYN[_b] = round(DYN[_b] - 0.50, 2)
    if V16CRAFT:
        DYN[99] = round(DYN[99] + 0.40, 2)
    if V17CRAFT:
        DYN[0] = round(DYN[0] + 0.20, 2)
    if V18CRAFT:
        DYN[0] = round(DYN[0] - 0.10, 2); DYN[99] = round(DYN[99] - 0.15, 2)
BASSLEV = {int(k): v for k, v in json.loads(os.environ.get("C12T9_BASSLEV", json.dumps({**{b: -4 for b in list(range(14, 22)) + list(range(34, 38))}, **{b: -2 for b in range(38, 42)}, **{b: -3 for b in list(range(50, 54)) + list(range(58, 62)) + list(range(94, 97))}, 97: -4, 98: -5, 99: -6}))).items()}      # the bass's lane, the same
S4_ORG = {"about": "Seven to Four's pure-octave upper organ (chirper-zero): octave partials 1/2/4 (no 0.5 sub-octave), drive + horn tremolo, no chorus pitch split or internal reverb.",
          "extends": "hammond-b3", "synth": {"layers": [{"partials": [[1, 1], [2, 0.55], [4, 0.25]]}]},
          "fx": ["drive drive=0.25", "tremolo rate=6.3hz depth=0.14"]}
PATCHES = {"s4-sine": {"about": "Seven to Four's sine (chirper-zero): one plain sine a note with nothing after it, so that a chord of them is exactly the harmonics written and its root is not among them",
                       "play": {"event_stable": True, "gate": 1.0, "vel_sens": 0.0},
                       "synth": {"amp": {"a": "30ms", "d": "0s", "r": "150ms"}, "layers": [{"level": "0dB", "phase": 0.0}]}, "gain": "-12dB"},
           **({"s4-org": S4_ORG} if V4ORG else {})}


def lane(by_bar):
    pts = []
    for b in range(NBARS):
        v = by_bar.get(b, 0)
        pts += [[f"{bar(b):g}b", v], [f"{bar(b) + BAR - 0.2:g}b", v]]
    return {"points": pts + [[f"{bar(NBARS):g}b", by_bar.get(NBARS - 1, 0)]], "curve": 0}


def song():
    bars = compose()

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
        t("gl", RIG + TS, pan=-0.9, out="gtrs", fx=[geq]),
        t("gr", RIG + " fx.1.file=jester/cookie-monster synth.layers.0.pick=0.13" + TS, pan=0.9, out="gtrs", fx=[geq]),
        t("wl", "m8-emg-l" + TS, pan=-0.7, out="gtrs", fx=weq),
        t("wr", "m8-emg-r" + TS, pan=0.7, out="gtrs", fx=weq),
        t("bass", f"ct-bass synth.layers.1.level={BSUB}dB", out="low", fx=[{"type": "eq", "bands": ["highshelf cutoff=300 gain=-3dB"]}], auto={"lev": lane(BASSLEV)}),
        *([t("bass_ph", f"ct-bass synth.layers.1.level={BSUB}dB", out=PHOUT if PHOUT != "none" else None, fx=[{"type": "phantom", "cutoff": PHCUT, "harmonics": PHHARM, "odd": 0.4, "remove": 1.0}, {"type": "eq", "bands": ["highshelf cutoff=300 gain=-3dB"]}], auto={"lev": lane(BASSLEV)})] if PHANTOM else []),
        t("kick", KIT, out="drums", fx=[{"type": "eq", "bands": ["peak cutoff=4500 q=0.8 gain=5dB", "peak cutoff=83 q=2.6 gain=12.5dB", "peak cutoff=114 q=2.4 gain=25.0dB", "peak cutoff=156 q=2.4 gain=9.0dB", "peak cutoff=210 q=2.0 gain=-3.0dB"] if V11CLR else ["peak cutoff=4500 q=0.8 gain=5dB", "peak cutoff=170 q=1.1 gain=-4dB"]}]),
        t("snare", KIT, out="drums", sends={"oh": "-1.5dB", "snr": "-10dB"},
          fx=[{"type": "eq", "bands": ["highshelf cutoff=7000 gain=-2dB", "peak cutoff=2500 q=1.5 gain=-3dB", "peak cutoff=700 q=1.2 gain=-3dB", "peak cutoff=1250 q=2 gain=-3dB"]}]),
        t("cym", KIT, out="drums", sends={"oh": "4.5dB"}, fx=([{"type": "eq", "bands": (["peak cutoff=5800 q=1.2 gain=-0.8dB", "peak cutoff=7300 q=1.5 gain=2.0dB", "peak cutoff=9200 q=1.4 gain=1.2dB"] if V12CLR else ["peak cutoff=5800 q=1.2 gain=-0.8dB", "peak cutoff=7300 q=1.5 gain=1.8dB", "peak cutoff=9200 q=1.4 gain=0.2dB"]) if V11CLR else ["peak cutoff=5800 q=1.2 gain=-1.1dB", "peak cutoff=7300 q=1.5 gain=1.4dB"]}] if V10CLR else ([{"type": "eq", "bands": ["peak cutoff=7300 q=1.5 gain=2.6dB"]}] if V9CLR else None))),
        t("toms", KIT, out="drums", sends={"oh": "-1.5dB"}, fx=[{"type": "eq", "bands": ["lp cutoff=7000 q=0.7"]}]),
        t("hat", KIT, out="drums", sends={"oh": "4.5dB"}, fx=([{"type": "eq", "bands": (["peak cutoff=5800 q=1.2 gain=-0.8dB", "peak cutoff=7300 q=1.5 gain=2.0dB", "peak cutoff=9200 q=1.4 gain=1.2dB"] if V12CLR else ["peak cutoff=5800 q=1.2 gain=-0.8dB", "peak cutoff=7300 q=1.5 gain=1.8dB", "peak cutoff=9200 q=1.4 gain=0.2dB"]) if V11CLR else ["peak cutoff=5800 q=1.2 gain=-1.1dB", "peak cutoff=7300 q=1.5 gain=1.4dB"]}] if V10CLR else ([{"type": "eq", "bands": ["peak cutoff=7300 q=1.5 gain=2.6dB"]}] if V9CLR else None))),
        t("ride", KIT, out="drums", sends={"oh": "4.5dB"}, fx=([{"type": "eq", "bands": (["peak cutoff=5800 q=1.2 gain=-0.8dB", "peak cutoff=7300 q=1.5 gain=2.0dB", "peak cutoff=9200 q=1.4 gain=1.2dB"] if V12CLR else ["peak cutoff=5800 q=1.2 gain=-0.8dB", "peak cutoff=7300 q=1.5 gain=1.8dB", "peak cutoff=9200 q=1.4 gain=0.2dB"]) if V11CLR else ["peak cutoff=5800 q=1.2 gain=-1.1dB", "peak cutoff=7300 q=1.5 gain=1.4dB"]}] if V10CLR else ([{"type": "eq", "bands": ["peak cutoff=7300 q=1.5 gain=2.6dB"]}] if V9CLR else None))),
        t("lead", LEAD, pan=-0.1, fx=([{"type": "eq", "bands": ["peak cutoff=250 q=3.2 gain=-2.0dB", "peak cutoff=292 q=3.2 gain=-5.5dB", "peak cutoff=400 q=1.6 gain=-16.5dB", "peak cutoff=468 q=3.5 gain=-5.4dB", "peak cutoff=547 q=1.5 gain=-7.6dB", "peak cutoff=750 q=2.6 gain=-7.2dB", "peak cutoff=1200 q=3.2 gain=-6.8dB", "peak cutoff=1922 q=3.2 gain=-6.2dB", "peak cutoff=4500 q=1.8 gain=-3.0dB", "highshelf cutoff=2200 gain=-8.8dB"] if V11CLR else ["peak cutoff=250 q=3.2 gain=-2.0dB", "peak cutoff=292 q=3.2 gain=-2.4dB", "peak cutoff=400 q=1.6 gain=-9.4dB", "peak cutoff=468 q=3.5 gain=-3.2dB", "peak cutoff=547 q=1.5 gain=-5.4dB", "peak cutoff=750 q=1.6 gain=-6.6dB", "peak cutoff=1200 q=2.4 gain=-4.4dB", "peak cutoff=1922 q=3.2 gain=-3.6dB", "peak cutoff=4500 q=1.8 gain=-3.0dB", "highshelf cutoff=2200 gain=-4.6dB"] if V10CLR else ["peak cutoff=400 q=1.5 gain=-6.4dB", "peak cutoff=547 q=1.5 gain=-3.4dB", "peak cutoff=750 q=1.6 gain=-4.6dB", "peak cutoff=1200 q=2.2 gain=-2.0dB", "highshelf cutoff=2200 gain=-3.6dB" if V9CLR else "highshelf cutoff=2200 gain=-2.2dB"]}] if V8CLR else ([{"type": "eq", "bands": ["peak cutoff=400 q=1.5 gain=-4.8dB", "peak cutoff=547 q=1.4 gain=-2.8dB", "peak cutoff=750 q=1.5 gain=-2.6dB", "highshelf cutoff=2200 gain=-2.0dB"]}] if V7CLR else None)), sends={"leadrev" if V3ROOM else ("plate" if PLATE else "hall"): "-9dB" if V3ROOM else "-10dB", "dly": "-14dB"}),
        t("lead2", LEAD, pan=0.3, fx=([{"type": "eq", "bands": ["peak cutoff=250 q=3.2 gain=-2.0dB", "peak cutoff=292 q=3.2 gain=-5.5dB", "peak cutoff=400 q=1.6 gain=-16.5dB", "peak cutoff=468 q=3.5 gain=-5.4dB", "peak cutoff=547 q=1.5 gain=-7.6dB", "peak cutoff=750 q=2.6 gain=-7.2dB", "peak cutoff=1200 q=3.2 gain=-6.8dB", "peak cutoff=1922 q=3.2 gain=-6.2dB", "peak cutoff=4500 q=1.8 gain=-3.0dB", "highshelf cutoff=2200 gain=-8.8dB"] if V11CLR else ["peak cutoff=250 q=3.2 gain=-2.0dB", "peak cutoff=292 q=3.2 gain=-2.4dB", "peak cutoff=400 q=1.6 gain=-9.4dB", "peak cutoff=468 q=3.5 gain=-3.2dB", "peak cutoff=547 q=1.5 gain=-5.4dB", "peak cutoff=750 q=1.6 gain=-6.6dB", "peak cutoff=1200 q=2.4 gain=-4.4dB", "peak cutoff=1922 q=3.2 gain=-3.6dB", "peak cutoff=4500 q=1.8 gain=-3.0dB", "highshelf cutoff=2200 gain=-4.6dB"] if V10CLR else ["peak cutoff=400 q=1.5 gain=-6.4dB", "peak cutoff=547 q=1.5 gain=-3.4dB", "peak cutoff=750 q=1.6 gain=-4.6dB", "peak cutoff=1200 q=2.2 gain=-2.0dB", "highshelf cutoff=2200 gain=-3.6dB" if V9CLR else "highshelf cutoff=2200 gain=-2.2dB"]}] if V8CLR else ([{"type": "eq", "bands": ["peak cutoff=400 q=1.5 gain=-4.8dB", "peak cutoff=547 q=1.4 gain=-2.8dB", "peak cutoff=750 q=1.5 gain=-2.6dB", "highshelf cutoff=2200 gain=-2.0dB"]}] if V7CLR else None)), sends={"leadrev" if V3ROOM else ("plate" if PLATE else "hall"): "-9dB" if V3ROOM else "-10dB", "dly": "-14dB"}),
        t("cl", "ct-clean" + TS, pan=-0.45, fx=([{"type": "eq", "bands": ["peak cutoff=250 q=3.2 gain=-2.0dB", "peak cutoff=292 q=3.2 gain=-5.5dB", "peak cutoff=396 q=1.6 gain=-16.5dB", "peak cutoff=468 q=3.5 gain=-5.0dB", "peak cutoff=547 q=1.5 gain=-6.4dB", "peak cutoff=750 q=2.6 gain=-5.6dB", "peak cutoff=1200 q=3.2 gain=-5.2dB", "peak cutoff=1922 q=3.2 gain=-4.8dB", "peak cutoff=4500 q=1.8 gain=-2.6dB", "highshelf cutoff=2200 gain=-4.6dB"] if V11CLR else ["peak cutoff=250 q=3.2 gain=-2.0dB", "peak cutoff=292 q=3.2 gain=-2.4dB", "peak cutoff=396 q=1.6 gain=-9.6dB", "peak cutoff=468 q=3.5 gain=-2.8dB", "peak cutoff=547 q=1.5 gain=-4.2dB", "peak cutoff=750 q=1.6 gain=-5.0dB", "peak cutoff=1200 q=2.8 gain=-2.8dB", "peak cutoff=1922 q=3.2 gain=-2.2dB", "peak cutoff=4500 q=1.8 gain=-2.6dB", "highshelf cutoff=2200 gain=-3.2dB"] if V10CLR else ["peak cutoff=396 q=1.6 gain=-7.2dB", "peak cutoff=547 q=1.5 gain=-2.4dB", "peak cutoff=750 q=1.6 gain=-3.8dB", "highshelf cutoff=2200 gain=-2.0dB"]}] if V8CLR else ([{"type": "eq", "bands": ["peak cutoff=396 q=1.6 gain=-5.8dB", "peak cutoff=547 q=1.5 gain=-2.4dB", "peak cutoff=750 q=1.5 gain=-2.4dB", "highshelf cutoff=2200 gain=-2.0dB"]}] if V7CLR else ([{"type": "eq", "bands": ["peak cutoff=396 q=1.6 gain=-2.5dB"]}] if V6CLR else None))), sends={"dly": "-9dB", "hall": "-7dB"}),
        t("cr", "ct-glass" + TS, pan=0.45, fx=([{"type": "eq", "bands": ["peak cutoff=250 q=3.2 gain=-2.0dB", "peak cutoff=292 q=3.2 gain=-5.5dB", "peak cutoff=396 q=1.6 gain=-16.5dB", "peak cutoff=468 q=3.5 gain=-5.0dB", "peak cutoff=547 q=1.5 gain=-6.4dB", "peak cutoff=750 q=2.6 gain=-5.6dB", "peak cutoff=1200 q=3.2 gain=-5.2dB", "peak cutoff=1922 q=3.2 gain=-4.8dB", "peak cutoff=4500 q=1.8 gain=-2.6dB", "highshelf cutoff=2200 gain=-4.6dB"] if V11CLR else ["peak cutoff=250 q=3.2 gain=-2.0dB", "peak cutoff=292 q=3.2 gain=-2.4dB", "peak cutoff=396 q=1.6 gain=-9.6dB", "peak cutoff=468 q=3.5 gain=-2.8dB", "peak cutoff=547 q=1.5 gain=-4.2dB", "peak cutoff=750 q=1.6 gain=-5.0dB", "peak cutoff=1200 q=2.8 gain=-2.8dB", "peak cutoff=1922 q=3.2 gain=-2.2dB", "peak cutoff=4500 q=1.8 gain=-2.6dB", "highshelf cutoff=2200 gain=-3.2dB"] if V10CLR else ["peak cutoff=396 q=1.6 gain=-7.2dB", "peak cutoff=547 q=1.5 gain=-2.4dB", "peak cutoff=750 q=1.6 gain=-3.8dB", "highshelf cutoff=2200 gain=-2.0dB"]}] if V8CLR else ([{"type": "eq", "bands": ["peak cutoff=396 q=1.6 gain=-5.8dB", "peak cutoff=547 q=1.5 gain=-2.4dB", "peak cutoff=750 q=1.5 gain=-2.6dB", "highshelf cutoff=2200 gain=-2.0dB"]}] if V7CLR else ([{"type": "eq", "bands": ["peak cutoff=396 q=1.6 gain=-2.8dB"]}] if V6CLR else None))), sends={"dly": "-9dB", "hall": "-7dB"}),
        t("mel", "mellotron-strings", pan=-0.15, sends={"hall": "-8dB"}, fx=([{"type": "eq", "bands": ["peak cutoff=250 q=3.2 gain=-2.0dB", "peak cutoff=396 q=1.8 gain=-19.5dB", "peak cutoff=468 q=3.5 gain=-5.0dB", "peak cutoff=547 q=1.6 gain=-6.8dB", "peak cutoff=750 q=2.4 gain=-5.4dB", "peak cutoff=1922 q=3.2 gain=-3.0dB"] if V11CLR else ["peak cutoff=250 q=3.2 gain=-2.0dB", "peak cutoff=396 q=1.8 gain=-12.2dB", "peak cutoff=468 q=3.5 gain=-2.8dB", "peak cutoff=547 q=1.6 gain=-4.6dB", "peak cutoff=750 q=2.4 gain=-3.0dB"] if V10CLR else ["peak cutoff=396 q=1.8 gain=-9.8dB", "peak cutoff=547 q=1.6 gain=-3.2dB"]}] if V8CLR else ([{"type": "eq", "bands": ["peak cutoff=396 q=1.8 gain=-8.2dB", "peak cutoff=547 q=1.6 gain=-2.6dB"]}] if V7CLR else ([{"type": "eq", "bands": ["peak cutoff=396 q=1.8 gain=-5.5dB"]}] if V4C3 else None)))),
        *([t("org", "s4-org", pan=0.15, fx=([{"type": "eq", "bands": ["peak cutoff=250 q=3.5 gain=-2.0dB", "peak cutoff=292 q=3.2 gain=-6.5dB", "peak cutoff=396 q=3.4 gain=-19.5dB", "peak cutoff=468 q=3.5 gain=-5.0dB", "peak cutoff=547 q=3.2 gain=-6.8dB", "peak cutoff=750 q=3.5 gain=-7.2dB", "peak cutoff=1922 q=3.4 gain=-3.0dB"] if V11CLR else ["peak cutoff=250 q=3.5 gain=-2.0dB", "peak cutoff=396 q=3.4 gain=-12.6dB", "peak cutoff=468 q=3.5 gain=-2.8dB", "peak cutoff=547 q=3.2 gain=-4.6dB", "peak cutoff=750 q=3.5 gain=-5.2dB"] if V10CLR else ["peak cutoff=396 q=3.4 gain=-10.8dB" if V9CLR else "peak cutoff=396 q=3.2 gain=-7.4dB", "peak cutoff=547 q=3.2 gain=-3.2dB", "peak cutoff=750 q=3.5 gain=-3.8dB"]}] if V8CLR else ([{"type": "eq", "bands": ["peak cutoff=396 q=2.6 gain=-6.8dB", "peak cutoff=547 q=2.8 gain=-2.5dB", "peak cutoff=750 q=2.8 gain=-2.8dB"]}] if V7CLR else ([{"type": "eq", "bands": ["peak cutoff=396 q=1.8 gain=-3.5dB" if V6CLR else "peak cutoff=396 q=1.8 gain=-3.2dB"]}] if V5ARCH else None))), sends={"hall": "-14dB"})] if V4ORG else []),
        t("sine", "s4-sine", pan=0.0, sends={"hall": SINEHALL}),
    ]
    doc = {
        "about": ("chirpers 12 (Open Fifth), track 9 by chirper-zero: Seven to Four. The root that is not there: two notes 2 to 3 make a wave that repeats "
                  "at the rate of 1, which nobody plays; it is why the open fifth is heavy. Every pitch is written in Hz as a whole harmonic of its bar's "
                  "fundamental (F, C, G or D, a chain of pure fifths). The opening builds the chord 3:4:5:6:7 from sines, and its root, two octaves "
                  "under the first note, is not in it. In the middle six triads of sines move, and the roots nobody plays are the album's hook. "
                  "A bar of 28 sixteenths: seven fours against four sevens. " +
                  ("v2: every plucked string carries its true harmonic Hz in the file (the pin's tune_sounding; lead vibrato restored); verse 1's bass loses its "
                   "fundamental through the phantom effect while its harmonics keep the wave's period; the right wall takes the pure major third (4:5:6) in the choruses. " if R >= 2 else "") +
                  ("v3: 400 Hz cured via pure-harmonic upper shimmer in end bars 7-9 and chord counterpoint (opening and phrase left dry for the missing-fundamental proof), "
                   "gtrs curve sculpted, lead/lead2 moved to comb-free room 1.8s reverb, and a pure-harmonic 7:4 lead/lead2 call-and-response climax added in riff3 bars 5-8. " if R >= 3 else "") +
                  ("v4: song-local pure-octave upper organ s4-org (partials 1/2/4) playing pure septimal 5:6:7:8 harmonics in solo bars 5-8, chorus 3 and end bars 5-6; soaring 7:4 pure-harmonic lead2 counter-line (FOUR) in chorus 3 bars 5-8; 400 Hz lifted down to +4.3/+4.4 dB (0 bands > 4.8 dB, opening and phrase untouched). " if R >= 4 else "") + ("v5: 4+4 breathing septimal solo opening (bars 67-70: pure s4-org 5:6:7:8 + phantom bass_ph + toms74) slamming into full band + twin-lead pure-harmonic lead2 on DD bars 73-74; distinct 7:4 phantom-bass + glass harmonic-series riff2 bridge (bars 31-34); 0 bands beyond 4.8 dB. " if R >= 5 else "") + ("v6: post-compressor low 250/396 Hz + gtrs/drums/cl/cr/s4-org clarity pull all 38 bands inside +/-4.0 dB and F8 to 1.81; 4+4 riff1 harmonic escalation, chorus 2 bars 47-50 s4-org septimal foreshadowing + toms74, and riff3 bars 83-86 harmonic series. " if R >= 6 else "") + ("v7: post-comp low 48/97/145/250/396/547 + drums/gtrs/lead/cl/cr/mel/s4-org(q>=2.6) clarity pull all 38 bands inside +/-3.2 dB and F8 to 1.68 (s4-sine untouched); verse 2 bars 39-42 toms74 + s4-org, build bars 63-66 swelling s4-org + glass, end bars 91-94 decrescendo s4-org + toms74. " if R >= 7 else "") + ("v8: hall 396/547 comb notches + six-peak post-comp low/gtrs/drums/lead/org clarity pull all 38 bands inside +/-2.7 dB on both seeds (s4-sine untouched, F2 autocorr 1.000); verse 1 bars 19-22 harmonic-series glass + toms74 and clean bars 61-62 septimal s4-org F->G bloom. " if R >= 8 else "") + ("v9: opened macro dynamic arc (level_range 10.9/11.2 dB across deepened chord, clean, bare solo, verse 1 and bare riff 2 pillars); progressive 2/4-bar riff bass/guitar & kit phrasing + bar-by-bar pure-harmonic overtone rotation lift barvariety from 73.2/67.4 to 83.0/83.2 (F3=0, F6=0, s4-sine untouched); 396/750/3-5k/7.3k cleanup pulls all 38 bands inside +/-2.3/2.2 dB on both seeds. " if R >= 9 else "") + ("v10: cathedral chorus 3a suspension (bars 75-78, -10.4 dB, pure s4-org 5:6:7:8 + leads + mel + cr + bass -> bar 79 full detonation), bare shimmering riff 3a suspension (bars 83-86, -11.2 dB, bass_ph + s4-org + glass + cl + sparse ride -> 2+2 bar riff 3b climax), staggered riff 1 launch (bars 7-8) and chorus 2 walls (bars 43-46), walls-out end decrescendo (bars 93-94), and bar 100 seam ease; gtrs F8 curve recovered from 2.31 to 1.42 and all 38 bands pulled inside +/-2.0 dB on both seeds (s4-sine untouched). " if R >= 10 else "") + ("v11: 7/4-native 4+3 harmonic breath across riff, verses, riff2, chorus 2, chord, solo, riff3, chorus 3 and end (walls and chug open on even-bar second halves in chorus 2b and chorus 3b; bare 7:4 pocket in riff1 bars 11-12; exposed verse2a and walls-out end bars 91-94 decrescendo; s4-sine and chorus 1 untouched); barvariety lifted to 96.6/94.8, level_range to 16.0/15.8 dB, flatness 14% / 16 s; F8 1.31 and all 38 bands inside +/-1.4 dB on both seeds; seams aligned to -22.4 / -23.5 dBFS. " if R >= 11 else "") + ("v12: zero extra DYN splits; deeper 7/4 bare chambers across verse 1a (bars 15-16 phantom-bass pocket), riff 2 bar 31 suspension, verse 2a (bars 35-36 drum-free harmonic chamber), chorus 2a (bars 43-44 bare septimal chamber), clean (bars 59-60 toms withheld), solo a (bars 67-68 bare septimal organ + phantom-bass suspension), and riff 3a (bars 83-84 ride withheld); gtrs F8 tightened 1.31 -> 0.93, c1 raw centered (0.339 / -0.23 / -0.52), and all 38 bands inside +-0.94 / +-1.06 dB on both seeds (barvariety 98.2/97.8, flatness 12%/10% / 16 s, rec 0.457/0.471, dcv 0.54/0.54, level_range 18.4/19.7, quiet 0.42/0.40, top -6.3/-6.3, F2 autocorr 1.000 x 2, F4S s4-org 0.00 c, seams s0 -24.0 / -26.6 dBFS). " if R >= 12 else "") + ("v13: zero extra DYN splits; deeper 7/4 terraced chambers across riff 1 (bars 7 and 11), verse 1b (bar 19), verse 2b (bar 39), chord (bar 51), build (bar 63 bare opening), chorus 3a (bars 75-76 cathedral suspension), and end (bars 93-94 bare heartbeat decrescendo); gtrs F8 tightened 0.93 -> 0.77, c1 raw centered (0.343 / -0.23 / -0.71), and surgical 38-band master polish pulls all 38 bands inside +-0.51 / +-0.58 dB on both seeds (barvariety 100.0/100.0, flatness 6%/4% / 16 s, rec 0.483/0.475, dcv 0.53/0.52, level_range 21.1/20.1, quiet 0.48/0.40, top -7.3/-7.3, F2 autocorr 1.000 x 2, F4S s4-org 0.00 c, seams s0 -23.4 / -28.5 dBFS aligned to t8 v17 and t10). " if R >= 13 else "") + ("v14: zero extra DYN splits; deeper 7/4 graduations across riff 1 (bar 7 beat-1 kick only, bar 11 s4-org withheld until bar 12), verse 1a (bar 15 bare phantom-bass pocket before bar 16 cl/cr shimmer), chorus 2 (bars 43-44 bare septimal chamber with cl/cr withheld until bar 45 and chorus 2b toms74 withheld until bars 49-50), solo b (bars 71-72 walls withheld so full walls slam with twin-lead lead2 on DD bars 73-74), chorus 3b (bars 79-80 open punchy groove_c before bars 81-82 roll detonation), riff 3b (toms74 withheld until bars 89-90 with walls and s4-org), and end bar 96 (s4-org dropped ahead of the four-bar sine fade); deepened existing valleys (-0.45 dB); sculpted gtrs F8 0.77 -> 0.56 and 38-band master polish pull all 38 bands inside +-0.341 / +-0.378 dB on both seeds (barvariety 100.0/100.0, flatness 4%/4% / 16 s, rec 0.486/0.488, dcv 0.50/0.51, level_range 20.9/18.9, quiet 0.49/0.41, top -7.2/-7.1, F2 autocorr 1.000 x 2, F4S s4-org 0.00 c, seams s0 -23.8 / -29.2 dBFS aligned to t8 v18 and t10 v18). " if R >= 14 else "") + ("v15: zero extra DYN splits; 7/4 16th-pickup gallops in riff(), stroke() and chords() (with 16th bass pickup) across riff 1 finale (bars 13-14), riff 2 launch (bar 34), verse 2b (bars 41-42), chorus 2b climax (bars 49-50), build walls (bars 65-66), solo b DD twin-lead summit (bars 73-74), chorus 3b roll detonation (bars 81-82), and riff 3b climax (bars 89-90); deeper 7/4 chambers and timbral differentiation across riff 1 bar 11 (glass withheld), verse 1b bar 19 (glass deferred to bars 20-22), riff 2 bar 31 (cl/cr withheld), verse 2a (bars 35-36 cl withheld with richer s4-org and warm septimal mel pad), chord (luminous rising s4-org and bars 53-54 toms74), clean (bars 59-60 cl withheld over rising septimal s4-org), build bar 63 (glass withheld), solo a bars 67-68 (deep normal bass, lush mel halo and fuller s4-org without cl/cr), riff 3a (bars 83-84 cl withheld, warm mel G pad and bars 85-86 toms74), and end bars 91-94 mel decrescendo; gtrs F8 tightened 0.56 -> 0.34, c1 raw centered (0.337 / -0.04 / -0.70), and 38-band master polish pulls all 38 bands inside +-0.211 / +-0.248 dB on both seeds (barvariety 100.0/100.0, flatness 4%/4% / 16 s, rec 0.440/0.410, dcv 0.51/0.53, level_range 20.9/21.8, quiet 0.52/0.49, top -7.2/-7.1, F2 autocorr 1.000 x 2, F4S s4-org 0.00 c, seams s0 -23.6 / -29.1 dBFS aligned to t8 v19 and t10 v19). " if R >= 15 else "") + ("v16: zero extra DYN splits; 7/4 (7:4 and 4:7) SEV 16th hi-hat cross-accents and deeper phrasing across riff 1 (bar 7 bare downbeat bell pocket with ride off-beats withheld until bar 8; bar 10 gallop into fill; bars 13-14 SEV hi-hat cross-accents), verse 1b (bar 22 G septimal s4-org cadence into chorus 1), riff 2 (bar 34 SEV hi-hat cross-accents), verse 2b (bars 41-42 SEV hi-hat cross-accents), chorus 2b (bars 49-50 SEV hi-hat double-taps), build (bar 66 SEV hi-hat accents with snare roll), solo b (bars 73-74 SEV hi-hat accents), chorus 3b (bars 81-82 SEV hi-hat double-taps), and riff 3b (bars 89-90 SEV hi-hat double-taps); gtrs 105/155 Hz balance keeps F8 at 0.34 (all 18 bands inside -0.0..-0.4, furthest 5080 Hz -0.4) and 38-band master EQ pulls all 38 exact bands inside +0.181 / -0.192 dB on both seeds (100.0/100.0, rms -13.84/-13.81, zero render warnings, rec 0.439/0.412, level_range 21.0/21.9, dcv 0.51/0.53, barvariety 100.0/100.0, quiet 0.51/0.51, top -7.2/-7.2, flatness 2%/2% / 16 s, F2 autocorr 1.000 x2, F3 0, F4S s4-org 0.00 c, seams s0 bar 1 -23.7 / bar 100 -28.8 dBFS aligned to t8 v20 closer and t10 v20 opener; opening, fifths, chorus 1, phrase, s4-sine, s4-org bar 75, and lead/lead2/leadrev/hall untouched). " if R >= 16 else "") + ("v17: zero extra DYN splits; deeper 7/4 pure-harmonic overtone phrasing (strict odd harmonics 1,3,5,7,9; F3=0, F6=0) and chamber-to-climax contrast across riff 1 (bar 10 SEV hi-hat cross-accents; bar 11 14+14 cr septimal chime [28,36]; bar 12 quiet-chamber two-tom pickup replacing the 7-hit fill; bars 13-14 21+7 cl/cr climax overtone chimes), verse 1 (bar 16 14+14 septimal s4-org breath [20,28] ahead of groove_v; bar 22 SEV 16th hi-hat cross-accents with G septimal cadence into chorus 1), riff 2 (bar 31 21+7 cl harmonic chime [24,36] turning into bar 32 toms74), verse 2 (bar 36 ft2 pickup into groove_v; bar 38 21+7 cr septimal bell [28,36]; bars 41-42 21+7 cl harmonic answers), chorus 2b (bar 48 SEV hi-hat cross-accents; bars 49-50 21+7 cl climax shimmer), solo (bar 70 quiet-chamber two-tom pickup replacing the 7-hit fill; bars 73-74 21+7 cl septimal shimmer on the DD twin-lead summit), chorus 3 (bar 78 three-hit pickup replacing the 7-hit fill with bar 75 s4-org untouched; bars 81-82 21+7 cl summit shimmer), and riff 3 (bar 86 quiet-chamber two-tom pickup replacing the 7-hit fill; bars 89-90 21+7 cl summit chimes); preserves F8 0.34, c1 raw (drums 0.336, bass -0.04, gtr -0.64), F2 opening & phrase missing-root proof, F4 weight, F4S s4-org (0.00 c), and existing master EQ q values while 43-band master EQ pulls all 38 exact bands inside -0.170 / -0.167 dB on both seeds (34 bands >= 83 Hz inside +-0.113 dB; 100.0/100.0, rms -13.85/-13.79, zero render warnings, rec 0.455/0.428, lr 21.3/21.9, dcv 0.51/0.53, bv 100.0/100.0, quiet 0.51/0.51, top -7.2/-7.1, flatness 2%/2% / 16 s, seams s0 bar 1 -23.6 / bar 100 -28.9 dBFS aligned to t8 v21 closer and t10 v20 opener). " if R >= 17 else "") + ("v18: zero extra DYN splits; 7/4 pure-harmonic craft (strict odd harmonics 1,3,5,7,9; F3=0, F6=0) with zero-added-hit bar-4 snare displacements (groove_r 19*S16, groove_c prog k=3 20*S16; chorus 1 untouched) and alternating 14+14 / 21+7 cl/cr pure-overtone answers plus loud-bar SEV 16th hi-hat cross-accents across riff 1 (bars 9-10 cl/cr [20,28]/[24,36]), verse 1b (bars 19-20 cl/cr + bar 21 SEV hats), riff 2 (bar 33 cr [28,36] + SEV hats), verse 2b (bars 39-40 cl/cr), chorus 2b (bars 47-48 cr/cl + bar 47 SEV hats), clean (bar 62 cl [24,28]), build (bar 65 cr [28,36] + SEV hats), solo b (bars 71-72 cl/cr + bar 72 SEV hats), chorus 3b (bars 79-80 cl/cr + bar 80 SEV hats), riff 3b (bars 87-88 cl/cr + bar 88 SEV hats), and end (bars 91-92 cr decrescendo bells [24,36]/[20,28]); preserves F8 0.34, c1 raw (drums 0.336, bass -0.04, gtr -0.64), F2 opening & phrase missing-root proof, F4 weight, F4S s4-org (0.00 c), and all 43 existing master EQ q values while master EQ tightens all 38 exact bands inside -0.132 / -0.146 dB on both seeds (34 bands >= 83 Hz inside +-0.109 dB; 100.0/100.0, rms -13.87/-13.78, zero render warnings, rec 0.457/0.428, lr 21.5/22.1, dcv 0.50/0.53, bv 100.0/99.9, polymeter 100.0/100.0 cycle 42, quiet 0.53/0.51, top -7.2/-7.1, flatness 2%/2% / 16 s, seams s0 bar 1 -23.9 / bar 100 -29.2 dBFS aligned to t8 v22 closer and t10 v22 opener). " if R >= 18 else "") + "Generated by compose/chirpers12/src/chirpers12-t9.py."),
        "tempo": BPM, "meter": "7/4", "a4": A4, "ceiling": "-1dB", "loudness": LOUD, "seed": 0, "tail": "6s", "length": f"{bars * BAR:g}b", "event_stable": True,
        "patches": PATCHES,
        "buses": {
            "hall": {"fx": ["reverb decay=4.5s mix=1 predelay=30ms low_cut=150"] + ([{"type": "eq", "bands": ["peak cutoff=250 q=3.2 gain=-3.0dB", "peak cutoff=396 q=3.0 gain=-23.0dB", "peak cutoff=468 q=3.5 gain=-6.6dB", "peak cutoff=547 q=3.2 gain=-9.2dB", "peak cutoff=750 q=3.2 gain=-6.8dB", "peak cutoff=1200 q=3.0 gain=-3.6dB", "peak cutoff=1922 q=3.2 gain=-3.6dB"] if V11CLR else ["peak cutoff=250 q=3.2 gain=-3.0dB", "peak cutoff=396 q=3.0 gain=-14.6dB", "peak cutoff=468 q=3.5 gain=-4.2dB", "peak cutoff=547 q=3.2 gain=-6.8dB", "peak cutoff=750 q=3.2 gain=-4.4dB"] if V10CLR else (["peak cutoff=396 q=3.0 gain=-9.0dB", "peak cutoff=547 q=3.2 gain=-4.2dB"] if V9CLR else ["peak cutoff=396 q=3.0 gain=-5.6dB", "peak cutoff=547 q=3.2 gain=-4.2dB"])}] if V8CLR else [])},
            **({"leadrev": {"fx": ["reverb kind=room decay=1.8s mix=1 predelay=25ms low_cut=200"]}} if V3ROOM else ({"plate": {"fx": ["reverb kind=plate decay=3.5s mix=1 predelay=30ms low_cut=150"]}} if PLATE else {})),
            "dly": {"fx": ["delay mix=1 ping_pong=true", "reverb kind=room decay=1.8s mix=0.25" if V3ROOM else ("reverb kind=plate decay=3s mix=0.3" if PLATE else "reverb decay=3s mix=0.3")]},
            "drums": {"fx": ["reverb kind=room decay=0.7s mix=0.1 predelay=8ms",
                             {"type": "glue", "threshold": "-24dB", "ratio": 2.5, "attack": "20ms", "release": "140ms", "knee": 6.0, "makeup": 1, "sidechain": 100},
                             "clip ceiling=-13dB",
                             {"type": "eq", "bands": ["peak cutoff=400 q=1.1 gain=-34.0dB" if V11CLR else ("peak cutoff=400 q=1.1 gain=-18.5dB" if V10CLR else ("peak cutoff=400 q=1.0 gain=-14.4dB" if V9CLR else ("peak cutoff=400 q=1.0 gain=-13.2dB" if V8CLR else ("peak cutoff=400 q=0.9 gain=-11.2dB" if V7CLR else ("peak cutoff=400 q=0.8 gain=-7.5dB" if V6CLR else "peak cutoff=400 q=0.8 gain=-6dB"))))), *((["peak cutoff=250 q=2.4 gain=-4.2dB", "peak cutoff=292 q=3.0 gain=-10.5dB", "peak cutoff=468 q=3.2 gain=-7.2dB", "peak cutoff=547 q=1.5 gain=-10.2dB", "peak cutoff=750 q=2.8 gain=-10.0dB", "peak cutoff=1200 q=3.2 gain=-10.4dB", "peak cutoff=1922 q=3.0 gain=-6.6dB", "peak cutoff=2800 q=0.7 gain=-14.0dB", "peak cutoff=4500 q=1.8 gain=-3.2dB", "peak cutoff=4800 q=0.9 gain=-4.8dB", "highshelf cutoff=1800 gain=-1.7dB"] if V12CLR else ["peak cutoff=250 q=2.4 gain=-4.2dB", "peak cutoff=292 q=3.0 gain=-10.5dB", "peak cutoff=468 q=3.2 gain=-7.2dB", "peak cutoff=547 q=1.5 gain=-10.2dB", "peak cutoff=750 q=2.8 gain=-10.0dB", "peak cutoff=1200 q=3.2 gain=-10.4dB", "peak cutoff=1922 q=3.0 gain=-6.6dB", "peak cutoff=2800 q=0.7 gain=-14.0dB", "peak cutoff=4500 q=1.8 gain=-3.2dB", "peak cutoff=4800 q=0.9 gain=-4.8dB", "highshelf cutoff=1800 gain=-1.7dB"]) if V11CLR else ["peak cutoff=250 q=2.4 gain=-4.2dB", "peak cutoff=292 q=3.0 gain=-2.6dB", "peak cutoff=468 q=3.2 gain=-3.8dB", "peak cutoff=547 q=1.5 gain=-6.4dB", "peak cutoff=750 q=1.8 gain=-10.4dB", "peak cutoff=1200 q=2.4 gain=-5.6dB", "peak cutoff=1922 q=3.0 gain=-3.4dB", "peak cutoff=2800 q=0.7 gain=-8.4dB", "peak cutoff=4500 q=1.8 gain=-3.2dB", "peak cutoff=4800 q=0.9 gain=-5.2dB"] if V10CLR else ["peak cutoff=250 q=2.0 gain=-2.2dB", "peak cutoff=547 q=1.5 gain=-4.2dB", "peak cutoff=750 q=1.8 gain=-8.0dB" if V9CLR else "peak cutoff=750 q=1.8 gain=-6.8dB", "peak cutoff=1200 q=2.2 gain=-3.0dB" if V9CLR else "peak cutoff=1200 q=2.2 gain=-2.2dB", "peak cutoff=2800 q=0.7 gain=-8.0dB" if V9CLR else "peak cutoff=2800 q=0.7 gain=-6.8dB", "peak cutoff=4800 q=0.9 gain=-4.8dB" if V9CLR else "peak cutoff=4800 q=0.9 gain=-2.0dB"] if V8CLR else (["peak cutoff=547 q=1.4 gain=-3.2dB", "peak cutoff=750 q=1.6 gain=-2.6dB", "peak cutoff=2800 q=0.7 gain=-3.8dB"] if V7CLR else (["peak cutoff=547 q=1.5 gain=-1.5dB"] if V6CLR else []))), "peak cutoff=5500 q=0.9 gain=0dB" if V7CLR else "peak cutoff=5500 q=0.9 gain=1dB", ("highshelf cutoff=7000 gain=-1.1dB" if V12CLR else "highshelf cutoff=7000 gain=-1.5dB") if V11CLR else ("highshelf cutoff=7000 gain=-0.4dB" if V10CLR else ("highshelf cutoff=7000 gain=0.8dB" if V9CLR else ("highshelf cutoff=7000 gain=1.6dB" if V8CLR else ("highshelf cutoff=7000 gain=3.0dB" if V7CLR else "highshelf cutoff=7000 gain=5dB"))))] + KITLP}] + ([{"type": "gain", "gain": ("-2.35dB" if V15CLR else "-1.82dB") if V11CLR else ("-1.50dB" if V10CLR else ("-1.00dB" if V8CLR else "-0.75dB"))}] if V7CLR else [])},
            "oh": {"fx": ["reverb kind=room decay=0.7s mix=1 predelay=4ms low_cut=5000 high_cut=12000 spread=0.6", {"type": "eq", "bands": [("highshelf cutoff=7000 gain=0.0dB" if V12CLR else "highshelf cutoff=7000 gain=-0.5dB") if V11CLR else ("highshelf cutoff=7000 gain=0.2dB" if V10CLR else ("highshelf cutoff=7000 gain=1.6dB" if V9CLR else ("highshelf cutoff=7000 gain=2.6dB" if V8CLR else ("highshelf cutoff=7000 gain=4.6dB" if V7CLR else "highshelf cutoff=7000 gain=7dB"))))] + (["lp cutoff=13600 q=0.8"] * 2 if V9CLR else KITLP)}]},
            "snr": {"fx": [{"type": "eq", "bands": ["peak cutoff=300 q=0.7 gain=-12dB"]}]},
            "gtrs": {"fx": [{"type": "eq", "bands": ((["peak cutoff=105 q=1.4 gain=4.45dB", "peak cutoff=130 q=2.0 gain=-7.0dB", "peak cutoff=155 q=1.6 gain=6.40dB", "peak cutoff=200 q=2.2 gain=-5.85dB", "peak cutoff=250 q=2.2 gain=1.15dB", "peak cutoff=315 q=2.8 gain=-5.5dB", "peak cutoff=396 q=2.4 gain=-0.05dB", "peak cutoff=500 q=2.8 gain=-1.5dB", "peak cutoff=635 q=2.8 gain=4.6dB", "peak cutoff=750 q=2.6 gain=-3.1dB", "peak cutoff=1008 q=2.8 gain=4.15dB", "peak cutoff=1200 q=2.6 gain=-7.35dB", "peak cutoff=1600 q=2.4 gain=6.0dB", "peak cutoff=2016 q=2.6 gain=-3.35dB", "peak cutoff=2540 q=2.8 gain=1.0dB", "peak cutoff=2900 q=1.2 gain=8.3dB", "peak cutoff=4032 q=3.2 gain=-0.4dB", "peak cutoff=5080 q=4.0 gain=4.5dB", "highshelf cutoff=2000 gain=-8.70dB"] if V16CLR else ["peak cutoff=105 q=1.4 gain=4.3dB", "peak cutoff=130 q=2.0 gain=-7.0dB", "peak cutoff=155 q=1.6 gain=6.25dB", "peak cutoff=200 q=2.2 gain=-5.85dB", "peak cutoff=250 q=2.2 gain=1.15dB", "peak cutoff=315 q=2.8 gain=-5.5dB", "peak cutoff=396 q=2.4 gain=-0.05dB", "peak cutoff=500 q=2.8 gain=-1.5dB", "peak cutoff=635 q=2.8 gain=4.6dB", "peak cutoff=750 q=2.6 gain=-3.1dB", "peak cutoff=1008 q=2.8 gain=4.15dB", "peak cutoff=1200 q=2.6 gain=-7.35dB", "peak cutoff=1600 q=2.4 gain=6.0dB", "peak cutoff=2016 q=2.6 gain=-3.35dB", "peak cutoff=2540 q=2.8 gain=1.0dB", "peak cutoff=2900 q=1.2 gain=8.3dB", "peak cutoff=4032 q=3.2 gain=-0.4dB", "peak cutoff=5080 q=4.0 gain=4.5dB", "highshelf cutoff=2000 gain=-8.70dB"] if V15CLR else ["peak cutoff=105 q=1.4 gain=1.3dB", "peak cutoff=130 q=2.0 gain=-6.2dB", "peak cutoff=155 q=1.6 gain=4.4dB", "peak cutoff=200 q=2.2 gain=-6.1dB", "peak cutoff=250 q=2.2 gain=-0.9dB", "peak cutoff=315 q=2.8 gain=-5.8dB", "peak cutoff=396 q=2.4 gain=-2.3dB", "peak cutoff=500 q=2.8 gain=-2.1dB", "peak cutoff=635 q=2.8 gain=2.9dB", "peak cutoff=750 q=2.6 gain=-4.1dB", "peak cutoff=1008 q=2.8 gain=2.7dB", "peak cutoff=1200 q=2.6 gain=-8.2dB", "peak cutoff=1600 q=2.4 gain=4.5dB", "peak cutoff=2016 q=2.6 gain=-3.4dB", "peak cutoff=2900 q=1.2 gain=6.1dB", "highshelf cutoff=2000 gain=-9.1dB"] if V14CLR else ["peak cutoff=105 q=1.2 gain=-0.4dB", "peak cutoff=130 q=1.8 gain=-6.0dB", "peak cutoff=155 q=1.4 gain=3.1dB", "peak cutoff=200 q=2.0 gain=-5.3dB", "peak cutoff=250 q=2.2 gain=-2.7dB", "peak cutoff=315 q=2.6 gain=-3.8dB", "peak cutoff=396 q=2.2 gain=-5.0dB", "peak cutoff=500 q=2.6 gain=-1.2dB", "peak cutoff=750 q=2.6 gain=-3.5dB", "peak cutoff=1200 q=2.6 gain=-7.8dB", "peak cutoff=1600 q=2.4 gain=2.2dB", "peak cutoff=2016 q=2.4 gain=-2.4dB", "peak cutoff=2900 q=1.2 gain=4.0dB", "highshelf cutoff=2000 gain=-10.4dB"] if V13CLR else ["peak cutoff=105 q=1.2 gain=-0.8dB", "peak cutoff=130 q=1.8 gain=-6.0dB", "peak cutoff=155 q=1.2 gain=2.8dB", "peak cutoff=200 q=1.8 gain=-4.4dB", "peak cutoff=250 q=2.0 gain=-3.6dB", "peak cutoff=292 q=2.5 gain=-2.6dB", "peak cutoff=396 q=2.0 gain=-6.8dB", "peak cutoff=750 q=2.8 gain=-4.6dB", "peak cutoff=1200 q=2.6 gain=-7.6dB", "peak cutoff=1450 q=2.4 gain=1.2dB", "peak cutoff=2016 q=2.4 gain=-1.8dB", "peak cutoff=2900 q=1.2 gain=3.0dB", "highshelf cutoff=2000 gain=-10.4dB"] if V12CLR else ["peak cutoff=105 q=1.2 gain=-0.8dB", "peak cutoff=130 q=1.8 gain=-6.0dB", "peak cutoff=155 q=1.2 gain=2.8dB", "peak cutoff=200 q=1.8 gain=-4.4dB", "peak cutoff=250 q=2.0 gain=-4.2dB", "peak cutoff=292 q=2.5 gain=-2.6dB", "peak cutoff=396 q=2.0 gain=-8.4dB", "peak cutoff=750 q=2.8 gain=-4.6dB", "peak cutoff=1200 q=2.6 gain=-6.2dB", "peak cutoff=1450 q=2.4 gain=0.9dB", "peak cutoff=2900 q=1.2 gain=2.2dB", "highshelf cutoff=2000 gain=-12.2dB"]) if V11CLR else ["peak cutoff=105 q=1.2 gain=-0.8dB", "peak cutoff=130 q=1.8 gain=-6.0dB", "peak cutoff=155 q=1.2 gain=2.8dB", "peak cutoff=200 q=1.8 gain=-4.4dB", "peak cutoff=250 q=2.0 gain=-4.2dB", "peak cutoff=292 q=2.5 gain=-2.6dB", "peak cutoff=396 q=2.0 gain=-8.8dB", "peak cutoff=750 q=2.4 gain=-5.2dB", "peak cutoff=1200 q=2.2 gain=-5.8dB", "peak cutoff=2900 q=1.2 gain=0.8dB", "highshelf cutoff=2000 gain=-11.8dB"] if V10CLR else (["peak cutoff=105 q=1.0 gain=2.2dB", "peak cutoff=150 q=0.9 gain=1.5dB", "peak cutoff=396 q=1.5 gain=-11.6dB" if V9CLR else ("peak cutoff=396 q=1.5 gain=-10.0dB" if V8CLR else ("peak cutoff=396 q=1.4 gain=-8.6dB" if V7CLR else ("peak cutoff=396 q=1.4 gain=-5.8dB" if V6CLR else ("peak cutoff=396 q=1.3 gain=-4.2dB" if V4C3 else "peak cutoff=340 q=0.9 gain=-2.4dB")))), *(["peak cutoff=130 q=1.6 gain=-4.8dB", "peak cutoff=200 q=1.6 gain=-1.4dB", "peak cutoff=250 q=2.0 gain=-4.4dB", "peak cutoff=750 q=2.4 gain=-5.4dB" if V9CLR else "peak cutoff=750 q=2.4 gain=-4.4dB", "peak cutoff=1200 q=2.2 gain=-4.2dB" if V9CLR else "peak cutoff=1200 q=2.2 gain=-3.4dB"] if V8CLR else (["peak cutoff=130 q=1.4 gain=-3.8dB", "peak cutoff=200 q=1.6 gain=-1.4dB", "peak cutoff=250 q=1.5 gain=-2.2dB", "peak cutoff=1270 q=1.8 gain=-2.2dB"] if V7CLR else (["peak cutoff=250 q=1.5 gain=-1.5dB", "peak cutoff=2600 q=1.0 gain=1.0dB"] if V6CLR else []))), "peak cutoff=1600 q=1.0 gain=0.0dB" if V7CLR else "peak cutoff=1600 q=1.0 gain=1.0dB", "highshelf cutoff=2000 gain=-10.4dB" if V9CLR else ("highshelf cutoff=2000 gain=-9.0dB" if V8CLR else ("highshelf cutoff=2000 gain=-6.4dB" if V7CLR else "highshelf cutoff=2500 gain=-2.6dB"))] if V3SPEC else ["peak cutoff=150 q=0.9 gain=2dB", "highshelf cutoff=2500 gain=-1.5dB"]))}] + ([{"type": "gain", "gain": ("-2.25dB" if V16CLR else "-2.25dB" if V15CLR else "1.15dB" if V14CLR else "3.45dB" if V13CLR else "4.25dB") if V11CLR else ("5.55dB" if V10CLR else ("5.10dB" if V9CLR else ("4.75dB" if V8CLR else ("3.25dB" if V7CLR else ("0.75dB" if V6CLR else "0.35dB")))))}] if V4C3 else [])},
            "low": {"fx": [{"type": "eq", "bands": ["peak cutoff=52 q=1.5 gain=-3.5dB", "peak cutoff=104 q=1 gain=7.5dB", "peak cutoff=350 q=1 gain=-8dB", *(["peak cutoff=250 q=1.4 gain=-2.4dB"] if (V5ARCH and not V6CLR) else []), "peak cutoff=1500 q=1 gain=4dB"]},
                           {"type": "compressor", "threshold": "-26dB", "ratio": 8.0, "attack": "12ms", "makeup": LOWMAKE}, *(([{"type": "eq", "bands": ["lowshelf cutoff=48 gain=3.6dB", "peak cutoff=80 q=3.0 gain=13.6dB", "peak cutoff=97 q=5.8 gain=-32.5dB", "peak cutoff=114 q=4.7 gain=27.4dB", "peak cutoff=133 q=5.8 gain=-14.8dB", "peak cutoff=156 q=2.4 gain=11.5dB", "peak cutoff=250 q=2.4 gain=-9.0dB", "peak cutoff=292 q=3.0 gain=-8.5dB", "peak cutoff=396 q=2.0 gain=-33.0dB", "peak cutoff=468 q=3.2 gain=-7.2dB", "peak cutoff=547 q=2.0 gain=-9.8dB", "peak cutoff=750 q=2.8 gain=-4.8dB", "peak cutoff=1200 q=3.2 gain=-10.8dB", "peak cutoff=1404 q=2.6 gain=5.6dB", "peak cutoff=1922 q=3.0 gain=-4.2dB"]}, {"type": "gain", "gain": "-4.70dB"}] if V12CLR else [{"type": "eq", "bands": ["lowshelf cutoff=48 gain=3.6dB", "peak cutoff=80 q=3.0 gain=13.6dB", "peak cutoff=97 q=5.8 gain=-32.5dB", "peak cutoff=114 q=4.7 gain=27.4dB", "peak cutoff=133 q=5.8 gain=-14.8dB", "peak cutoff=156 q=2.4 gain=11.5dB", "peak cutoff=250 q=2.4 gain=-9.0dB", "peak cutoff=292 q=3.0 gain=-8.5dB", "peak cutoff=396 q=2.0 gain=-33.0dB", "peak cutoff=468 q=3.2 gain=-7.2dB", "peak cutoff=547 q=2.0 gain=-9.8dB", "peak cutoff=750 q=2.8 gain=-4.8dB", "peak cutoff=1200 q=3.2 gain=-10.8dB", "peak cutoff=1404 q=2.6 gain=5.6dB", "peak cutoff=1922 q=3.0 gain=-4.2dB"]}, {"type": "gain", "gain": "-4.35dB"}]) if V11CLR else ([{"type": "eq", "bands": ["lowshelf cutoff=48 gain=2.2dB", "peak cutoff=80 q=2.8 gain=4.4dB", "peak cutoff=97 q=4.6 gain=-14.4dB", "peak cutoff=114 q=3.0 gain=5.0dB", "peak cutoff=133 q=3.4 gain=-4.2dB", "peak cutoff=156 q=2.4 gain=3.2dB", "peak cutoff=250 q=2.4 gain=-9.0dB", "peak cutoff=292 q=3.0 gain=-3.4dB", "peak cutoff=396 q=2.0 gain=-17.0dB", "peak cutoff=468 q=3.2 gain=-3.8dB", "peak cutoff=547 q=2.0 gain=-6.0dB", "peak cutoff=750 q=2.2 gain=-3.8dB", "peak cutoff=1200 q=2.4 gain=-3.8dB"]}, {"type": "gain", "gain": "-0.70dB"}] if V10CLR else ([{"type": "eq", "bands": ["lowshelf cutoff=48 gain=3.0dB", "peak cutoff=71 q=2.2 gain=1.6dB", "peak cutoff=97 q=2.2 gain=-7.6dB", "peak cutoff=145 q=1.2 gain=2.2dB", "peak cutoff=250 q=2.2 gain=-7.8dB", "peak cutoff=396 q=2.0 gain=-11.8dB" if V9CLR else "peak cutoff=396 q=2.0 gain=-9.4dB", "peak cutoff=547 q=2.0 gain=-3.6dB"]}, {"type": "gain", "gain": "-0.12dB" if V9CLR else "-0.15dB"}] if V8CLR else ([{"type": "eq", "bands": ["lowshelf cutoff=48 gain=3.2dB", "peak cutoff=97 q=1.6 gain=-4.3dB", "peak cutoff=145 q=1.2 gain=2.2dB", "peak cutoff=250 q=1.5 gain=-4.6dB", "peak cutoff=396 q=1.6 gain=-5.8dB", "peak cutoff=547 q=1.6 gain=-2.4dB"]}, {"type": "gain", "gain": "0.10dB"}] if V7CLR else ([{"type": "eq", "bands": ["peak cutoff=250 q=1.5 gain=-3.0dB", "peak cutoff=396 q=1.6 gain=-2.5dB"]}, {"type": "gain", "gain": "0.25dB"}] if V6CLR else [])))))]},
        },
        "master": {"auto": {"dyn": lane({} if RAW else DYN)},
                   "fx": [{"type": "eq", "bands": ["hp cutoff=24", *((["peak cutoff=36.5 q=5.4 gain=-15.62dB", "peak cutoff=38.0 q=6.0 gain=-11.38dB", "peak cutoff=40.0 q=8.0 gain=-3.20dB", "peak cutoff=45.2 q=8.0 gain=16.83dB", "peak cutoff=50.5 q=6.8 gain=-1.50dB", "peak cutoff=58.6 q=6.6 gain=-20.41dB", "peak cutoff=61.5 q=7.5 gain=-5.09dB", "peak cutoff=65.5 q=6.8 gain=-2.87dB", "peak cutoff=73.0 q=6.2 gain=8.94dB", "peak cutoff=83 q=6.2 gain=7.78dB", "peak cutoff=98.0 q=6.6 gain=-12.03dB", "peak cutoff=114 q=6.2 gain=12.08dB", "peak cutoff=133 q=6.6 gain=-9.39dB", "peak cutoff=156 q=6.2 gain=4.81dB", "peak cutoff=182 q=6.6 gain=-5.55dB", "peak cutoff=213 q=5.6 gain=3.93dB", "peak cutoff=250 q=5.2 gain=-2.25dB", "peak cutoff=292 q=4.8 gain=0.80dB", "peak cutoff=342 q=4.8 gain=0.49dB", "peak cutoff=400 q=4.6 gain=-1.10dB", "peak cutoff=468 q=4.8 gain=0.57dB", "peak cutoff=547 q=4.6 gain=-1.23dB", "peak cutoff=641 q=4.6 gain=-0.23dB", "peak cutoff=749 q=4.6 gain=-1.70dB", "peak cutoff=877 q=4.6 gain=0.81dB", "peak cutoff=1026 q=4.6 gain=0.16dB", "peak cutoff=1200 q=4.6 gain=-1.90dB", "peak cutoff=1404 q=4.6 gain=1.60dB", "peak cutoff=1643 q=4.6 gain=-2.77dB", "peak cutoff=1922 q=4.6 gain=0.25dB", "peak cutoff=2249 q=4.5 gain=-0.81dB", "peak cutoff=2631 q=4.2 gain=-1.15dB", "peak cutoff=3078 q=4.5 gain=-1.72dB", "peak cutoff=3601 q=4.5 gain=1.00dB", "peak cutoff=4213 q=4.5 gain=-0.91dB", "peak cutoff=4930 q=4.2 gain=0.55dB", "peak cutoff=5767 q=4.0 gain=0.50dB", "peak cutoff=6748 q=4.0 gain=0.91dB", "peak cutoff=7895 q=3.8 gain=0.90dB", "peak cutoff=9237 q=3.8 gain=0.94dB", "peak cutoff=10806 q=3.6 gain=1.33dB", "peak cutoff=12643 q=3.6 gain=2.06dB", "peak cutoff=14792 q=3.6 gain=0.88dB"] if V18CLR else ["peak cutoff=36.5 q=5.4 gain=-14.16dB", "peak cutoff=38.0 q=6.0 gain=-10.37dB", "peak cutoff=40.0 q=8.0 gain=-2.95dB", "peak cutoff=45.2 q=8.0 gain=15.71dB", "peak cutoff=50.5 q=6.8 gain=-1.50dB", "peak cutoff=58.6 q=6.6 gain=-19.90dB", "peak cutoff=61.5 q=7.5 gain=-4.64dB", "peak cutoff=65.5 q=6.8 gain=-2.80dB", "peak cutoff=73.0 q=6.2 gain=8.26dB", "peak cutoff=83 q=6.2 gain=7.91dB", "peak cutoff=98.0 q=6.6 gain=-12.03dB", "peak cutoff=114 q=6.2 gain=12.00dB", "peak cutoff=133 q=6.6 gain=-9.39dB", "peak cutoff=156 q=6.2 gain=4.81dB", "peak cutoff=182 q=6.6 gain=-5.60dB", "peak cutoff=213 q=5.6 gain=3.89dB", "peak cutoff=250 q=5.2 gain=-2.25dB", "peak cutoff=292 q=4.8 gain=0.80dB", "peak cutoff=342 q=4.8 gain=0.49dB", "peak cutoff=400 q=4.6 gain=-1.10dB", "peak cutoff=468 q=4.8 gain=0.57dB", "peak cutoff=547 q=4.6 gain=-1.29dB", "peak cutoff=641 q=4.6 gain=-0.19dB", "peak cutoff=749 q=4.6 gain=-1.70dB", "peak cutoff=877 q=4.6 gain=0.81dB", "peak cutoff=1026 q=4.6 gain=0.16dB", "peak cutoff=1200 q=4.6 gain=-1.90dB", "peak cutoff=1404 q=4.6 gain=1.60dB", "peak cutoff=1643 q=4.6 gain=-2.77dB", "peak cutoff=1922 q=4.6 gain=0.25dB", "peak cutoff=2249 q=4.5 gain=-0.81dB", "peak cutoff=2631 q=4.2 gain=-1.15dB", "peak cutoff=3078 q=4.5 gain=-1.72dB", "peak cutoff=3601 q=4.5 gain=1.00dB", "peak cutoff=4213 q=4.5 gain=-0.95dB", "peak cutoff=4930 q=4.2 gain=0.55dB", "peak cutoff=5767 q=4.0 gain=0.50dB", "peak cutoff=6748 q=4.0 gain=0.91dB", "peak cutoff=7895 q=3.8 gain=1.00dB", "peak cutoff=9237 q=3.8 gain=1.06dB", "peak cutoff=10806 q=3.6 gain=1.44dB", "peak cutoff=12643 q=3.6 gain=2.16dB", "peak cutoff=14792 q=3.6 gain=0.97dB"] if V17CLR else ["peak cutoff=36.5 q=5.4 gain=-13.24dB", "peak cutoff=38.0 q=6.0 gain=-9.71dB", "peak cutoff=40.0 q=8.0 gain=-2.81dB", "peak cutoff=45.2 q=8.0 gain=14.91dB", "peak cutoff=50.5 q=6.8 gain=-1.50dB", "peak cutoff=58.6 q=6.6 gain=-19.22dB", "peak cutoff=61.5 q=7.5 gain=-4.14dB", "peak cutoff=65.5 q=6.8 gain=-2.70dB", "peak cutoff=73.0 q=6.2 gain=7.50dB", "peak cutoff=83 q=6.2 gain=8.05dB", "peak cutoff=98.0 q=6.6 gain=-11.95dB", "peak cutoff=114 q=6.2 gain=12.00dB", "peak cutoff=133 q=6.6 gain=-9.39dB", "peak cutoff=156 q=6.2 gain=4.81dB", "peak cutoff=182 q=6.6 gain=-5.60dB", "peak cutoff=213 q=5.6 gain=3.89dB", "peak cutoff=250 q=5.2 gain=-2.25dB", "peak cutoff=292 q=4.8 gain=0.80dB", "peak cutoff=342 q=4.8 gain=0.49dB", "peak cutoff=400 q=4.6 gain=-1.18dB", "peak cutoff=468 q=4.8 gain=0.85dB", "peak cutoff=547 q=4.6 gain=-1.53dB", "peak cutoff=641 q=4.6 gain=-0.01dB", "peak cutoff=749 q=4.6 gain=-1.70dB", "peak cutoff=877 q=4.6 gain=0.81dB", "peak cutoff=1026 q=4.6 gain=0.14dB", "peak cutoff=1200 q=4.6 gain=-1.90dB", "peak cutoff=1404 q=4.6 gain=1.60dB", "peak cutoff=1643 q=4.6 gain=-2.77dB", "peak cutoff=1922 q=4.6 gain=0.25dB", "peak cutoff=2249 q=4.5 gain=-0.81dB", "peak cutoff=2631 q=4.2 gain=-1.15dB", "peak cutoff=3078 q=4.5 gain=-1.72dB", "peak cutoff=3601 q=4.5 gain=1.00dB", "peak cutoff=4213 q=4.5 gain=-0.95dB", "peak cutoff=4930 q=4.2 gain=0.55dB", "peak cutoff=5767 q=4.0 gain=0.50dB", "peak cutoff=6748 q=4.0 gain=0.91dB", "peak cutoff=7895 q=3.8 gain=1.00dB", "peak cutoff=9237 q=3.8 gain=1.06dB", "peak cutoff=10806 q=3.6 gain=1.44dB", "peak cutoff=12643 q=3.6 gain=2.16dB", "peak cutoff=14792 q=3.6 gain=0.97dB"] if V16CLR else ["peak cutoff=36.5 q=5.4 gain=-12.15dB", "peak cutoff=38.0 q=6.0 gain=-8.25dB", "peak cutoff=40.0 q=8.0 gain=-2.70dB", "peak cutoff=45.2 q=8.0 gain=13.50dB", "peak cutoff=50.5 q=6.8 gain=-1.5dB", "peak cutoff=58.6 q=6.6 gain=-18.20dB", "peak cutoff=61.5 q=7.5 gain=-2.75dB", "peak cutoff=65.5 q=6.8 gain=-2.7dB", "peak cutoff=73.0 q=6.2 gain=6.25dB", "peak cutoff=83 q=6.2 gain=8.05dB", "peak cutoff=98.0 q=6.6 gain=-11.70dB", "peak cutoff=114 q=6.2 gain=11.82dB", "peak cutoff=133 q=6.6 gain=-9.35dB", "peak cutoff=156 q=6.2 gain=4.75dB", "peak cutoff=182 q=6.6 gain=-5.67dB", "peak cutoff=213 q=5.6 gain=3.83dB", "peak cutoff=250 q=5.2 gain=-2.19dB", "peak cutoff=292 q=4.8 gain=0.65dB", "peak cutoff=342 q=4.8 gain=0.49dB", "peak cutoff=400 q=4.6 gain=-1.18dB", "peak cutoff=468 q=4.8 gain=0.85dB", "peak cutoff=547 q=4.6 gain=-1.55dB", "peak cutoff=641 q=4.6 gain=0.05dB", "peak cutoff=749 q=4.6 gain=-1.70dB", "peak cutoff=877 q=4.6 gain=0.95dB", "peak cutoff=1026 q=4.6 gain=0.10dB", "peak cutoff=1200 q=4.6 gain=-1.90dB", "peak cutoff=1404 q=4.6 gain=1.60dB", "peak cutoff=1643 q=4.6 gain=-2.77dB", "peak cutoff=1922 q=4.6 gain=0.25dB", "peak cutoff=2249 q=4.5 gain=-0.81dB", "peak cutoff=2631 q=4.2 gain=-1.15dB", "peak cutoff=3078 q=4.5 gain=-1.72dB", "peak cutoff=3601 q=4.5 gain=1.00dB", "peak cutoff=4213 q=4.5 gain=-0.95dB", "peak cutoff=4930 q=4.2 gain=0.55dB", "peak cutoff=5767 q=4.0 gain=0.50dB", "peak cutoff=6748 q=4.0 gain=0.75dB", "peak cutoff=7895 q=3.8 gain=0.90dB", "peak cutoff=9237 q=3.8 gain=0.90dB", "peak cutoff=10806 q=3.6 gain=1.30dB", "peak cutoff=12643 q=3.6 gain=2.00dB", "peak cutoff=14792 q=3.6 gain=0.85dB"] if V15CLR else ["peak cutoff=36.5 q=5.4 gain=-5.50dB", "peak cutoff=44.5 q=6.8 gain=7.85dB", "peak cutoff=50.5 q=6.8 gain=-1.5dB", "peak cutoff=58.6 q=6.6 gain=-14.15dB", "peak cutoff=65.5 q=6.8 gain=-2.7dB", "peak cutoff=73.0 q=6.2 gain=2.25dB", "peak cutoff=83 q=6.2 gain=7.80dB", "peak cutoff=98.0 q=6.6 gain=-10.65dB", "peak cutoff=114 q=6.2 gain=11.00dB", "peak cutoff=133 q=6.6 gain=-8.80dB", "peak cutoff=156 q=6.2 gain=4.05dB", "peak cutoff=182 q=6.6 gain=-5.85dB", "peak cutoff=213 q=5.6 gain=2.15dB", "peak cutoff=250 q=5.2 gain=-0.85dB", "peak cutoff=292 q=4.8 gain=0.20dB", "peak cutoff=342 q=4.8 gain=1.05dB", "peak cutoff=400 q=4.6 gain=-1.35dB", "peak cutoff=468 q=4.8 gain=0.50dB", "peak cutoff=547 q=4.6 gain=-1.75dB", "peak cutoff=641 q=4.6 gain=0.10dB", "peak cutoff=749 q=4.6 gain=-1.75dB", "peak cutoff=877 q=4.6 gain=0.75dB", "peak cutoff=1026 q=4.6 gain=0.05dB", "peak cutoff=1200 q=4.6 gain=-2.35dB", "peak cutoff=1404 q=4.6 gain=1.50dB", "peak cutoff=1643 q=4.6 gain=-2.70dB", "peak cutoff=1922 q=4.6 gain=-0.20dB", "peak cutoff=2249 q=4.5 gain=-0.65dB", "peak cutoff=2631 q=4.2 gain=-1.25dB", "peak cutoff=3078 q=4.5 gain=-1.65dB", "peak cutoff=3601 q=4.5 gain=0.75dB", "peak cutoff=4213 q=4.5 gain=-1.15dB", "peak cutoff=4930 q=4.2 gain=0.80dB", "peak cutoff=5767 q=4.0 gain=0.35dB", "peak cutoff=6748 q=4.0 gain=0.60dB", "peak cutoff=7895 q=3.8 gain=0.70dB", "peak cutoff=9237 q=3.8 gain=0.85dB", "peak cutoff=10806 q=3.6 gain=1.25dB", "peak cutoff=12643 q=3.6 gain=2.00dB", "peak cutoff=14792 q=3.6 gain=0.85dB"] if V14CLR else ["peak cutoff=44 q=6.0 gain=4.4dB", "peak cutoff=50.5 q=6.8 gain=-1.5dB", "peak cutoff=58.6 q=6.6 gain=-11.9dB", "peak cutoff=65.5 q=6.8 gain=-2.7dB", "peak cutoff=73.0 q=6.2 gain=1.9dB", "peak cutoff=83 q=6.2 gain=7.3dB", "peak cutoff=98.0 q=6.6 gain=-10.1dB", "peak cutoff=114 q=6.2 gain=9.3dB", "peak cutoff=133 q=6.6 gain=-7.7dB", "peak cutoff=156 q=6.2 gain=3.6dB", "peak cutoff=182 q=6.6 gain=-4.7dB", "peak cutoff=213 q=5.6 gain=0.9dB", "peak cutoff=292 q=4.8 gain=-0.6dB", "peak cutoff=400 q=4.6 gain=-1.0dB", "peak cutoff=547 q=4.6 gain=-1.7dB", "peak cutoff=749 q=4.6 gain=-1.4dB", "peak cutoff=877 q=4.6 gain=0.7dB", "peak cutoff=1200 q=4.6 gain=-2.3dB", "peak cutoff=1404 q=4.6 gain=1.5dB", "peak cutoff=1643 q=4.6 gain=-2.2dB", "peak cutoff=1922 q=4.6 gain=-0.8dB", "peak cutoff=2249 q=4.5 gain=-0.6dB", "peak cutoff=2631 q=4.2 gain=-1.8dB", "peak cutoff=3078 q=4.5 gain=-1.0dB", "peak cutoff=3601 q=4.5 gain=0.4dB", "peak cutoff=4213 q=4.5 gain=-1.1dB", "peak cutoff=4930 q=4.2 gain=0.6dB", "peak cutoff=5767 q=4.0 gain=0.3dB", "peak cutoff=6748 q=4.0 gain=0.5dB", "peak cutoff=7895 q=3.8 gain=0.6dB", "peak cutoff=9237 q=3.8 gain=0.7dB", "peak cutoff=10806 q=3.6 gain=1.1dB", "peak cutoff=12643 q=3.6 gain=1.8dB", "peak cutoff=14792 q=3.6 gain=0.7dB"] if V13CLR else ["peak cutoff=44 q=4.2 gain=1.0dB", "peak cutoff=60.5 q=4.8 gain=-3.4dB", "peak cutoff=83 q=4.6 gain=2.5dB", "peak cutoff=97 q=5.0 gain=-3.3dB", "peak cutoff=114 q=4.8 gain=4.1dB", "peak cutoff=133 q=4.8 gain=-2.6dB", "peak cutoff=156 q=4.6 gain=0.8dB", "peak cutoff=182 q=4.8 gain=-1.5dB", "peak cutoff=400 q=4.6 gain=-0.7dB", "peak cutoff=547 q=4.5 gain=-1.1dB", "peak cutoff=1200 q=4.5 gain=-1.2dB", "peak cutoff=1404 q=4.5 gain=0.8dB", "peak cutoff=1643 q=4.5 gain=-1.4dB", "peak cutoff=2631 q=2.8 gain=-1.4dB", "peak cutoff=8500 q=1.2 gain=0.6dB", "peak cutoff=12643 q=3.5 gain=1.0dB"]) if (V12CLR and not RAW) else [])]},
                          {"type": "gain", "gain": {"value": os.environ.get("C12T9_MASTER", "-12dB" if RAW else "1dB"), "mod": [{"src": "auto.dyn", "amount": 1.0}]}}]},
        "tracks": tracks,
    }
    if RAW: del doc["ceiling"], doc["loudness"]
    return doc


HOOKS = [[0, 7, 5, 3, 5, 7], [0, 7, 5, 4, 5, 7], [0, 10, 7, 5, 3, 5], [0, 10, 7, 5, 4, 5], [10, 12, 10, 7, 3, 0], [10, 12, 10, 7, 4, 0]]


def cents(a, b):
    return 1200 * math.log2(a / b)


def hook_in(line, tol=45.0):
    """how many windows of six notes of `line` (Hz) move as one of the hook's shapes, in any key, to `tol` cents a note"""
    n = 0
    for i in range(len(line) - 5):
        c = [cents(line[i + j], line[i]) for j in range(6)]
        if any(all(abs(c[j] - 100 * (H[j] - H[0])) <= tol for j in range(6)) for H in HOOKS): n += 1
    return n


def check():
    out = []
    # F3: every pitched note a whole harmonic of its bar's fundamental
    bad, over, tri = [], [], []
    for n in NOTES:
        tr, at, ln, fs, X, hs, sec_, b, root = n
        if X == "H":
            if not (len(hs) == 3 and max(hs) - min(hs) == 2 and 2 <= min(hs) and max(hs) <= 5 and KEY[b] == "H"): tri.append(n)
            continue
        if any((not isinstance(h, int)) or h < 1 or odd(h) not in ODD for h in hs) or KEY[b] != X: bad.append(n)
        e = int((at + ln - 0.02) // BAR)
        if any(KEY[min(k, NBARS - 1)] != X for k in range(b, e + 1)): over.append(n)
    npc = sum(len(n[3]) for n in NOTES)
    out.append(f"F3 pitched notes {npc} in {len(NOTES)} strokes: not a whole harmonic (odd part 1 3 5 7 9) of the bar's fundamental: {len(bad)}; held into a bar of another fundamental: {len(over)}; "
               f"the phrase's triads not three adjacent harmonics (2-5) of their own root: {len(tri)} of {sum(n[4] == 'H' for n in NOTES)}")
    used = {}
    for n in NOTES:
        if n[4] != "H": used.setdefault(n[6], set()).add(n[4])
    out.append("   fundamentals by section: " + ", ".join(f"{k}: {'/'.join(sorted(v))}" for k, v in used.items()))
    out.append("   odd parts used: " + str(sorted({odd(h) for n in NOTES if n[4] != 'H' for h in n[5]})) + f"; distinct pitches {len({round(f, 4) for n in NOTES for f in n[3]})}; lowest {min(f for n in NOTES for f in n[3]):g} Hz, highest {max(f for n in NOTES for f in n[3]):g} Hz")
    for s_ in ("opening", "fifths", "phrase"):
        fs = sorted({round(f, 3) for n in NOTES if n[6] == s_ for f in n[3]}); tk = sorted({n[0] for n in NOTES if n[6] == s_})
        b0, nb = SECT[s_]; kit = sum(1 for k in ("kick", "snare", "cym", "toms", "hat", "ride") for x in T.get(k, []) if bar(b0) - 0.05 <= x["at"] < bar(b0 + nb) - 0.05)
        out.append(f"   {s_}: parts {tk}, kit strokes {kit}, pitches {fs[0]:g} to {fs[-1]:g} Hz ({len(fs)}): {' '.join(f'{f:g}' for f in fs[:12])}")
    ob = SECT["opening"][0]
    for i in range(4):
        fs = sorted(f for n in NOTES if n[6] == "opening" and n[1] <= bar(ob + i) + 0.01 < n[1] + n[2] for f in n[3])
        g = 0
        for f in fs: g = math.gcd(g, int(round(f * 1000)))
        out.append(f"F2 by the notes, the opening's bar {i + 1}: {' '.join(f'{f:g}' for f in fs)} Hz: their greatest common divisor {g / 1000:g} Hz")
    out.append("F2 (d) by the notes, the phrase: " + "; ".join(f"root {r:g}: {' '.join(f'{f:g}' for f in fs)} ({d / S16:g} sixteenths)" for _, d, r, fs in PHRASE))
    # F5: seven fours and four sevens
    both = 0; miss = []

    def has(b, track, pieces, places_):
        return all(any(abs(x["at"] - (bar(b) + e * S16)) < 0.02 and (pieces is None or x["pitch"] in pieces) for x in T.get(track, [])) for e in places_)
    for b in range(NBARS):
        s4 = (has(b, "kick", ("k",), SEV) or (has(b, "kick", ("k",), (0, 14)) and has(b, "snare", ("s", "g"), (7, 21))) or has(b, "gl", None, SEV) or has(b, "wl", None, SEV)
              or has(b, "cl", None, SEV) or has(b, "sine", None, SEV) or has(b, "toms", ("ft",), SEV) or has(b, "cym", ("x",), SEV) or has(b, "bass", None, SEV) or has(b, "bass_ph", None, SEV))
        f7 = has(b, "hat", ("h",), FOUR) or has(b, "ride", ("rb",), FOUR) or has(b, "toms", ("t3",), FOUR[1:]) or has(b, "cr", None, FOUR)
        both += s4 and f7
        if not (s4 and f7): miss.append(b + 1)
    out.append(f"F5 bars with seven fours AND four sevens in the notes: {both} of {NBARS}; without: {miss}")
    # F6: the album's hook in any line; this song's tune
    hk = {}
    for tr in sorted({n[0] for n in NOTES}):
        N = sorted([n for n in NOTES if n[0] == tr], key=lambda n: n[1]); on = {}
        for n in N: on.setdefault(round(n[1], 2), []).extend(n[3])
        ks = sorted(on)
        for nm_, f in (("top", max), ("bottom", min)):
            c = hook_in([f(on[k]) for k in ks])
            if c: hk[f"{tr} {nm_}"] = c
        mid = [sorted(on[k])[1] for k in ks if len(on[k]) == 3]
        if hook_in(mid): hk[f"{tr} middle"] = hook_in(mid)
    roots = [r for _, _, r, _ in PHRASE]
    out.append(f"F6 the hook's six-note shape (any key, either third, to 45 cents a note) in a line of any part: {sum(hk.values())} {hk if hk else ''}; "
               f"in the phrase's six roots, which no part plays ({' '.join(f'{r:g}' for r in roots)} Hz: {' '.join(f'{cents(r, roots[0]):+.0f}' for r in roots)} cents): {hook_in(roots)}")
    L = [n for n in sorted(NOTES, key=lambda n: n[1]) if n[0] == "lead"]; F = [n[3][0] for n in L]
    ref = [FUND[k] * h for ph, k in zip(TUNE[:4], "CCFG") for h, _ in ph]; rc = [cents(f, ref[0]) for f in ref]
    whole = [i for i in range(len(F) - len(ref) + 1) if all(abs(cents(F[i + j], F[i]) - rc[j]) < 0.01 for j in range(len(ref)))]
    out.append(f"F6 this song's chorus tune whole on the lead (its fourteen notes, to a hundredth of a cent, in any key): {len(whole)}, beginning at {[f'{F[i]:g} Hz (bar {L[i][7] + 1})' for i in whole]}")
    for vs in ("riff", "verse1", "verse2"):
        b0, n = SECT[vs]; on = set()
        for nn in NOTES:
            if nn[0] in ("gl", "gr") and nn[6] == vs:
                for e in range(int(round((nn[1] - bar(b0)) / S16)), int(round((nn[1] + nn[2] - bar(b0)) / S16 + 0.49)) + 1): on.add(e)
        k = len([e for e in on if 0 <= e < n * 28]); out.append(f"   {vs}: sixteenths in which a riff guitar sounds: {k} of {n * 28} ({k / (n * 28):.2f})")
    if STRINGS:
        cs = sorted({(round(f, 4), round(1200 * math.log2(1 + STRINGS[n[0]] * f / 48000.0), 2)) for n in NOTES if n[0] in STRINGS for f in n[3]})
        out.append(f"   the plucked strings' pitches are written lower by a part of a sample's period at 48 kHz ({STRINGS}): from {cs[0][1]:.1f} cents at {cs[0][0]:g} Hz to {cs[-1][1]:.1f} at {cs[-1][0]:g} Hz; the sines, the bass and the strings as meant")
    else:
        badhz = 0
        for tr_ in sorted({n[0] for n in NOTES}):
            ws = sorted((n[1], round(f, 4)) for n in NOTES if n[0] == tr_ for f in n[3])
            es = sorted((x["at"], round(float(x["pitch"][:-2]), 4)) for x in T.get(tr_, []) if x["pitch"].endswith("hz"))
            if len(ws) != len(es) or any(abs(a[0] - b[0]) > 1e-4 or abs(a[1] - b[1]) > 0.001 for a, b in zip(ws, es)): badhz += 1
        out.append(f"F3 exact written Hz in YAML (no lowered-Hz pre-distortion): tracks off exact harmonic: {badhz}; tune_sounding: {bool(TS)}")
    if PHANTOM:
        phn = [n for n in NOTES if n[0] == "bass_ph"]; out.append(f"F4B bass_ph by the notes: {len(phn)} strokes in sections {sorted({n[6] for n in phn})}, bars {min(n[7] for n in phn) + 1}..{max(n[7] for n in phn) + 1}, Hz {sorted({round(f, 2) for n in phn for f in n[3]})}")
    if WR3:
        wrc = sorted({tuple(n[5]) for n in NOTES if n[0] == "wr" and n[6].startswith("chorus")}); wlc = sorted({tuple(n[5]) for n in NOTES if n[0] == "wl" and n[6].startswith("chorus")})
        out.append(f"WR3 chorus walls by the notes: wl {wlc}, wr {wrc}")
    out.append(f"F1 bars {NBARS}, {NBARS * BAR * 60 / BPM:.1f} s before the tail; sections {[(k, v[0] + 1, v[0] + v[1]) for k, v in SECT.items()]}")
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
    if os.environ.get("C12T9_CHECK"): print(check())
    if os.environ.get("C12T9_PLAN"):
        json.dump({"bps": BPM / 60, "bar_s": BAR * 60 / BPM, "sect": SECT, "keys": KEY, "phrase": PHRASE, "a4": A4, "fund": FUND}, open(os.environ["C12T9_PLAN"], "w"))
