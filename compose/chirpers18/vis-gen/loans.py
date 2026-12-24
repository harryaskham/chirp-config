"""The Lending Library, opening 96 beats, ninth pass only."""
from flight import ART, PARTS, FILES, texture
from PIL import Image
import sys,json
j=json.load(open("reading.json"))
assert j["thumb"][2][:3]==[1280500000,"A3",443000000]
assert j["long"][0][:3]==[1723500000,"A3",1370250000]
notes=[(k,a/1e8,h/1e8,v,ord(p[0])) for k,name in enumerate(PARTS+["knuckle"]) for a,p,h,v in j[name]]
f=sys.stdout.buffer
f.write((str(len(notes))+"\n").encode())
for n in notes:
    f.write(("%d %.10f %.10f %.6f %d\n"%n).encode())
for name in FILES:
    keyed=3<=FILES.index(name)<=5
    a=texture(ART/name,keyed)
    for i in range(4 if keyed else 1):
        f.write(a.tobytes())
        a=a.reduce(2)
for name,w,h in [("indexroom",1152,648),("soundboard",1536,864),("nacre",1352,760)]:
    a=Image.open(name+".png").convert("RGBA").convert("RGBa")
    assert a.size==(w,h),a.size
    for i in range(5 if name=="indexroom" else 1):
        f.write(a.tobytes())
        a=a.resize((a.width//2,a.height//2),Image.Resampling.BOX)
