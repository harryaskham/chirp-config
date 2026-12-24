"""Pack the plates and the beat-domain score strip, verify The Mooring."""
import sys
import json
from PIL import Image
strip=json.load(open("reach.json"))
d,= [n for n in strip["rope"] if n[1]=="D3" and 0<n[0]<24]
r,= [n for n in strip["wake"] if n[1]=="D4" and 0<n[0]<24]
assert abs(r[0]-d[0]-d[2]-.005)<1e-5
for name,mode,size in [("art/meres.jpg","RGB",(1376,768)),("garden.png","RGBA",(1536,576))]:
    im=Image.open(name).convert(mode)
    assert im.size==size
    sys.stdout.buffer.write(im.tobytes())
for part,who in enumerate("post kite rope bank reed wake foot stone far".split()):
    for t,p,d,v in strip[who]:
        print(part,t,d,v,"CDEFGAB".index(p[0]))
