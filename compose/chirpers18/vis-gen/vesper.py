"""A third hand, Under the Flyover v10d1, beats [224,352), 136 bpm."""
import json
import sys
from PIL import Image

notes=json.load(open("antiphon.json"))
parts="latch roof floor shadow glide keel hang ground pedal sole coat dust tread".split()
def catch(a,n,b,m,t):
    assert any(p==n and at+h==t for at,p,h,v in notes[a])
    assert any(p==m and at==t for at,p,h,v in notes[b])
    return round((22400000000+t)*36/170000)-4743529
for q,s in zip([757250000,3932250000,10182250000],[160359,832712,2156242]):
    assert catch("tread","C4","shadow","C4",q)==s
assert catch("shadow","C4","latch","C4",10205120000)==2161085
assert catch("shadow","C5","tread","C4",9753750000)==2065500
assert catch("roof","C5","hang","C5",9756500000)==2066083

def stream(name,w,h,c=4):
    im=Image.open(name)
    assert im.size==(w,h)
    sys.stdout.buffer.write(im.convert("RGBA" if c==4 else "RGB").tobytes())

stream("art/oculus.jpg",1376,768,3)
stream("console.png",1440,810)
stream("choir.png",1408,792)
for i in range(1,4):stream(f"organist{i}.png",1120,630)
stream("fen.png",1216,684)
stream("primaries.png",1024,576)
stream("reeds.png",1280,720)
stream("parish.png",1440,810)
for k,part in enumerate(parts):
    for t,n,h,v in notes[part]:
        m=12*(int(n[-1])+1)+['C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B'].index(n[:-1])
        print(k,t/1e8,h/1e8,v,m)
