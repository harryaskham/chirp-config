"""The Kite String, Night Bus Window 03v10d1, [230,320), 400 ticks per beat."""
import json,sys,subprocess
from PIL import Image

score=json.load(open("headwind.json"))
def bridge(p,n,t,q,m):
    assert any(a+d==t and key==n for a,key,d,v in score[p])
    assert any(a==t and key==m for a,key,d,v in score[q])
    return t*72

assert [bridge(*line) for line in [
    ('pane','G3',10211,'breath','G3'),
    ('breath','G3',10611,'rail','G3'),
    ('rail','G3',10806,'vapour','G4'),
    ('breath','G3',14432,'streak','G3'),
    ('streak','G3',14624,'vapour','G4'),
    ('rail','G4',18806,'vapour','E4'),
    ('pane','G3',22018,'breath','G3'),
    ('breath','G3',22226,'rail','G4'),
    ('rail','G4',22624,'vapour','G4'),
    ('wiper','C4',30814,'rail','C4'),
    ('rail','B3',31418,'wiper','B3')
]]==[735192,763992,778032,1039104,1052928,1354032,1585296,1600272,1628928,2218608,2262096]

# Pictorial match only. The previous score and audio are not joined here.
out=sys.stdout.buffer.write
with subprocess.Popen(['python3','-B','gradient.py'],stdout=subprocess.PIPE) as p:
    raw=subprocess.check_output(['./subway','1295'],stdin=p.stdout)
    assert p.wait()==0 and len(raw)==1024*576*3
out(Image.frombytes("RGB",(1024,576),raw).resize((1280,720),Image.Resampling.LANCZOS).tobytes())
for name,w,h,c in [('art/headlands.jpg',1376,768,3),('papillon.png',1616,909,4),('watchtower.png',1344,756,4),('drag.png',1280,720,4),('manifold.png',1216,684,4),('toy.png',704,396,4)]:
    im=Image.open(name)
    assert im.size==(w,h)
    out(im.convert('RGBA' if c==4 else 'RGB').tobytes())
for part,name in enumerate('lamp streak rail upper axle wheel wiper drops cord velour breath pane hush vapour'.split()):
    for t,p,d,v in score[name]:
        n=p.split(',')[0]
        m=0 if n[0]=='s' else 12*(int(n[-1])+1)+['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'].index(n[:-1])
        print(part,t/400,d/400,v,m)
