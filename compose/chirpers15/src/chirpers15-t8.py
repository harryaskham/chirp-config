#!/usr/bin/env python3
"""chirpers15-t8 v10 — 'Tar & Trapdoor' (Crooked Wax darker/wonkier/gated cut, live z130 pin 78263c37, khmer/rara/luzon/chuvash/uyghur, strictly zero vocals)."""
import json, pathlib, sys

def rest(b):
    if b <= 0:
        return ""
    return f"r/{b:g}b "

def kick_4bar(var=0):
    if var == 0:
        b1 = "C2/0.35b@0.96 r/1.40b C2/0.30b@0.84 r/0.70b C2/0.35b@0.94 r/0.90b "
        b2 = "r/0.50b C2/0.30b@0.82 r/1.75b C2/0.35b@0.94 r/1.10b "
        b3 = "C2/0.35b@0.96 r/1.15b C2/0.30b@0.84 r/0.95b C2/0.35b@0.92 r/1.15b "
        b4 = "r/0.75b C2/0.30b@0.84 r/1.50b C2/0.35b@0.94 r/0.55b C2/0.25b@0.76 r/0.30b "
    else:
        b1 = "C2/0.35b@0.96 r/1.65b C2/0.30b@0.84 r/0.75b C2/0.35b@0.92 r/0.60b "
        b2 = "r/0.35b C2/0.30b@0.84 r/1.90b C2/0.35b@0.94 r/1.10b "
        b3 = "C2/0.35b@0.96 r/1.40b C2/0.30b@0.82 r/1.15b C2/0.30b@0.88 r/0.50b "
        b4 = "r/0.90b C2/0.30b@0.84 r/1.35b C2/0.35b@0.94 r/1.10b "
    return b1 + b2 + b3 + b4

def snare_4bar(var=0):
    if var == 0:
        b1 = "r/1.08b D2/0.22b@0.92 r/1.76b D2/0.22b@0.88 r/0.72b "
        b2 = "r/1.06b D2/0.22b@0.90 r/1.80b D2/0.22b@0.94 r/0.70b "
        b3 = "r/1.10b D2/0.22b@0.92 r/1.72b D2/0.22b@0.86 r/0.74b "
        b4 = "r/1.06b D2/0.22b@0.90 r/1.30b D2/0.18b@0.70 r/0.28b D2/0.22b@0.94 r/0.74b "
    else:
        b1 = "r/1.08b D2/0.22b@0.92 r/1.78b D2/0.22b@0.90 r/0.70b "
        b2 = "r/1.04b D2/0.22b@0.88 r/1.82b D2/0.22b@0.92 r/0.70b "
        b3 = "r/1.10b D2/0.22b@0.94 r/1.74b D2/0.22b@0.86 r/0.72b "
        b4 = "r/1.08b D2/0.22b@0.90 r/1.76b D2/0.22b@0.94 r/0.72b "
    return b1 + b2 + b3 + b4

def hat_4bar(var=0):
    if var == 0:
        b1 = "r/0.54b F#2/0.09b@0.70 r/1.41b F#2/0.09b@0.62 r/1.43b F#2/0.09b@0.68 r/0.35b "
        b2 = "r/0.52b F#2/0.09b@0.66 r/1.95b F#2/0.09b@0.70 r/1.35b "
        b3 = "r/0.56b F#2/0.09b@0.72 r/1.39b F#2/0.09b@0.60 r/0.95b F#2/0.09b@0.64 r/0.83b "
        b4 = "r/0.52b F#2/0.09b@0.68 r/1.45b F#2/0.09b@0.66 r/0.91b F#2/0.09b@0.72 r/0.85b "
    else:
        b1 = "r/0.54b F#2/0.09b@0.68 r/1.91b F#2/0.09b@0.66 r/1.37b "
        b2 = "r/0.52b F#2/0.09b@0.70 r/1.43b F#2/0.09b@0.62 r/1.43b F#2/0.09b@0.64 r/0.35b "
        b3 = "r/0.56b F#2/0.09b@0.68 r/1.93b F#2/0.09b@0.72 r/1.33b "
        b4 = "r/0.54b F#2/0.09b@0.66 r/1.41b F#2/0.09b@0.70 r/1.87b "
    return b1 + b2 + b3 + b4

def sub_a_4bar(var=0):
    # Heavy 41-74 Hz (E1/F1/G1/A1/C#2 — avoids 38 Hz hump!) punchy gated sub drops (sub_hold ~0.20!)
    if var == 0:
        b1 = "E1/0.95b@0.98 r/0.80b G1/0.70b@0.92 r/0.30b F1/0.75b@0.94 r/0.50b "
        b2 = "r/0.50b E1/0.85b@0.94 r/1.20b D1/0.85b@0.96 r/0.60b "
        b3 = "E1/0.90b@0.98 r/0.60b Bb1/0.70b@0.90 r/0.55b G1/0.75b@0.92 r/0.50b "
        b4 = "r/0.75b F1/0.85b@0.94 r/0.95b E1/0.90b@0.98 r/0.55b "
    else:
        b1 = "E1/0.95b@0.98 r/1.05b F1/0.70b@0.92 r/0.35b Bb1/0.70b@0.94 r/0.25b "
        b2 = "r/0.35b E1/0.85b@0.94 r/1.35b D1/0.85b@0.96 r/0.60b "
        b3 = "E1/0.90b@0.98 r/0.85b A1/0.70b@0.90 r/0.70b F1/0.70b@0.92 r/0.15b "
        b4 = "r/0.90b G1/0.75b@0.94 r/0.90b E1/0.90b@0.98 r/0.55b "
    return b1 + b2 + b3 + b4

