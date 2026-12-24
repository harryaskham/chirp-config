"""The last 48 beats of Green Again. Use 01's chroma keys but not its score."""
from PIL import Image,ImageFilter
import numpy as np
import sys,json
from pathlib import Path
def texture(path, actor):
    image = Image.open(path).convert("RGBA")
    if image.size != (1376, 768):
        raise ValueError((path, image.size))
    if not actor:
        return image
    rgba = np.array(image)
    r, g, b = rgba[:, :, :3].astype("f").transpose(2, 0, 1)
    key = g - np.maximum(r, b)
    alpha = Image.fromarray(np.clip((70 - key) * 4.6, 0, 255).astype("uint8"))
    rgba[:, :, 3] = np.array(alpha.filter(ImageFilter.MinFilter(3)))
    rgba[:, :, 1] = np.minimum(g, np.maximum(r, b) + 4)
    return Image.fromarray(rgba).convert("RGBa")  # premultiplied



def setup(f):
    cues=json.loads(Path("afteryou.json").read_text())
    order="wind vessel wire print body wood thumb heel brush fret air wash spark box glow rock tip hem".split()
    assert cues['wire'][-1][:3]==[4225,'A3',240]
    assert all(all(t+d<=4608 for t,n,d,v in rows) for rows in cues.values())
    print(sum(len(rows) for rows in cues.values()),file=f)
    for i,k in enumerate(order):
        for t,n,d,v in cues[k]:
            print(i,t/96,d/96,v,ord(n[0]),file=f)
    f.flush()
    for name in ['lights.jpg','terrace.jpg','ember.jpg','sickle.png']:
        keyed=name in ('ember.jpg','sickle.png')
        a=texture(Path('art')/name,keyed)
        for j in range(4 if keyed else 1):
            f.buffer.write(a.tobytes())
            if keyed:a=a.resize((a.width//2,a.height//2),Image.Resampling.BOX)
    for k,size in [('green.png',(560,1019)),('flats.png',(1248,702))]:
        a=Image.open(k)
        assert a.size==size
        f.buffer.write(a.convert("RGBA").convert("RGBa").tobytes())
setup(sys.stdout)
