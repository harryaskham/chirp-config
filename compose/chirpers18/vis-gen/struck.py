"""The Penny Moon. The loose Eb / D# hinge is a mechanical match cut."""
from PIL import Image
import sys,json
e=json.load(open("silver.json"))
assert e['7']['floor'][-1][1]=='Eb3'
assert e['8']['wool'][0][:2]==[0,"D#4"]
assert e['8']['rail'][0][:2]==[1,"D#3,D#4"]
for path,w,h,c in [('passage.png',1152,648,3),('brasswork.png',1344,756,3),('farthing.png',864,864,4),('art/midnight.jpg',1584,672,3)]:
    p=Image.open(path)
    assert p.size==(w,h)
    sys.stdout.buffer.write(p.convert('RGBA' if c==4 else 'RGB').tobytes())
k=0
for side,parts,d in [('7','roof floor shadow keel hang ground pedal sole coat dust tread',10**6),('8','wool brass knot fall left rail floor pad snap chip float',96)]:
    for name in parts.split():
        for t,p,h,v in e[side][name]:
            print(k,t/d,h/d,v,"CDEFGAB".find(p[0]))
        k+=1