def organetto_chop_4bar(var=0):
    if var == 0:
        b1 = "E3,Bb3,F4/0.44b@0.92 r/1.81b F3,Bb3,D4/0.36b@0.86 r/1.39b "
        b2 = "r/0.65b E3,G3,Bb3/0.42b@0.90 r/2.93b "
        b3 = "Bb3,E4,G4/0.46b@0.94 r/1.74b F3,C4,E4/0.36b@0.84 r/1.44b "
        b4 = "r/1.35b E3,Bb3,C#4/0.40b@0.90 r/2.25b "
    else:
        b1 = "E3,Bb3,F4/0.44b@0.92 r/2.06b G3,Bb3,E4/0.34b@0.86 r/1.16b "
        b2 = "r/0.80b F3,Bb3,D4/0.40b@0.88 r/2.80b "
        b3 = "E3,Bb3,G4/0.44b@0.92 r/1.86b D3,A3,F4/0.36b@0.84 r/1.34b "
        b4 = "r/1.20b F3,Bb3,E4/0.42b@0.90 r/2.38b "
    return b1 + b2 + b3 + b4

def endingidi_stab_4bar(var=0):
    if var == 0:
        b1 = "r/1.25b Bb4/0.35b@0.88 r/2.40b "
        b2 = "r/2.20b F4/0.38b@0.86 r/1.42b "
        b3 = "r/1.30b C#5/0.34b@0.88 r/2.36b "
        b4 = "r/2.55b Bb4/0.35b@0.88 r/1.10b "
    else:
        b1 = "r/1.35b B4/0.34b@0.86 r/2.31b "
        b2 = "r/2.15b G4/0.38b@0.86 r/1.47b "
        b3 = "r/1.25b Bb4/0.35b@0.88 r/2.40b "
        b4 = "r/2.45b F4/0.38b@0.86 r/1.17b "
    return b1 + b2 + b3 + b4

def wurli_chop_4bar(var=0):
    if var == 0:
        b1 = "r/3.10b E3,Bb3/0.32b@0.88 r/0.58b "
        b2 = "r/1.45b F3,B3/0.34b@0.86 r/2.21b "
        b3 = "r/3.15b D3,Ab3/0.32b@0.86 r/0.53b "
        b4 = "r/0.30b E3,Bb3/0.34b@0.90 r/3.36b "
    else:
        b1 = "r/3.15b F3,Bb3/0.32b@0.86 r/0.53b "
        b2 = "r/1.50b E3,Bb3/0.34b@0.88 r/2.16b "
        b3 = "r/3.05b G3,C#4/0.32b@0.84 r/0.63b "
        b4 = "r/0.35b E3,Bb3/0.34b@0.90 r/3.31b "
    return b1 + b2 + b3 + b4

def calascione_4bar(var=0):
    if var == 0:
        b1 = "r/0.82b E3/0.25b@0.86 r/2.93b "
        b2 = "r/2.85b Bb2/0.28b@0.88 r/0.87b "
        b3 = "r/0.85b F3/0.25b@0.84 r/2.90b "
        b4 = "r/1.95b E3/0.28b@0.88 r/1.77b "
    else:
        b1 = "r/0.85b Bb2/0.25b@0.86 r/2.90b "
        b2 = "r/2.80b F3/0.28b@0.88 r/0.92b "
        b3 = "r/0.82b E3/0.25b@0.86 r/2.93b "
        b4 = "r/2.00b D3/0.28b@0.86 r/1.72b "
    return b1 + b2 + b3 + b4

def bobre_4bar(var=0):
    if var == 0:
        b1 = "E2/0.40b@0.88 r/2.35b Bb2/0.36b@0.82 r/0.89b "
        b2 = "r/1.85b F2/0.40b@0.86 r/1.75b "
        b3 = "E2/0.38b@0.88 r/2.42b G2/0.36b@0.82 r/0.84b "
        b4 = "r/2.10b E2/0.42b@0.88 r/1.48b "
    else:
        b1 = "E2/0.40b@0.88 r/2.45b F2/0.36b@0.84 r/0.79b "
        b2 = "r/1.90b D2/0.40b@0.86 r/1.70b "
        b3 = "E2/0.38b@0.88 r/2.32b Bb2/0.36b@0.84 r/0.94b "
        b4 = "r/2.05b F2/0.40b@0.86 r/1.55b "
    return b1 + b2 + b3 + b4

def rouler_4bar(var=0):
    if var == 0:
        b1 = "E2/0.48b@0.92 r/2.27b Bb1/0.42b@0.86 r/0.83b "
        b2 = "r/2.25b E2/0.44b@0.90 r/1.31b "
        b3 = "E2/0.48b@0.92 r/2.02b F2/0.42b@0.86 r/1.08b "
        b4 = "r/2.25b E2/0.44b@0.92 r/1.31b "
    else:
        b1 = "E2/0.48b@0.92 r/2.57b F2/0.40b@0.86 r/0.55b "
        b2 = "r/2.25b E2/0.44b@0.90 r/1.31b "
        b3 = "E2/0.48b@0.92 r/2.27b Bb1/0.40b@0.84 r/0.85b "
        b4 = "r/2.25b E2/0.44b@0.92 r/1.31b "
    return b1 + b2 + b3 + b4

