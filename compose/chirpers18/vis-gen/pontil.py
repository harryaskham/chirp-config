"""The Glassblower. 01v11d2, beats [96,192), 100 million ticks per beat."""
from PIL import Image
import json, subprocess, sys
import numpy as np

score=json.load(open('half-light.json'))
def cue(part,name,at):
    (note,)=[n for n in score[part] if n[0]==at and n[1]==name]
    return at+note[2]
def sample(t):
    return round(t*22500/10**8)
at=cue('valve','A4',3134000000)
assert [sample(at),sample(cue('light','A4',at))]==[720506,749194]
for i in [0,1]:
    u=6630125000+i*1600000000
    v=cue('thumb','B3',u)
    w=cue('light','B3',v)
    z=cue('valve','B3',w)
    assert v-u==w-v==37500000
    assert [sample(x)-360000*i for x in (u,v,w,z)]==[1491778,1500216,1508653,1525669]
def put(file,w,h,mode='RGBA'):
    im=Image.open(file)
    assert im.size==(w,h)
    sys.stdout.buffer.write(im.convert(mode).tobytes())

put('art/lehr.jpg',1376,768,'RGB')
put('art/estuary.png',1376,768,'RGB')
for f,w in [('boiler',1360),('howdah',1408),('saffire',1024),('dresden3',1216),('dresden4',1216)]:
    put(f+'.png',w,w*9//16)
put('garden.png',1536,576)
for f in ['tide.jpg','ember.jpg']:
    a=np.array(Image.open('art/'+f).convert('RGBA'))
    assert a.shape==(768,1376,4)
    r,g,b=a[:,:,:3].astype('f').transpose(2,0,1)
    a[:,:,3]=np.clip(4.2*(67-g+np.maximum(r,b)),0,255)
    a[:,:,1]=np.minimum(g,np.maximum(r,b)+4)
    sys.stdout.buffer.write(a.tobytes())

# The city's reflection at the cut. Generator RGB only.
with subprocess.Popen([sys.executable,'-B','loans.py'],stdout=subprocess.PIPE) as src:
    frame=subprocess.check_output(['./vellum','1079'],stdin=src.stdout)
    assert src.wait()==0 and len(frame)==1280*720*3
    sys.stdout.buffer.write(frame)
for k,name in enumerate("wrist light intake bloom iris long thread valve under step knuckle paper sand thumb heel".split()):
    for a,p,h,v in score[name]:
        n=p.split(',')[0]
        m=0 if n in ('s','h') else 12*(int(n[-1])+1)+['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'].index(n[:-1])
        print(k,a/10**8,h/10**8,v,m)
