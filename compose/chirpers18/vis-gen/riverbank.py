"""Long Pull. All onset positions relative to the first frame. 15 frames a beat."""
from PIL import Image, ImageFilter
import json, sys
e=json.load(open('strand.json'))
for tick,flute in [(17030000,17507500),(66530000,67270000)]:
    assert any(a+h==tick and p=="D4" for a,p,h,_ in e['post'])
    assert any(a==tick and a+h==flute and p=="D4" for a,p,h,_ in e['wake'])
    assert any(a==flute and p=="D4" for a,p,h,_ in e['kite'])
assert [q[:3] for q in e["kite"] if q[0]==127785000]==[[127785000,"D4",2952500]]
for name,w,h,c in [('art/rushes',1584,672,3),('luna',1152,648,4),('cog',800,800,4),
                   ('resonator',1280,720,4),('maybells',1104,621,4),('chenille',1024,576,4),
                   ('art/silverbirch',1376,768,3)]:
    img=Image.open(name+'.png')
    assert img.size==(w,h)
    sys.stdout.buffer.write(img.convert('RGBA' if c==4 else 'RGB').tobytes())
    if name.startswith('art/'):
        sys.stdout.buffer.write(img.convert("RGB").filter(ImageFilter.GaussianBlur(12)).tobytes())
for k,part in enumerate("post pawl kite far rope bank reed wake foot sweep stone leather sleeve chain".split()):
    for a,p,d,v in e[part]:
        print(k,a/1e6,d/1e6,v,{"Bb":0,"C":1,"D":2,"Eb":3,"F":4,"G":5,"A":6}.get(p.split(",")[0][:-1],-1))
