"""Paper Tide. Respect each tempo; white sides on the outside first."""
from PIL import Image
import sys,json
e=json.load(open("folds.json"))
assert e["5"]["foot"][-1][:3]==[-1975000,"Bb1",912500]
assert e["6"]["line"][0][:3]==[0,"A#2",86]
for path,w,h,c in [('art/curb.jpg',1584,672,3),('autumn.png',720,405,4)]:
    p=Image.open(path)
    assert p.size==(w,h)
    sys.stdout.buffer.write(p.convert('RGBA' if c==4 else 'RGB').tobytes())
k=0
for side,parts,d in [('5','post kite far rope bank reed foot stone chain',10**6),('6','line rubber near far tine tape foot paper lip chips sand arc crease',96)]:
    for name in parts.split():
        for t,p,h,v in e[side][name]:
            print(k,t/d,h/d,v,"CDEFGAB".find(p[0]))
        k+=1
