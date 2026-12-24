"""The Night Exchange. Inside Lane v12d2 beats [192,400)."""
import sys, json, subprocess
import numpy as np
from PIL import Image
q=json.load(open("calls.json"))
voices="wrist light intake bloom iris long thread valve under step knuckle paper sand thumb heel".split()
links=json.load(open("lines.json"))
assert len(q)==15 and len(links)==55
for a,n,t,sample,dest in links:
    assert any(p+d==t and n in m.split(',') for p,m,d,v in q[a])
    assert any(p==t and n in m.split(',') for p,m,d,v in q[dest])
    # The time origin is beat 192, 4320000 samples. Resolve exact halves
    # upwards as a nominal mark; retain the tick for sub-sample timing.
    assert (t*22500+50000000)//100000000==sample
def plate(path,w,h,c="RGBA"):
    im=Image.open(path)
    assert im.size==(w,h)
    sys.stdout.buffer.write(im.convert(c).tobytes())
with subprocess.Popen([sys.executable,"-B","refire.py"],stdout=subprocess.PIPE) as src:
    out=subprocess.check_output(["./duplex","1079"],stdin=src.stdout)
    assert src.wait()==0 and len(out)==2764800
    sys.stdout.buffer.write(out)
plate("art/nightdesk.png",1376,768,"RGB")
plate("art/skylines.jpg",1584,672,"RGB")
for name,w in zip(["telefonist","uniform","trader","receivers","kiosk","dresden3","toy","motor","canopy2","shelter"],[1472,1408,1536,1344,1464,1216,704,1584,1216,1408]):
    plate(name+".png",w,w*9//16)
plate("art/wetpavement.png",1376,768,"RGB")
a=np.array(Image.open("art/marigold.jpg").convert("RGBA"))
assert a.shape==(1264,848,4)
r,g,b=a[:,:,:3].astype('f').transpose(2,0,1)
mask=np.clip(1-(g-np.maximum(r,b)-7)/157,0,1)
a[:,:,3]=np.uint8(mask*255)
a[:,:,1]=np.minimum(g,np.maximum(r,b)+3)
sys.stdout.buffer.write(a.tobytes())
plate("cabinet.png",1376,774)
plate("porcelainwire.png",1280,720)
for k,name in enumerate(voices):
    for t,p,h,v in q[name]:
        for n in p.split(','):
            m=0 if n in ('h','s','hp') else 12*(int(n[-1])+1)+['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'].index(n[:-1])
            print(k,t/1e8,h/1e8,v,m)
