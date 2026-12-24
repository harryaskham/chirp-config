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
rows=[]
for i,k in enumerate("lamp streak rail upper axle wheel wiper drops cord velour".split()):
    for t,d,v,p in json.load(open("passing.json"))[k]:
        rows.append(f"{i} {t/400-140} {d/400} {v} {'ABCDEGF'.index(p[0]) if p[0] in 'ABCDEFG' else 0}")
out((str(len(rows))+"\n"+"\n".join(rows)+"\n").encode())
