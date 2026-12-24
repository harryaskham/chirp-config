"""Night Watch: matte cleanup, geometry plates and music clocks."""
from PIL import Image
import sys,json
import numpy as np
e=json.load(open('whiskers.json'))
assert e['8']['wool'][-1][1]=="G3"
assert e['9']['amber'][0][:2]==[4750000,'G3']
assert len(e['9']['shoe'])==14
im=Image.open("art/soot.png")
assert im.size==(1456,720)
a=np.asarray(im.convert("RGB")).astype(float)
r,g,b=a.transpose(2,0,1)
alpha=1-np.clip((g-np.maximum(r,b)-8)/196,0,1)
g[:]=np.minimum(g,np.maximum(r,b)+5)
a/=np.maximum(.27,alpha[:,:,None])
sys.stdout.buffer.write(np.clip(np.dstack([a,alpha*255]),0,255).astype('uint8').tobytes())
for path,w,h,c in [('art/roofline.jpg',1584,672,3),('pots.png',1136,639,4),('coping.png',1136,639,4),('flats.png',1248,702,4),('farthing.png',864,864,4)]:
    p=Image.open(path)
    assert p.size==(w,h)
    sys.stdout.buffer.write(p.convert('RGBA' if c==4 else 'RGB').tobytes())
k=0
for side,parts,d in [('8','wool knot fall left rail shade floor pad snap chip wire node hair',96),('9','amber neon touch rim stay thumb window thread weight lift shoe zip sand',10**8)]:
    for name in parts.split():
        for t,p,h,v in e[side][name]:
            print(k,t/d,h/d,v,"CDEFGAB".find(p[0]))
        k+=1
