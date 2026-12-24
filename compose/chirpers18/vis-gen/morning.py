"""Chased birds and their carrier. Two clocks and three views of the kitchen."""
from PIL import Image,ImageFilter
import sys,json
import numpy as np
e=json.load(open('chimney.json'))
assert e['9']['amber'][-1][:3]==[-496250000,'D4',415750000]
assert e['10']['wind'][0][:2]==[0,'D4']
assert e['10']['print'][0][:2]==[242,'D5']
for path,w,h,c in [('whistle.png',1216,684,3),('crate.png',1152,648,4),('jacquard.png',912,1140,4),('art/august.jpg',1584,672,3),('flats.png',1248,702,4)]:
    p=Image.open(path)
    assert p.size==(w,h)
    sys.stdout.buffer.write(p.convert('RGBA' if c==4 else 'RGB').tobytes())
for name in ['ember.jpg','sickle.png']:
    p=Image.open('art/'+name)
    assert p.size==(1376,768)
    a=np.array(p.convert('RGBA'))
    r,g,b=a[:,:,:3].astype('f').transpose(2,0,1)
    key=g-np.maximum(r,b)
    mask=Image.fromarray(np.clip((70-key)*4.6,0,255).astype('uint8'))
    a[:,:,3]=np.asarray(mask.filter(ImageFilter.MinFilter(3)))
    a[:,:,1]=np.minimum(g,np.maximum(r,b)+4)
    sys.stdout.buffer.write(a.tobytes())
k=0
for side,parts,d in [('9','amber neon thumb window weight shoe zip sand',10**8),('10','wind vessel wire print body wood thumb heel brush fret air hem',96)]:
    for name in parts.split():
        for t,p,h,v in e[side][name]:
            print(k,t/d,h/d,v,"CDEFGAB".find(p[0]))
        k+=1
