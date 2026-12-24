"""The Tide Watch. Read the plates and check every pitch transfer in ticks."""
import json
import sys
from PIL import Image

lanes="glass film under haze mist water thumb print kick skin fold silk sweep round trace spoke rim catch".split()
score=json.load(open("repeats.json"))
for part,tick,note in [
    ("glass",687,"E5"),("glass",5295,"E5"),("spoke",5457,"D5"),
    ("film",5812,"D4"),("print",5931,"F#5"),
    ("round",9939,"E4"),("round",10217,"B3"),("round",10444,"D4"),("print",10564,"F#5"),
    ("round",11467,"E4"),("round",11729,"B3"),("round",11875,"D4"),("print",12019,"F#5")]:
    assert any(a+d==tick and p==note for a,p,d,v in score[part])
    assert any(q[0]==tick and q[1][:-1]==note[:-1] for lane in lanes if lane!=part for q in score[lane])
out=sys.stdout.buffer.write
for img,w,h,c in [("pipes",864,486,3),("duet",1152,648,4),("pendant",1152,1152,4),
                  ("saffron",960,540,4),("ivory",960,540,4),("art/silverbirch",1376,768,3)]:
    plate=Image.open(img+".png")
    assert plate.size==(w,h)
    out(plate.convert("RGBA" if c==4 else "RGB").tobytes())
semitones={"C":0,"D":2,"E":4,"F":5,"G":7,"A":9,"B":11}
for k,part in enumerate(lanes):
    for tick,note,d,v in score[part]:
        p=note.split(",")[0]
        pitch=12*(1+int(p[-1]))+semitones[p[0]]+("#" in p) if p[0] in semitones else 0
        out(f"{k} {tick/96} {d/96} {v} {pitch}\n".encode())