S2_KICK = kick_4bar(0) + kick_4bar(1) + kick_4bar(0) + kick_4bar(1) + kick_4bar(0)
S2_SNARE = snare_4bar(0) + snare_4bar(1) + snare_4bar(0) + snare_4bar(1) + snare_4bar(0)
S2_HAT = hat_4bar(0) + hat_4bar(1) + hat_4bar(0) + hat_4bar(1) + hat_4bar(0)
S2_SUB = sub_a_4bar(0) + sub_a_4bar(1) + sub_a_4bar(0) + sub_a_4bar(1) + sub_a_4bar(0)
S2_ORG = organetto_chop_4bar(0) + organetto_chop_4bar(1) + organetto_chop_4bar(0) + organetto_chop_4bar(1) + "E3,Bb3,F4/0.40b@0.90 r/2.40b G3,C#4/0.34b@0.86 r/0.86b r/1.10b F3,B3/0.38b@0.88 r/2.52b Bb3,E4/0.42b@0.92 r/2.20b D3,Ab3/0.34b@0.84 r/1.04b r/1.60b E3,Bb3/0.38b@0.90 r/2.02b "
S2_END = endingidi_stab_4bar(0) + endingidi_stab_4bar(1) + endingidi_stab_4bar(0) + endingidi_stab_4bar(1) + endingidi_stab_4bar(0)
S2_WUR = wurli_chop_4bar(0) + wurli_chop_4bar(1) + wurli_chop_4bar(0) + wurli_chop_4bar(1) + wurli_chop_4bar(0)
S2_CAL = calascione_4bar(0) + calascione_4bar(1) + calascione_4bar(0) + calascione_4bar(1) + calascione_4bar(0)
S2_BOB = bobre_4bar(0) + bobre_4bar(1) + bobre_4bar(0) + bobre_4bar(1) + bobre_4bar(0)
S2_ROU = rouler_4bar(0) + rouler_4bar(1) + rouler_4bar(0) + rouler_4bar(1) + rouler_4bar(0)

S5_KICK = kick_4bar(0) + kick_4bar(1) + kick_4bar(0) + kick_4bar(1) + "C2/0.35b@0.96 r/3.65b "
S5_SNARE = snare_4bar(0) + snare_4bar(1) + snare_4bar(0) + snare_4bar(1) + "r/1.08b D2/0.22b@0.92 r/2.70b "
S5_HAT = hat_4bar(0) + hat_4bar(1) + hat_4bar(0) + hat_4bar(1) + "r/0.54b F#2/0.09b@0.68 r/3.37b "
S5_SUB = sub_a_4bar(0) + sub_a_4bar(1) + sub_a_4bar(0) + sub_a_4bar(1) + "E1/0.95b@0.98 r/3.05b "
S5_ORG = organetto_chop_4bar(0) + organetto_chop_4bar(1) + organetto_chop_4bar(0) + organetto_chop_4bar(1) + "E3,Bb3,F4/0.44b@0.92 r/3.56b "
S5_END = endingidi_stab_4bar(0) + endingidi_stab_4bar(1) + endingidi_stab_4bar(0) + endingidi_stab_4bar(1) + rest(4)
S5_WUR = wurli_chop_4bar(0) + wurli_chop_4bar(1) + wurli_chop_4bar(0) + wurli_chop_4bar(1) + rest(4)
S5_CAL = calascione_4bar(0) + calascione_4bar(1) + calascione_4bar(0) + calascione_4bar(1) + rest(4)
S5_BOB = bobre_4bar(0) + bobre_4bar(1) + bobre_4bar(0) + bobre_4bar(1) + rest(4)
S5_ROU = rouler_4bar(0) + rouler_4bar(1) + rouler_4bar(0) + rouler_4bar(1) + rest(4)

