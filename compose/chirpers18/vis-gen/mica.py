"""The Silvering, 09v9d1 at beats [272,368). 10^8 ticks per beat."""
from PIL import Image
import json
import sys

import numpy as np

score=json.load(open('silvering.json'))
hinges=[]
for j,(on,pitch,duration,_) in enumerate(score['lastpane']):
    a,n,h,_=score['neon'][j]
    assert pitch==n
    assert (a+h==on if j<14 else on+duration==a)
    at=on if j<14 else a
    hinges.append(round((272+at/10**8)*1440000/59)-6638644)
assert hinges==[117214,166149,507722,555803,617431,898231,946312,1007939,1069383,1288739,1336820,1398448,1459892,1514868,1680102,1743742,1797987,1861810]
assert [round((272+a/10**8)*1440000/59)-6638644 for a,*_ in score['neon'][14:]]==hinges[14:]+[2003370,2070122,2107037,2173851]

def put(file,w,h,mode='RGBA'):
    im=Image.open(file)
    assert im.size==(w,h)
    sys.stdout.buffer.write(im.convert(mode).tobytes())

put('art/roofline.jpg',1584,672,'RGB')
put('art/august.jpg',1584,672,'RGB')
for file in ['art/velour.jpg','art/siberia.png']:
    img=Image.open(file)
    assert img.size==(1376,768)
    r,g,b=np.asarray(img.convert('RGB')).astype('f').transpose(2,0,1)
    green=np.maximum(r,b)
    a=np.clip(1-(g-green-3)/138,0,1)
    g=np.minimum(g,green+2)
    rgb=np.stack((r,g,b),axis=2)*np.minimum(1.52,1/np.maximum(.2,a))[:,:,None]
    sys.stdout.buffer.write(np.dstack((rgb,255*a)).clip(0,255).astype('u1').tobytes())
for part,w in [('mullion',1024),('balcony',1088),('winterbloom',1024),('glider',848),('flats',1248)]:
    put(part+'.png',w,w*9//16)

for part,k in enumerate("amber lastpane neon touch rim stay thumb window thread weight lift shoe zip sand".split()):
    for a,p,h,v in score[k]:
        n=p.split(",")[0]
        m=0 if part>=11 else 12*(int(n[-1])+1)+["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"].index(n[:-1])
        print(part,a/10**8,h/10**8,v,m)
