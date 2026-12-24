"""Loose Change. The revised node and brass parts take alternate turns."""
from PIL import Image,ImageFilter
import json, sys
s=json.load(open("change.json"))
notes=sorted((a,p,k) for k in ["node","brass"] for a,p,d,v in s[k] if 2156<=a<=2444)
assert notes==[(2156+i*72,p,"brass" if i%2 else "node") for i,p in enumerate(["C4","D4","D#4","F4","G4"])]
out=sys.stdout.buffer
for path,size,mode,blur in [("unison.png",(1152,648),"RGB",0),
                             ("unison.png",(1152,648),"RGB",5.6),
                             ("felts.png",(1152,648),"RGBA",0),
                             ("art/lintel.png",(1584,672),"RGB",0)]:
    im=Image.open(path).convert(mode)
    assert im.size==size
    if blur:im=im.filter(ImageFilter.GaussianBlur(blur))
    out.write(im.tobytes())
for i,name in enumerate("wool brass knot fall sky left rail shade floor pad snap chip wire node hair float".split()):
    for t,p,d,v in s[name]:
        print(i,t,d,v,"CDEFGAB".index(p[0]))