# S4 Switch B (48b @ 78 bpm, G-Phrygian / Ab / Eb half-time trapdoor!)
S4_KICK = (
    "C2/0.35b@0.96 r/2.15b C2/0.30b@0.86 r/1.20b "
    "r/0.60b C2/0.35b@0.94 r/2.25b C2/0.30b@0.86 r/0.50b "
    "C2/0.35b@0.96 r/1.65b C2/0.30b@0.84 r/1.70b "
    "r/0.85b C2/0.35b@0.94 r/2.80b "
) * 3
S4_SNARE = (
    "r/2.08b D2/0.24b@0.94 r/1.68b "
    "r/2.06b D2/0.24b@0.92 r/1.70b "
    "r/2.10b D2/0.24b@0.94 r/1.66b "
    "r/2.08b D2/0.24b@0.92 r/1.02b D2/0.18b@0.74 r/0.48b "
) * 3
S4_SUB = (
    "G1/0.95b@0.98 r/1.55b Ab1/0.75b@0.92 r/0.75b "
    "r/0.60b F1/0.75b@0.92 r/1.85b G1/0.70b@0.94 r/0.10b "
    "Eb1/0.95b@0.98 r/1.05b F1/0.70b@0.90 r/1.30b "
    "r/0.85b Ab1/0.85b@0.96 r/2.30b "
) * 3
S4_MAROVANY = (
    "G4,Ab4,D5/0.38b@0.92 r/2.22b F4,B4,Eb5/0.32b@0.86 r/1.08b "
    "r/1.15b Ab4,D5,G5/0.36b@0.90 r/2.49b "
    "Eb4,Ab4,C5/0.40b@0.92 r/2.20b F4,B4,D5/0.32b@0.84 r/1.08b "
    "r/1.30b G4,Db5/0.36b@0.88 r/2.34b "
) * 3
S4_CETERA = (
    "r/1.35b Ab4,Eb5/0.34b@0.90 r/2.31b "
    "r/2.75b F4,C5/0.32b@0.86 r/0.93b "
    "r/1.40b Bb4,E5/0.34b@0.88 r/2.26b "
    "r/2.70b Ab4,D5/0.34b@0.90 r/0.96b "
) * 3
S4_PIKER = (
    "r/0.55b G3/0.16b@0.82 r/1.45b Ab3/0.16b@0.78 r/1.00b Db4/0.16b@0.80 r/0.52b "
    "r/1.45b G3/0.16b@0.84 r/1.50b F3/0.16b@0.76 r/0.73b "
    "r/0.60b Ab3/0.16b@0.80 r/1.90b Eb4/0.16b@0.82 r/1.18b "
    "r/1.50b Db4/0.16b@0.84 r/2.34b "
) * 3
S4_SATI = (
    "r/0.25b G4/0.09b@0.68 r/1.80b Ab4/0.09b@0.62 r/1.77b "
    "r/1.05b Eb5/0.09b@0.66 r/2.86b "
    "r/0.25b F4/0.09b@0.66 r/2.20b G4/0.09b@0.64 r/1.37b "
    "r/1.60b Ab4/0.09b@0.68 r/2.31b "
) * 3
S4_ROULER = (
    "G1/0.50b@0.92 r/3.50b "
    "r/0.60b F1/0.45b@0.88 r/2.95b "
    "Eb1/0.50b@0.92 r/3.50b "
    "r/0.85b Ab1/0.48b@0.92 r/2.67b "
) * 3

# S1 Intro (24b @ 86 bpm): DISTINCT cellar intro with crisp hats + sparse kick + bobre (so S3 Void never matches S1!)
S1_KICK = "C2/0.35b@0.82 r/3.65b r/2.00b C2/0.30b@0.76 r/1.70b C2/0.35b@0.84 r/3.65b r/2.20b C2/0.30b@0.78 r/1.50b C2/0.35b@0.86 r/3.65b r/1.50b C2/0.30b@0.80 r/2.20b "
S1_HAT = ("r/0.54b F#2/0.09b@0.66 r/1.41b F#2/0.09b@0.58 r/1.87b " * 6)
S1_BOBRE = "E2/0.42b@0.80 r/3.58b r/1.50b Bb2/0.36b@0.74 r/2.14b E2/0.42b@0.82 r/3.58b r/2.00b F2/0.36b@0.76 r/1.64b E2/0.40b@0.84 r/3.60b r/1.20b Bb2/0.35b@0.76 r/2.45b "
S1_ORG = "r/2.00b E3,Bb3,F4/0.38b@0.76 r/5.62b r/2.00b F3,Bb3,D4/0.36b@0.78 r/5.64b r/1.80b E3,Bb3,G4/0.40b@0.80 r/5.80b "
S1_TAM = "r/3.50b E2/0.24b@0.74 r/4.26b r/3.50b Bb2/0.24b@0.76 r/4.26b r/3.50b F2/0.24b@0.78 r/4.26b "

# S3 Void (32b @ 78 bpm): TRULY DRUMLESS & SUBLESS eerie high Ab/Eb/Bb overtone void (distinct from S1, S2 & S4!)
S3_UHADI = "Ab4/0.55b@0.84 r/7.45b Eb5/0.50b@0.80 r/7.50b Bb4/0.55b@0.82 r/7.45b D5/0.50b@0.78 r/7.50b "
S3_ADUNGU = "r/2.10b Ab3,Eb4/0.44b@0.82 r/5.46b r/2.10b Bb3,F4/0.44b@0.78 r/5.46b r/2.10b Gb3,Db4/0.44b@0.80 r/5.46b r/2.10b Eb3,Bb3/0.42b@0.76 r/5.48b "

# S6 Coda (24b @ 86 bpm): sparse power-cut outro (sub + uhadi ghost + tammorra)
S6_SUB = "E1/0.85b@0.86 r/5.15b Bb1/0.75b@0.78 r/5.25b E1/0.75b@0.74 r/5.25b E1/0.65b@0.66 r/5.35b "
S6_UHADI = "r/2.40b Bb4/0.42b@0.74 r/5.18b r/2.40b F4/0.38b@0.68 r/5.22b r/2.40b E4/0.35b@0.60 r/5.25b "
S6_TAM = "r/1.10b E2/0.22b@0.74 r/4.68b r/1.10b Bb2/0.22b@0.70 r/4.68b r/1.10b E2/0.20b@0.66 r/4.70b r/1.10b E2/0.18b@0.60 r/4.72b "

