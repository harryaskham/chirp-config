"""The Early Shadow, 02v11d3. Half pedal, [192,272), 96 ticks per beat."""
import sys,json
import numpy as np
from PIL import Image

score=json.load(open('pedal.json'))
times=[]
def sample(t):return round((192*96+t)*1875/7)-4937143
for j,(u,k,d,_) in enumerate(score['held'][1:]):
    a,n,h,_=score['ring'][4*(j+1)]
    assert a+h==u and n==k
    ((c,p,r,_),)=[q for q in score['draught'] if q[0]==u+48]
    assert k[0]+'4'==p
    assert c+r==u+d or (j==0 and (u+d,n) in [(t,m) for t,m,*_ in score['intake']])
    times.append([sample(i) for i in [u,c,u+d,c+r]])
assert times==[[427500,440357,476250,501428],[851786,864643,912857,912857],[1243928,1256786,1292143,1292143],[1648928,1661786,1684286,1684286]]

def put(name,w,h,mode='RGBA'):
    im=Image.open(name)
    assert im.size==(w,h)
    sys.stdout.buffer.write(im.convert(mode).tobytes())
put('art/wetpavement.png',1376,768,'RGB')
for name,w in [('shelter',1408),('motor',1584),('canopy2',1216),('canopy3',1216)]:
    put(name+'.png',w,w*9//16)
a=np.array(Image.open('art/marigold.jpg').convert('RGBA'))
assert a.shape==(1264,848,4)
r,g,b=a[:,:,:3].astype('f').transpose(2,0,1)
mask=np.clip(1-(g-np.maximum(r,b)-7)/157,0,1)
a[:,:,3]=np.uint8(mask*255)
a[:,:,1]=np.minimum(g,np.maximum(r,b)+3)
sys.stdout.buffer.write(a.tobytes())
for k,name in enumerate('felt left chord octave current air intake ring step wood hush fine key after draught film stub carbon ride held'.split()):
    for t,p,h,v in score[name]:
        n=p.split(',')[0]
        m=12*(int(n[-1])+1)+['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'].index(n[:-1])
        print(k,t/96,h/96,v,m)
