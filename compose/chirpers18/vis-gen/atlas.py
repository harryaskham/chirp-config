"""16th-storey landing. Cue times are relative to beat 216."""
from PIL import Image
import json,sys
s=json.load(open("pendulum.json"))
a,=[n for n in s['amber'] if n[1]=='G4' and n[0]>0]
r=s['rim'][0]
assert abs(a[0]+a[2]-r[0])<1e-7
assert r[:2]==[13.746875,"G4"]
assert len([a for a in s['lift'] if a[0]>=0])==18
for path,size,mode in [('flats.png',(1248,702),'RGBA'),('art/roofline.jpg',(1584,672),'RGB')]:
    im=Image.open(path).convert(mode)
    assert im.size==size
    sys.stdout.buffer.write(im.tobytes())
for i,name in enumerate('amber lastpane neon touch rim stay thumb window thread weight lift shoe zip sand'.split()):
    for t,p,d,v in s[name]:
        print(i,t,d,v,"CDEFGAB".find(p[0]))
