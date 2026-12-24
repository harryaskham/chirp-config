"""The Borrowed Fair. Times are relative to the edge of their own song."""
from PIL import Image
import numpy as np
import json,sys
e=json.load(open("reverse.json"))
assert e["3"]["breath"][-1][:3]==[-29975000,"F#3",17900000]
assert e["4"]["glass"][0][:3]==[0,"F#5",264]
assert e["4"]["catch"][0][:3]==[195,"F#4",72]
for name,w,h,c in [('whorl.png',1248,702,4),('art/deepstreet.jpg',1584,672,3),('art/promenade.jpg',1584,672,3),('art/tide.jpg',1376,768,4),('lookout.png',1152,648,4),('garden.png',1536,576,4),('art/mirror.png',1376,768,4)]:
    a=Image.open(name)
    assert a.size==(w,h)
    if name in ('art/tide.jpg','art/mirror.png'):
        rgb=np.array(a.convert("RGB"),dtype="f")
        r,g,b=rgb.transpose(2,0,1)
        alpha=np.clip(1-(g-np.maximum(r,b)-17)/121.,0,1)
        g[:]=np.minimum(g,np.maximum(r,b)*1.04+9)
        sys.stdout.buffer.write(np.uint8(np.dstack((rgb,alpha*255))).tobytes())
    else:
        sys.stdout.buffer.write(a.convert("RGBA" if c==4 else "RGB").tobytes())
k=0
for side,parts,d in [('3','breath wiper upper pane rail velour axle cord wheel hush drops',10**7),('4','glass under haze mist water thumb print kick skin fold silk round catch',96)]:
    for name in parts.split():
        for t,p,h,v in e[side][name]:
            print(k,t/d,h/d,v,"CDEFGAB".find(p[0]))
        k+=1
