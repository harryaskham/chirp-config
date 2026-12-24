"""The Locksmith. Pin the handoff and two clocks in integer ticks."""
from PIL import Image
import sys,json
e=json.load(open('ratchet.json'))
assert e["4"]["round"][-1][:3]==[-786,"C4",288]
assert e["5"]["kite"][0][:3]==[72500,"C4",2500000]
for path,w,h,c in [('pipes',864,486,3),('duet',1152,648,4),('art/arches',1584,672,3),('fisher',1280,720,4),('coverts',1280,720,4),('garden',1536,576,4)]:
    p=Image.open(path+'.png')
    assert p.size==(w,h)
    sys.stdout.buffer.write(p.convert('RGBA' if c==4 else 'RGB').tobytes())
k=0
for side,parts,d in [('4','glass film haze mist water thumb kick skin fold silk round rim catch',96),('5','post kite rope bank reed wake foot stone leather sleeve chain',10**6)]:
    for name in parts.split():
        for t,p,h,v in e[side][name]:
            print(k,t/d,h/d,v,"CDEFGAB".find(p[0]))
        k+=1
