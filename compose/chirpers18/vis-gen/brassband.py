"""The Concertina, 06v10d2; 124 bpm, 96 ticks, beats [256,384)."""
import json
import sys
from PIL import Image
notes=json.load(open("bellows.json"))
parts="line rubber near far tine tape span bend foot paper lip chips sand beam arc crease".split()
def sample(t):
    return round((24576+t)*7500/31)-5945806
pairs=[sample(t+h) for t,n,h,_ in notes["line"] for a,m,d,_ in notes["rubber"]
       if n==m and t<a<t+h<a+d]
assert len(pairs)==23 and pairs[:2]==[12581,130162]
for high,low,t,end in [("C#5","C#4",2738,2882),("C#5","C#4",6506,6722)]:
    assert any(a+d==t and n==high for a,n,d,_ in notes["arc"])
    assert any(a==t and a+d==end and n==high for a,n,d,_ in notes["crease"])
    assert any(a==end and n==low for a,n,d,_ in notes["crease"])
assert list(map(sample,[2738,2882,6506,6722]))==[662420,697259,1574033,1626291]
for high,low,t in [("C5","C4",3650),("B4","B3",4418),("C5","C4",5954),("C5","C4",9794)]:
    assert any(a+d==t and n==high for a,n,d,_ in notes["arc"])
    assert any(a==t and n==low for a,n,d,_ in notes["crease"])
def stream(name,w,h,c):
    im=Image.open(name)
    assert im.size==(w,h)
    sys.stdout.buffer.write(im.convert("RGBA" if c==4 else "RGB").tobytes())


stream("art/leadenhall.png",1376,768,3)
stream("festival.png",1504,846,4)
stream("pennants.png",1152,648,4)
stream("bandsman.png",1408,792,4)
stream("reeds.png",1280,720,4)
stream("arcade.png",1184,666,4)
stream("fen.png",1216,684,4)
stream("primaries.png",1024,576,4)
for k,part in enumerate(parts):
    for t,n,h,v in notes[part]:
        p=n.split(',')[0]
        m=12*(int(p[-1])+1)+['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'].index(p[:-1])
        print(k,t/96,h/96,v,m)
