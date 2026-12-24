"""Left A2 into Breath A2, score clocks meet after 24 beats of 02."""
from PIL import Image
import json,sys
e=json.load(open("submerge.json"))
assert e["2"]["left"][-1][:3]==[-766,"A2",648]
assert e["3"]["breath"][0][:3]==[350000,"A2",17000000]
for path,w,h,m in [('ward.png',1408,792,'RGB'),('lookout.png',1152,648,'RGBA'),('art/deepstreet.jpg',1584,672,'RGB')]:
    a=Image.open(path)
    assert a.size==(w,h)
    sys.stdout.buffer.write(a.convert(m).tobytes())
k=0
for side,order,d in [('2','felt left chord current air intake ring key ride held',96),('3','breath pane velour axle cord wheel drops',10**7)]:
    for name in order.split():
        for t,p,h,v in e[side][name]:
            print(k,t/d,h/d,v,ord(p[0]))
        k+=1
