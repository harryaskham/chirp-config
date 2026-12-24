"""Loose Change v9. Three Keys. 96 ticks per beat beginning at beat 128."""
from PIL import Image
import sys
import json

with open("octaves.json") as f:
    score=json.load(f)
def passkey(send,take,off,up,down):
    assert any(a+h==off and n==up for a,n,h,v in score[send])
    assert any(a==off and n==down for a,n,h,v in score[take])
for tick in [505,6649]:
    passkey("left","sky",tick,"D3","D5")
for tick,dur in [(2041,12),(3577,24)]:
    passkey("wool","sky",tick,"D4","D5")
    passkey("float","sky",tick,"D4","D5")
    passkey("sky","float",tick+dur,"D5","D5")
    passkey("float","hair",tick+122,"D5","D4")
passkey("float","sky",5137,"D5","D4")
passkey("sky","float",5185,"D4","D4")
passkey("float","hair",5217,"D4","D4")
passkey("float","sky",8161,"D5","D5")
passkey("sky","float",8185,"D5","D4")
passkey("float","left",8233,"D4","D4")
passkey("left","hair",8289,"D4","D4")
passkey("left","wool",9649,"D3","D4")
passkey("wool","sky",9721,"D4","D5")
passkey("sky","brass",9745,"D5","D5")
for name,w,h in [('art/ballroom',1376,768),('cardinal',1376,774),('teal',1376,774),('chandelier',1152,648),('pianola',1024,576),('duet',1152,648)]:
    im=Image.open(name+'.png')
    assert im.size==(w,h)
    sys.stdout.buffer.write(im.convert('RGB' if name.startswith('art/') else 'RGBA').tobytes())
embroidery=Image.open('art/gilt.jpg').convert('RGB')
assert embroidery.size==(1376,768)
embroidery.putalpha(embroidery.convert("L").point(lambda p:max(0,min(255,(p-5)*7))))
sys.stdout.buffer.write(embroidery.tobytes())
for part,name in enumerate("wool brass knot fall sky left rail shade floor pad snap chip wire node hair float".split()):
    for a,p,h,v in score[name]:
        n=p.split(",")[0]
        m=12*(int(n[-1])+1)+["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"].index(n[:-1])
        print(part,a/96,h/96,v,m)
