import json,sys
from PIL import Image,ImageFilter
import numpy as np
def img(name):
    return Image.open("art/"+name).convert("RGB").resize((1024,576),Image.Resampling.LANCZOS)
out=sys.stdout.buffer.write
out(img("lights.jpg").tobytes())
out(img("terrace.jpg").filter(ImageFilter.GaussianBlur(9)).tobytes())
out(img("estuary.png").tobytes())
rgb=np.array(Image.open("art/tide.jpg").convert("RGB"),dtype="f")
assert rgb.shape==(768,1376,3)
r,g,b=rgb.transpose(2,0,1)
a=np.clip(1-(g-np.maximum(r,b)-17)/121.,0,1)
g[:]=np.minimum(g,np.maximum(r,b)*1.04+9)
out(np.uint8(np.dstack((rgb,a*255))).tobytes())
for name,w,h,c in [('railway.png',1152,648,4),('manifold.png',1216,684,4),('fanlight.png',1248,702,4),('art/bluehour.png',1024,1024,3)]:
    im=Image.open(name)
    assert im.size==(w,h)
    out(im.convert('RGBA' if c==4 else 'RGB').tobytes())
notes=json.load(open("points.json"))
for tick in [13229,17229]:
    assert any(q[0]+q[2]==tick and q[1]=='B3' for q in notes['wiper'])
    assert any(q[:2]==[tick,'B3'] for q in notes['rail'])
rows=[]
for i,k in enumerate("lamp streak rail upper axle wheel wiper drops cord velour breath pane hush vapour".split()):
    for t,p,d,v in notes[k]:
        n='ABCDEGF'.index(p[0]) if p[0] in 'ABCDEFG' else 0
        rows.append(f"{i} {t/400} {d/400} {v} {n}")
out((str(len(rows))+"\n"+"\n".join(rows)+"\n").encode())
