"""Score notes are measured in beats from beat 156. Water birds walk to sole."""
import json,sys
from PIL import Image
strip=json.load(open("landings.json"))
a,b,c=strip["tread"]
r,=[q for q in strip["roof"] if q[1]=="F4" and q[0]>0]
assert abs(r[0]+r[2]-b[0])<1e-8 and abs(r[2]*60/136-.075)<1e-8
for name,size in [("land.png",(1200,675)),("passage.png",(1152,648)),("art/upstairs.jpg",(1376,768))]:
    im=Image.open(name).convert("RGB")
    assert im.size==size
    sys.stdout.buffer.write(im.tobytes())
for i,name in enumerate("roof floor shadow glide keel hang ground pedal sole coat dust tread".split()):
    for t,p,d,v in strip[name]:
        print(i,t,d,v,"CDEFGAB".index(p[0]))
