"""The Returning, Green Again 10v9d2, beats [304,384).
Use only the opening *picture* of 01v10 for the match cut.
"""
import json
import sys
import subprocess
from pathlib import Path
from PIL import Image
import numpy as np

score=json.loads(Path('replies.json').read_text())
names="wind vessel wire print body wood thumb heel brush fret air wash spark box glow rock tip hem".split()
mid=[]
for j,(c,b,d) in enumerate([('tip','spark',50),('tip','tip',42),('spark','tip',34),('print','print',26)]):
    for key,lane,at in [('C5',c,146),('B4',b,224)]:
        tick=(j+1)*1536+at
        assert any(n==key and a==tick and h==d for a,n,h,_ in score[lane])
        note='C4' if j>0 and key=='C5' else key
        assert any(n==note and a==tick+d for a,n,h,_ in score['vessel'])
        mid.append(tick+d)
for j,t in enumerate([692,620,579]):
    tick=(j+1)*1536+t
    assert any(n=='C5' and a+h==tick for a,n,h,_ in score['print'])
    assert any(n=='C4' and a==tick for a,n,h,_ in score['vessel'])
    mid.append(tick)
assert any(a+h==5187 and n=='C4' for a,n,h,_ in score['wind'])
assert score['wire'][-1][:3]==[7297,'A3',240]
assert score['print'][-1][:3]==[7328,'A4',144]
assert [round((304*96+t)*2500/9)-8106667 for t in sorted(mid)]==[481111,502777,618889,905555,927222,1025555,1330000,1351666,1440833,1754444,1776111]
assert not score['glow']
buf=sys.stdout.buffer
def write(a):
    buf.write(a.tobytes())
for name in ['backwater.jpg','terrace.jpg','ember.jpg','sickle.png']:
    im=Image.open('art/'+name).convert('RGBA')
    assert im.size==(1376,768)
    if name in ['ember.jpg','sickle.png']:
        rgba=np.array(im)
        r,g,b=rgba[:,:,:3].astype('f').transpose(2,0,1)
        alpha=np.clip((70-g+np.maximum(r,b))*4.6,0,255)
        rgba[:,:,3]=alpha.astype('uint8')
        rgba[:,:,1]=np.minimum(g,np.maximum(r,b)+4)
        im=Image.fromarray(rgba).convert('RGBa')
        for _ in range(4):
            write(im)
            im=im.resize((im.width//2,im.height//2),Image.Resampling.BOX)
    else:
        write(im)
for name,w,h in [('green',560,1019),('flats',1248,702),('gazetteer',1536,864),('laurel',1056,594),('myrtle',1056,594),('privet',1152,648),('flyleaf',1136,639),('indexroom',1152,648),('toy',704,396),('luna',1152,648),('farthing',864,864)]:
    im=Image.open(name+'.png')
    assert im.size==(w,h)
    write(im.convert('RGBA').convert('RGBa'))
with subprocess.Popen([sys.executable,'-B','loans.py'],stdout=subprocess.PIPE) as src:
    head=subprocess.check_output(['./vellum','0'],stdin=src.stdout)
    assert src.wait()==0 and len(head)==1280*720*3
    buf.write(head)
for k,name in enumerate(names):
    for a,p,h,w in score[name]:
        n=p.split(',')[0]
        q=12*(int(n[-1])+1)+['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'].index(n[:-1])
        print(k,a/96,h/96,w,q)
