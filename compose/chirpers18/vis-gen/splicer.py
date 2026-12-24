"""Green Again, Open string v10d2. Beats [240,384).
Run with 'rushes' first, once, to strike a contact print from
the nine preceding silent sequences. No album sound in this step.
"""
import sys
import subprocess as sp
from pathlib import Path
import json
from PIL import Image
q=json.load(open("projection.json"))
parts="wind vessel wire print body wood thumb heel brush fret air wash spark box glow rock tip hem".split()
assert len(q)==len(parts) and sum(map(len,q.values()))==437
T=96
def onset(tick):
    return round((23040+tick)*2880000/10368)-6400000
def shared(a,l,b,t,r,sample):
    n=next(ev for ev in q[a] if ev[0]==l)
    m=next(ev for ev in q[b] if ev[0]==t)
    assert n[0]+n[2]==m[0] and n[1]+m[1]==r and onset(t)==sample
shared('wire',13105,'print',13298,'E3E5',3693889)
assert q['wire'][-1][:3]==[13441,'A3',240] and q['print'][-1][:3]==[13472,'A4',144]
assert list(map(onset,[13105,13394,13441,13472,13616,13681]))==[3640278,3720556,3733611,3742222,3782222,3800278]
# Catch each D on the pipe's way to B. End of the upper D on B entry;
# B in Printed glass picks up the pipe's B release, then sends it to Vessel.
for t in [1536,3072,4608,6144]:
    shared('wind',t,'print',t+223,'D4D5',onset(t+223))
    shared('print',t+223,'wind',t+291,'D5B3',onset(t+291))
    shared('wind',t+291,'print',t+356,'B3B4',onset(t+356))
    shared('print',t+356,'vessel',t+435,'B4C5',onset(t+435))
# The first note gets shorter as the second grows. The C entrusts
# more of its time to the next player; the last move is down to B.
for lane,first,second,pcs in [
        ('tip',7826,7876,'C5C5'),('spark',7904,7954,'B4B4'),
        ('tip',9362,9404,'C5C4'),('tip',9440,9482,'B4B4'),
        ('spark',10898,10932,'C5C4'),('tip',10976,11010,'B4B4'),
        ('print',12434,12460,'C5C4'),('print',12512,12538,'B4B4')]:
    shared(lane,first,'vessel',second,pcs,onset(second))
rushes=[('fireside',14.9),('halfpedal',19.1),('windward',22.2),
        ('circus',47.8),('brushstroke',30.3),('cavalcade',35.7),
        ('voluntary',38.2),('springtide',26.1),('highwire',52.3)]
strip=Path('workprint.rgb')
if sys.argv[1:]==['rushes']:
    with strip.open('xb') as out:
        for name,start in rushes:
            print(name,flush=True)
            sp.run(['ffmpeg','-nostdin','-v','error','-threads','1','-filter_threads','1','-ss',str(start),'-i',name+'.mp4','-an','-vf','fps=27,scale=384:216:flags=lanczos','-frames:v','240','-threads:v','1','-f','rawvideo','-pix_fmt','rgb24','pipe:1'],stdout=out,check=True)
    assert strip.stat().st_size==2160*384*216*3
    sys.exit()
assert strip.stat().st_size==2160*384*216*3
def stream(name,w,h,mode="RGBA"):
    im=Image.open(name)
    assert im.size==(w,h)
    sys.stdout.buffer.write(im.convert(mode).tobytes())
stream('art/odeon.jpg',1584,672,'RGB')
for name,w in zip(['lamphouse','magazines','curtains10','pedalo','sovereign','dresden3'],[1376,1216,1280,1440,1376,1216]):
    stream(name+'.png',w,w*9//16)
stream('green.png',560,1019)
stream('flats.png',1248,702)
for source,binary,frame in [('hems.py','kites','2399'),('loans.py','vellum','0')]:
    with sp.Popen([sys.executable,'-B',source],stdout=sp.PIPE) as p:
        rgb=sp.check_output(['./'+binary,frame],stdin=p.stdout)
        assert len(rgb)==1280*720*3 and p.wait()==0
        sys.stdout.buffer.write(rgb)
import numpy as np
# The early passenger from One Stop Short.
a=np.array(Image.open("art/marigold.jpg").convert("RGBA"))
assert a.shape==(1264,848,4)
r,g,b=a[:,:,:3].astype('f').transpose(2,0,1)
mask=np.clip(1-(g-np.maximum(r,b)-7)/157,0,1)
a[:,:,3]=np.uint8(mask*255)
a[:,:,1]=np.minimum(g,np.maximum(r,b)+3)
sys.stdout.buffer.write(a.tobytes())
for i,k in enumerate(parts):
    for tick,n,h,v in q[k]:
        for a in n.split(','):
            midi=12*(int(a[-1])+1)+['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'].index(a[:-1])
            print(i,tick/T,h/T,v,midi)
