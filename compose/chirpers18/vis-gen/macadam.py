"""Put the goldwork and projected plates into the two cameras.
An aggregate tile with blue-black mineral inclusions, roughness and puddles."""
import json
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as g
rng=np.random.default_rng(93056)
def noise(size,aspect=1):
    x=rng.standard_normal((1024,1536),dtype="f")
    y=g(x,(size*aspect,size),mode='wrap')
    return y/y.std()
def road():
    chips=noise(.85)+.6*noise(2.7)+.28*noise(7.27)
    pitch=noise(17.71)+noise(46)*.517
    height=chips+.48*pitch
    wet=np.clip(-.5*pitch-.371*height,0,1)
    shine=.571*np.clip(noise(1.67,.59),0,None)
    dry=(1-wet)*np.exp(-abs(height-1.41)*.646)
    slope=(np.roll(chips,-1,axis=0)-np.roll(chips,1,axis=0))
    sparkle=np.maximum(0,slope+.81*shine-1.197)**2
    c=10+8*dry+shine*3+sparkle*7.1
    tint=np.dstack((c*.646,c*1.27+3,c*2.02+7,wet*255))
    return np.uint8(np.clip(tint,0,255))
out=sys.stdout.buffer
for name,size,mode in [('art/gilt.jpg',(1376,768),'RGB'),
                       ('shuttle-presser.png',(1152,648),'RGBA'),
                       ('shuttle-twin.png',(1152,648),'RGBA')]:
    im=Image.open(name).convert(mode)
    assert im.size==size
    out.write(im.tobytes())
out.write(road().tobytes())
cues=json.loads(Path('copies.json').read_text())
assert [t for t,*_ in cues["line"] if t>=0]==[0,465,768,3537,3840,4305]
assert [t for t,*_ in cues["beam"] if 2304<t<3200]==[2306,2546,2786,2930]
for i,name in enumerate("line rubber near far foot beam crease paper sand chips".split()):
    for t,n,d,v in cues[name]:
        print(i,t,d,v,"CDEFGAB".find(n[0]))
