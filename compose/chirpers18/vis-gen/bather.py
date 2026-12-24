"""Loose Change, Small change, v10d2. Beats [192,320); 96 ticks/beat."""
import json
import sys
from PIL import Image

q=json.load(open("springboard.json"))
parts="wool brass knot fall sky left rail shade floor pad snap chip wire node hair float".split()
def event(i,k,p,n,h=None):
    assert any(t==1536*(i-12)+p and note==n and (h is None or d==h) for t,note,d,v in q[k])
for i,lead in enumerate([29]*5+[19,9,-1],12):
    event(i,"knot",243-lead,"F3",29)
    event(i,"wool",243,"F4",168)
event(15,"sky",272,"F5",24)
event(15,"brass",296,"F5",36)
event(16,"brass",272,"F5",36)
event(15,"wire",505,"D4",104)
event(15,"node",505,"D5",104)
event(15,"hair",609,"D4")
event(15,"brass",620,"C4")

def stream(name,w,h,c=4):
    im=Image.open(name)
    assert im.size==(w,h)
    im=im.convert("RGBA" if c==4 else "RGB")
    if name in ("nautilus8.png","argonaut.png"):
        # Clear the seam where the backshell peeps through the lens.
        for i in range(260,398):
            lo=im.getpixel((i,285));hi=im.getpixel((i,316))
            for j in range(286,316):
                im.putpixel((i,j),tuple(round((l*(316-j)+u*(j-285))/31) for l,u in zip(lo,hi)))
    sys.stdout.buffer.write(im.tobytes())

stream("art/spa.png",1376,768,3)
stream("art/cloudsea.jpg",1376,768,3)
for name in ("nautilus8.png","argonaut.png"):stream(name,1408,792)
stream("fantails.png",1440,810)
stream("dais.png",1408,792)
stream("farthing.png",864,864)
stream("flats.png",1248,702)
import numpy as np
rgb=np.asarray(Image.open("art/velour.jpg").convert("RGB")).astype(np.float32)
assert rgb.shape==(768,1376,3)
r,g,b=rgb.transpose(2,0,1)
excess=g-np.maximum(r,b)
alpha=np.clip(1-(excess-9)/136,0,1)
g[:]=np.minimum(g,np.maximum(r,b)+4)
sys.stdout.buffer.write(np.dstack((rgb,alpha*255)).astype("u1").tobytes())
stream("coping.png",1136,639)
for i,k in enumerate(parts):
    for t,n,h,v in q[k]:
        for a in n.split(","):
            midi=12*(int(a[-1])+1)+['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'].index(a[:-1])
            print(i,t/96,h/96,v,midi)
