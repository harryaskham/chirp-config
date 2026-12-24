"""05v10d1 Towpath, The other bank. Beats [192,312), at 132 bpm."""
import json
import sys
from PIL import Image

notes=json.load(open('ferrule.json'))
parts="post pawl kite far rope bank reed wake foot sweep stone leather sleeve chain".split()
def handoff(source,dest,pitch,micro):
    assert any(n==pitch and t+h==micro for t,n,h,v in notes[source])
    assert any(n==pitch and t==micro for t,n,h,v in notes[dest])
    return round((192000000+micro)*24/1100)-4189091
assert handoff('sweep','post','D4',8560000)==186764
assert handoff('post','wake','D4',9240000)==201600
assert handoff('sweep','wake','C4',11762500)==256636
assert handoff('sweep','wake','G4',14262500)==311182
assert handoff('pawl','wake','D4',30822500)==672491
assert handoff('wake','kite','D4',31785000)==693491
assert handoff('kite','sweep','D4',33092500)==722018
assert handoff('kite','sweep','C4',45195000)==986073

def stream(name,w,h,c):
    im=Image.open(name)
    assert im.size==(w,h)
    sys.stdout.buffer.write(im.convert("RGBA" if c==4 else "RGB").tobytes())

stream("art/catkins.jpg",1376,768,3)
stream("halter.png",1504,846,4)
stream("shire.png",1536,864,4)
stream("madder.png",1344,756,4)
stream("camellia.png",1200,675,4)
stream("footlights.png",1328,747,4)
for k,part in enumerate(parts):
    for t,n,h,v in notes[part]:
        p=n.split(',')[0]
        m=12*(int(p[-1])+1)+['C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B'].index(p[:-1]) if p[0] in 'ABCDEFG' else 0
        print(k,t/1e6,h/1e6,v,m)
