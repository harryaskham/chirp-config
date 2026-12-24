"""Two independent clocks, joined without pad or overlap at frame 420."""
import json,sys
from PIL import Image
e=json.load(open("echoes.json"))
assert e["1"]["wrist"][-1]==[-4462500000,'E5',1475000000,e["1"]["wrist"][-1][3]]
assert e["2"]["felt"][0][:3]==[0,"E5",132]
for name,w,h in [('cup',1024,576),('bay',1024,576),('toll',1536,864),('piston',1536,864),('toy',704,396),('art/lights',1376,768)]:
    a=Image.open(name+('.jpg' if name.startswith('art/') else '.png'))
    assert a.size==(w,h)
    sys.stdout.buffer.write(a.convert("RGBA" if name in ('toll','piston','toy') else "RGB").tobytes())
k=0
for side,parts,d in [('1','wrist light intake bloom iris long valve under sand',10**9),('2','felt left current air intake key',96)]:
    for part in parts.split():
        for t,p,h,v in e[side][part]:
            print(k,t/d,h/d,v,ord(p[0]))
        k+=1
