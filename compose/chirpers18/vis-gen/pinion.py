"""Pawl carries the chain sound on six plucks; 15 frames per beat."""
import json,sys
from PIL import Image
e=json.load(open("tick.json"))
assert [n[0] for n in e["pawl"]]==[8560000,20560000,32560000,44560000,49062500,61062500]
assert e["chain"][-1][:3]==[47538000,"h",210000]
for name,w,h,c in [('varnish',1216,684,3),('cog',800,800,4),('art/rushes',1584,672,3),('luna',1152,648,4)]:
    a=Image.open(name+'.png')
    assert a.size==(w,h)
    sys.stdout.buffer.write(a.convert("RGBA" if c==4 else "RGB").tobytes())
for k,part in enumerate('post pawl kite far rope bank reed wake foot sweep stone leather sleeve chain'.split()):
    for t,p,h,v in e[part]:
        print(k,t/1e6,h/1e6,v,"CDEFGAB".find(p[0]))
