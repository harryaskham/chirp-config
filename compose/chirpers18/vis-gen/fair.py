"""The Catch. 04v10, Other side, ticks relative to beat 336."""
import json,sys
from PIL import Image
import numpy as np

parts='glass film under haze mist water thumb print kick skin fold silk sweep round trace spoke rim catch'.split()
score=json.load(open("sunset.json"))
def pass_to(source,target,p,q,tick):
    u=tick-336*96
    assert any(t+h==u and n==p for t,n,h,v in score[source])
    assert any(t==u and n==q for t,n,h,v in score[target])
    return round(u*1250/7)

assert [pass_to('round','catch',n,n,k) for k,n in [
    (33603,'F#4'),(35139,'F#4'),(36675,'F#4'),(49859,'E4'),(50883,'F#4')]]==[240536,514821,789107,3143393,3326250]
assert [pass_to('print','catch','F#5','F#4',k) for k in (41283,44355,47427)]==[1611964,2160536,2709107]
assert pass_to('catch','print','F#4','F#5',41332)==1620714
assert pass_to('thumb','thumb','B3','D4',41284)==1612143
assert pass_to('thumb','trace','D4','D4',41393)==1631607
assert pass_to('thumb','round','D4','D4',42929)==1905893
assert pass_to('round','trace','D4','D4',42977)==1914464
for part,n in [('round','D4'),('thumb','B3')]:
    assert [pass_to(part,'spoke',n,'D5',k) for k in (50380,51811)]==[3236429,3491964]
out=sys.stdout.buffer.write
for name,w,h,c in [('art/pavilion.jpg',1376,768,3),('summerwheel.png',1536,864,4),
                   ('auric.png',1440,810,4),('vesper.png',1440,810,4),('footlights.png',1328,747,4),('stalls.png',1376,774,4)]:
    im=Image.open(name)
    assert im.size==(w,h)
    im=im.convert('RGBA' if c==4 else 'RGB')
    if name!='footlights.png':
        out(im.tobytes())
        continue
    # Separate motifs on the shared transparent plate.
    y,x=np.indices((h,w))*1024/w
    full=np.array(im)
    for mask in (x+.72*y<564,(x>670)&(y<372),(x+.72*y>=564)&((x<=670)|(y>=372))):
        a=full.copy()
        a[~mask]=0
        out(a.tobytes())
for i,k in enumerate(parts):
    for t,n,h,v in score[k]:
        p=n.split(',')[0]
        m=12*(int(p[-1])+1)+['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'].index(p[:-1]) if p[0] in 'ABCDEFG' else 0
        print(i,t/96,h/96,v,m)
