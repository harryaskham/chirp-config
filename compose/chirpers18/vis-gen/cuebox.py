"""Two conductors, 02v10. All timings in beats relative to beat 56."""
from PIL import Image
import sys,json
j=json.load(open("fares.json"))
assert [p[0] for p in j['draught'] if p[1] in ('A4','B4')]==[900,2508,3996,5364]
for path,w,h,c in [('carriage.png',1376,774,4),('cast.png',1152,1152,4),('art/parade.jpg',1584,672,3),('toy.png',704,396,4)]:
    p=Image.open(path)
    assert p.size==(w,h),p.size
    sys.stdout.buffer.write(p.convert('RGBA' if c==4 else 'RGB').tobytes())
for i,name in enumerate('felt left chord current air intake ring step wood hush fine key after draught film stub carbon ride held'.split()):
    for t,p,h,v in j[name]:
        root=p.split(',')[0]
        key=12*int(root[-1])+[0,2,4,5,7,9,11]['CDEFGAB'.index(root[0])]+('#' in root)
        print(i,t/96,h/96,v,key)