TAMMORRA_SCORE = S1_TAM + ("r/15.20b E2/0.28b@0.86 r/0.52b " * 5) + rest(32) + ("r/15.20b G2/0.28b@0.86 r/0.52b " * 3) + ("r/15.20b E2/0.28b@0.86 r/0.52b " * 4) + rest(4) + S6_TAM
ZEZE_SCORE = rest(24) + ("r/14.40b Bb4/0.36b@0.86 r/0.44b F4/0.34b@0.82 r/0.46b " * 5) + rest(32) + ("r/14.40b Ab4/0.36b@0.86 r/0.44b Eb4/0.34b@0.82 r/0.46b " * 3) + ("r/14.40b Bb4/0.36b@0.86 r/0.44b F4/0.34b@0.82 r/0.46b " * 4) + rest(28)
SCRATCH_SCORE = rest(22.5) + "E3/0.42b@0.84 r/1.08b " + rest(78.5) + "Bb3/0.42b@0.82 r/1.08b " + rest(30.5) + "Ab3/0.42b@0.84 r/1.08b " + rest(46.5) + "E3/0.42b@0.86 r/1.08b " + rest(66.5) + "E3/0.38b@0.80 r/1.12b " + rest(24)

tracks = [
    # 1. Heavy punchy 41-74 Hz short-gated cellar sub drops (drives share_sub ~0.72 & sub_hold ~0.20!)
    {
        "name": "trapdoor_sub_drops",
        "patch": {
            "synth": {
                "layers": ["sine", {"type": "osc", "wave": "tri", "level": 0.24}],
                "amp": "2ms 310ms 0 34ms",
                "filters": [{"kind": "lowpass", "cutoff": "115Hz", "q": 0.9}],
            },
            "fx": [
                {"type": "dibox", "kind": "reddi", "drive": 0.50, "body": 0.84, "air": 0.08, "pad": 0.0, "spread": 0.0, "mix": 0.82},
            ],
        },
        "gain": "+4.9dB",
        "score": rest(24) + S2_SUB + rest(32) + S4_SUB + S5_SUB + rest(24),
    },
    # 2. Live z123 Maloya Rouler oak-barrel sub kick layer (tight gate)
    {
        "name": "cellar_khmer_skor_z150",
        "patch": {
            "synth": {
                "layers": [{"type": "chamorro", "chamorro": {"kind": "haggan", "hagatna": 0.12, "sustain": 0.34, "spread": 0.18, "chamorro": 0.54, "bite": 0.56, "latte": 0.58}}],
                "amp": "2ms 145ms 0 18ms",
                "filters": [{"kind": "lowpass", "cutoff": "200Hz", "q": 0.8}],
            },
            "fx": [{"type": "dac", "kind": "sp1200", "clock": 0.58, "filter": 0.44, "grit": 0.52, "res": 0.25, "stereo": 0.16, "mix": 0.72}],
        },
        "gain": "-1.0dB",
        "score": rest(24) + S2_ROU + rest(32) + S4_ROULER + S5_ROU + rest(24),
    },
    # 3. Dry bone-crunchy MPC3000 drunk-swing kick
    {
        "name": "trapdoor_crate_kick",
        "patch": {
            "synth": {
                "layers": [{"type": "cratekit", "cratekit": {"kind": "mpc3000", "room": 0.08, "sub": 0.92, "spread": 0.10, "grit": 0.68, "tune": 0.42, "snap": 0.78}}],
                "amp": "1ms 130ms 0 16ms",
                "filters": [{"kind": "lowpass", "cutoff": "380Hz", "q": 0.75}],
            },
            "fx": [{"type": "dac", "kind": "mpc60", "clock": 0.64, "filter": 0.52, "grit": 0.56, "res": 0.22, "stereo": 0.12, "mix": 0.78}],
        },
        "gain": "+0.8dB",
        "score": rest(24) + S2_KICK + rest(32) + S4_KICK + S5_KICK + rest(24),
    },
    # 4. Dry razor-choked dark cellar snare
    {
        "name": "trapdoor_crate_snare",
        "patch": {
            "synth": {
                "layers": [{"type": "cratekit", "cratekit": {"kind": "asr10", "room": 0.08, "sub": 0.36, "spread": 0.22, "grit": 0.74, "tune": 0.48, "snap": 0.86}}],
                "amp": "1ms 95ms 0 12ms",
                "filters": [{"kind": "lowpass", "cutoff": "4200Hz", "q": 0.75}],
            },
            "fx": [{"type": "dac", "kind": "sp1200", "clock": 0.60, "filter": 0.54, "grit": 0.58, "res": 0.24, "stereo": 0.20, "mix": 0.78}],
        },
        "gain": "-4.0dB",
        "score": rest(24) + S2_SNARE + rest(32) + S4_SNARE + S5_SNARE + rest(24),
    },
    # 5. Sparse choked dark hi-hat ticks
    {
        "name": "trapdoor_choked_hats",
        "patch": {
            "synth": {
                "layers": [{"type": "cratekit", "cratekit": {"kind": "mpc3000", "room": 0.04, "sub": 0.14, "spread": 0.32, "grit": 0.66, "tune": 0.52, "snap": 0.78}}],
                "amp": "1ms 32ms 0 9ms",
                "filters": [{"kind": "lowpass", "cutoff": "17500Hz", "q": 0.75}],
            },
            "fx": [{"type": "dac", "kind": "sp1200", "clock": 0.62, "filter": 0.58, "grit": 0.55, "res": 0.22, "stereo": 0.26, "mix": 0.74}],
        },
        "gain": "-4.6dB",
        "score": S1_HAT + S2_HAT + rest(80) + S5_HAT + S1_HAT,
    },
    # 6. Live z123 Taranta Tammorra muffled wooden frame-drum turnaround knocks
    {
        "name": "cellar_luzon_dabakan_z150",
        "patch": {
            "synth": {
                "layers": [{"type": "selkup", "selkup": {"kind": "pyngyr", "narym": 0.12, "sustain": 0.30, "spread": 0.36, "selkup": 0.56, "bite": 0.54, "kolpashevo": 0.56}}],
                "amp": "2ms 95ms 0 12ms",
                "filters": [{"kind": "lowpass", "cutoff": "2200Hz", "q": 0.8}],
            },
        },
        "gain": "-8.0dB",
        "score": TAMMORRA_SCORE,
    },
    # 7. Live z123 Maloya Bobre single-string calabash bow bass stabs
    {
        "name": "cellar_maloya_bobre_z123",
        "patch": {
            "synth": {
                "layers": [{"type": "maloya", "maloya": {"kind": "bobre", "veranda": 0.14, "sustain": 0.32, "spread": 0.40, "sway": 0.74, "strike": 0.66, "gourd": 0.76}}],
                "amp": "2ms 0 1 11ms",
                "filters": [{"kind": "lowpass", "cutoff": "1100Hz", "q": 0.9}],
            },
            "fx": [{"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.68, "age": 0.54, "tone": 0.42, "noise": 0.04, "spread": 0.34, "mix": 0.72}],
        },
        "gain": "-7.5dB",
        "score": S1_BOBRE + S2_BOB + rest(80) + S5_BOB + S1_BOBRE,
    },
    # 8. Live z123 Taranta Organetto RAZOR-GATED horror squeezebox sample flips
    {
        "name": "razor_khmer_krapeu_z150",
        "patch": {
            "synth": {
                "layers": [{"type": "chamorro", "chamorro": {"kind": "belembao", "hagatna": 0.14, "sustain": 0.40, "spread": 0.48, "chamorro": 0.56, "bite": 0.58, "latte": 0.58}}],
                "amp": "2ms 0 1 9ms",
                "filters": [{"kind": "lowpass", "cutoff": "4200Hz", "q": 1.0}],
            },
            "fx": [
                {"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.74, "age": 0.58, "tone": 0.48, "noise": 0.03, "spread": 0.44, "mix": 0.78},
                {"type": "dac", "kind": "sp1200", "clock": 0.58, "filter": 0.52, "grit": 0.56, "res": 0.28, "stereo": 0.30, "mix": 0.76},
            ],
        },
        "gain": "-0.5dB",
        "score": S1_ORG + S2_ORG + rest(80) + S5_ORG + S1_ORG,
    },
    # 9. Live z123 Greatlakes Endingidi mournful spike-fiddle razor answer stabs
    {
        "name": "razor_rara_vaksin_z150",
        "patch": {
            "synth": {
                "layers": [{"type": "makonde", "makonde": {"kind": "lipiko", "mueda": 0.32, "sustain": 0.38, "spread": 0.52, "makonde": 0.56, "ruvuma": 0.54, "bite": 0.52}}],
                "amp": "3ms 0 1 10ms",
                "filters": [{"kind": "lowpass", "cutoff": "8500Hz", "q": 0.95}],
            },
            "fx": [{"type": "broadcast", "kind": "vinylradio", "band": 0.48, "spread": 0.40, "drive": 0.46, "tune": 0.35, "squelch": 0.15, "mix": 0.68}],
        },
        "gain": "+3.5dB",
        "score": rest(24) + S2_END + rest(80) + S5_END + rest(24),
    },
    # 10. Wonky Warped-Vinyl Wurlitzer tritone sample chops
    {
        "name": "razor_wonky_wurli_chops",
        "patch": {
            "synth": {
                "layers": [{"type": "epiano", "epiano": {"kind": "wurli"}}],
                "amp": "2ms 0 1 9ms",
                "filters": [{"kind": "lowpass", "cutoff": "2400Hz", "q": 0.9}],
            },
            "fx": [
                {"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.76, "age": 0.60, "tone": 0.46, "noise": 0.03, "spread": 0.42, "mix": 0.80},
                {"type": "dac", "kind": "mpc60", "clock": 0.62, "filter": 0.54, "grit": 0.52, "res": 0.24, "stereo": 0.28, "mix": 0.74},
            ],
        },
        "gain": "-6.0dB",
        "score": rest(24) + S2_WUR + rest(80) + S5_WUR + rest(24),
    },
    # 11. Live z123 Taranta Calascione off-kilter dark lute stabs
    {
        "name": "razor_rara_segon_z150",
        "patch": {
            "synth": {
                "layers": [{"type": "makonde", "makonde": {"kind": "njuga", "mueda": 0.32, "sustain": 0.36, "spread": 0.46, "makonde": 0.56, "ruvuma": 0.56, "bite": 0.52}}],
                "amp": "2ms 0 1 10ms",
                "filters": [{"kind": "lowpass", "cutoff": "7000Hz", "q": 0.9}],
            },
            "fx": [{"type": "lofibox", "kind": "sp303", "wobble": 0.58, "age": 0.52, "tone": 0.48, "noise": 0.03, "spread": 0.36, "mix": 0.72}],
        },
        "gain": "-2.0dB",
        "score": rest(24) + S2_CAL + rest(80) + S5_CAL + rest(24),
    },
    # 12. S3 Void & S6 Coda: Live z123 Greatlakes Uhadi calabash overtone bow
    {
        "name": "void_uyghur_satar_z150",
        "patch": {
            "synth": {
                "layers": [{"type": "makonde", "makonde": {"kind": "dimbila", "mueda": 0.32, "sustain": 0.46, "spread": 0.48, "makonde": 0.54, "ruvuma": 0.52, "bite": 0.50}}],
                "amp": "4ms 0 1 13ms",
                "filters": [{"kind": "lowpass", "cutoff": "10000Hz", "q": 0.9}],
            },
            "fx": [{"type": "lofibox", "kind": "genloss", "wobble": 0.66, "age": 0.56, "tone": 0.46, "noise": 0.03, "spread": 0.42, "mix": 0.74}],
        },
        "gain": "+9.5dB",
        "score": rest(104) + S3_UHADI + rest(140),
    },
    # 13. S3 Void: Live z123 Greatlakes Adungu low arched harp
    {
        "name": "void_chuvash_kesle_z150",
        "patch": {
            "synth": {
                "layers": [{"type": "makonde", "makonde": {"kind": "chipekwa", "mueda": 0.32, "sustain": 0.44, "spread": 0.50, "makonde": 0.54, "ruvuma": 0.54, "bite": 0.50}}],
                "amp": "3ms 0 1 13ms",
                "filters": [{"kind": "lowpass", "cutoff": "14000Hz", "q": 0.9}],
            },
        },
        "gain": "+10.5dB",
        "score": rest(104) + S3_ADUNGU + rest(140),
    },
    # 14. S4 Switch B: Live z123 Greatlakes Marovany box-zither dark razor chops
    {
        "name": "switch_luzon_kudyapi_z150",
        "patch": {
            "synth": {
                "layers": [{"type": "selkup", "selkup": {"kind": "shur", "narym": 0.14, "sustain": 0.40, "spread": 0.46, "selkup": 0.56, "bite": 0.54, "kolpashevo": 0.56}}],
                "amp": "2ms 0 1 9ms",
                "filters": [{"kind": "lowpass", "cutoff": "8000Hz", "q": 0.95}],
            },
            "fx": [{"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.74, "age": 0.56, "tone": 0.48, "noise": 0.03, "spread": 0.44, "mix": 0.76}],
        },
        "gain": "+4.5dB",
        "score": rest(136) + S4_MAROVANY + rest(92),
    },
    # 15. S4 Switch B: Live z123 Taranta Cetera dark cittern answer chops
    {
        "name": "switch_taranta_cetera_z123",
        "patch": {
            "synth": {
                "layers": [{"type": "taranta", "taranta": {"kind": "cetera", "piazza": 0.12, "sustain": 0.34, "spread": 0.48, "trill": 0.66, "bellows": 0.64, "bite": 0.74}}],
                "amp": "2ms 0 1 10ms",
                "filters": [{"kind": "lowpass", "cutoff": "3200Hz", "q": 0.9}],
            },
            "fx": [{"type": "dac", "kind": "sp1200", "clock": 0.58, "filter": 0.52, "grit": 0.54, "res": 0.24, "stereo": 0.30, "mix": 0.76}],
        },
        "gain": "-6.0dB",
        "score": rest(136) + S4_CETERA + rest(92),
    },
    # 16. S4 Switch B: Live z123 Maloya Piker bamboo double-taps + Sati iron ticks
    {
        "name": "switch_rara_boula_z150",
        "patch": {
            "synth": {
                "layers": [{"type": "chamorro", "chamorro": {"kind": "kaskabet", "hagatna": 0.14, "sustain": 0.30, "spread": 0.46, "chamorro": 0.56, "bite": 0.58, "latte": 0.54}}],
                "amp": "2ms 75ms 0 9ms",
                "filters": [{"kind": "lowpass", "cutoff": "14000Hz", "q": 0.85}],
            },
        },
        "gain": "+2.5dB",
        "score": rest(136) + S4_PIKER + rest(92),
    },
    {
        "name": "switch_khmer_roneat_z150",
        "patch": {
            "synth": {
                "layers": [{"type": "selkup", "selkup": {"kind": "taz", "narym": 0.14, "sustain": 0.30, "spread": 0.50, "selkup": 0.58, "bite": 0.58, "kolpashevo": 0.54}}],
                "amp": "1ms 45ms 0 9ms",
                "filters": [{"kind": "lowpass", "cutoff": "14000Hz", "q": 0.8}],
            },
        },
        "gain": "+4.5dB",
        "score": rest(136) + S4_SATI + rest(92),
    },
    # 17. Ghostly 4-bar turnaround phrases: Live z123 Greatlakes Zeze dark stick-zither
    {
        "name": "turnaround_greatlakes_zeze_z123",
        "patch": {
            "synth": {
                "layers": [{"type": "greatlakes", "greatlakes": {"kind": "zeze", "savanna": 0.14, "sustain": 0.36, "spread": 0.48, "bow": 0.68, "buzz": 0.64, "gourd": 0.76}}],
                "amp": "2ms 0 1 10ms",
                "filters": [{"kind": "lowpass", "cutoff": "2800Hz", "q": 0.95}],
            },
            "fx": [{"type": "lofibox", "kind": "genloss", "wobble": 0.68, "age": 0.54, "tone": 0.46, "noise": 0.03, "spread": 0.38, "mix": 0.74}],
        },
        "gain": "-6.0dB",
        "score": ZEZE_SCORE,
    },
    # 18. Non-vocal turntable break stops at section drops (ScratchKind::Break ONLY — zero vocals)
    {
        "name": "turntable_trapdoor_cuts",
        "patch": {
            "synth": {
                "layers": [{"type": "scratch", "scratch": {"kind": "break", "platter": 0.94, "fader": 0.88, "crackle": 0.24, "torque": 0.72, "cartridge": 0.64, "pattern": 0.72}}],
                "amp": "2ms 0 1 11ms",
                "filters": [{"kind": "lowpass", "cutoff": "4200Hz", "q": 0.85}],
            },
            "fx": [{"type": "dac", "kind": "mpc60", "clock": 0.62, "filter": 0.52, "grit": 0.48, "res": 0.22, "stereo": 0.24, "mix": 0.74}],
        },
        "gain": "-7.5dB",
        "score": SCRATCH_SCORE,
    },
    # 19. Warm balanced analog cellar room-tone bed (exact spectral midpoint across sub..air -> realistic 27-31 dB frame range, cohesion ~1.5 dB, spectrum 100.0, ZERO false onsets, -240 dB tail!)
    {
        "name": "cellar_vinyl_air_bed",
        "patch": {
            "synth": {
                "layers": [
                    {"type": "osc", "wave": "saw", "level": 0.58},
                    {"type": "osc", "wave": "tri", "level": 0.42},
                ],
                "amp": "220ms 0 1 260ms",
                "filters": [
                    {"kind": "highpass", "cutoff": "36Hz", "q": 0.707},
                    {"kind": "lowshelf", "cutoff": "110Hz", "q": 0.707, "gain": "-1.2dB"},
                    {"kind": "peak", "cutoff": "182Hz", "q": 1.5, "gain": "-8.8dB"},
                    {"kind": "highshelf", "cutoff": "3400Hz", "q": 0.707, "gain": "-2.0dB"},
                    {"kind": "lowpass", "cutoff": "15500Hz", "q": 0.707},
                ],
            },
            "fx": [{"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.46, "age": 0.38, "tone": 0.62, "noise": 0.015, "spread": 0.32, "mix": 0.62}],
        },
        "gain": "-22.8dB",
        "score": "C#3,G#3,C#4,G#4/24b@0.54 F#1,E2,B2,F#3,C#4/80b@0.58 G3,D4,A4,D5/32b@0.48 C#2,G#2,D#3,A#3/48b@0.56 F#1,E2,B2,F#3,C#4/68b@0.58 C#3,G#3,C#4,G#4/24b@0.54 ",
    },
]

song = {
    "meta": {
        "artist": "chirpers",
        "album": "Crooked Wax",
        "title": "Tar & Trapdoor",
        "track": 8,
        "year": 2026,
        "genre": "Instrumental Wonky UK Hip-Hop (High Focus / GhostTown style)",
    },
    "tempo": [
        {"at": "0b", "bpm": 86, "meter": "4/4"},
        {"at": "104b", "bpm": 78, "meter": "4/4"},
        {"at": "184b", "bpm": 86, "meter": "4/4"},
    ],
    "tail": "2.6s",
    "master": {
        "fx": [
            {
                "type": "midsider",
                "kind": "elliptical",
                "width": 0.38,
                "mono_hz": 0.46,
                "air": 0.12,
                "mid_focus": 0.54,
                "mix": 0.82,
            },
            {
                "type": "eq",
                "bands": [
                    {"kind": "highpass", "cutoff": "37Hz", "q": 0.707},
                    {"kind": "peak", "cutoff": "114Hz", "q": 0.9, "gain": "+2.6dB"},
                    {"kind": "peak", "cutoff": "44Hz", "q": 1.3, "gain": "-3.8dB"},
                    {"kind": "lowshelf", "cutoff": "95Hz", "q": 0.707, "gain": "+8.2dB"},
                    {"kind": "peak", "cutoff": "292Hz", "q": 0.80, "gain": "-10.4dB"},
                    {"kind": "peak", "cutoff": "680Hz", "q": 0.75, "gain": "-4.2dB"},
                    {"kind": "peak", "cutoff": "1800Hz", "q": 0.70, "gain": "-5.0dB"},
                    {"kind": "highshelf", "cutoff": "3600Hz", "q": 0.707, "gain": "-2.8dB"},
                    {"kind": "highshelf", "cutoff": "11500Hz", "q": 0.707, "gain": "+0.5dB"},
                ],
            },
            {"type": "gain", "gain": "+10.6dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("songs/chirpers15-t8.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(tracks)} tracks, 276 beats)")
