"""Night Post. 06v9 score, 96 ticks per beat from beat 160."""
from PIL import Image
import json
import sys
c=json.load(open('rounds.json'))
def has(part,at,note,length):
    assert any(q[:3]==[at,note,length] for q in c[part])
has("beam",3554,"C5",96)
has("crease",3650,"C4",48)
has("beam",3698,"C#5",240)
has("arc",5090,"C5",96)
has("crease",5186,"C4",24)
has("crease",5210,"C#4",24)
has("arc",5234,"C#5",240)
assert any("C#4" in n and a+d==3698 for a,n,d,_ in c["tine"])
for name,w,h,channels in [("art/mews.jpg",1584,672,3),("scarlet.png",1504,846,4),("spokes.png",640,640,4),("seal.png",544,306,4),("gaslight.png",544,1088,4)]:
    img=Image.open(name)
    assert img.size==(w,h)
    sys.stdout.buffer.write(img.convert("RGBA" if channels==4 else "RGB").tobytes())
for k,name in enumerate("line rubber near far tine tape span foot paper lip chips sand beam arc crease".split()):
    for a,p,h,v in c[name]:
        print(k,a/96,h/96,v,{"C5":72,"C4":60,"C#4":61,"C#5":73}.get(p,0))
