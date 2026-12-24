"""Under the Flyover, Knock Twice (07v9, beats 144..336).
The stop, the knocker and the return are actions, not quantized edits."""
from PIL import Image
import sys
import json

with open("sluice.json") as f:
    score=json.load(f)
def check(a,b,n,at):
    assert any(t+h==at and p==n for t,p,h,v in score[a])
    assert any(t==at and p==n for t,p,h,v in score[b])
for t,h in zip([60725,380725,860725,1180725],[6,4,3,2],strict=True):
    check('latch','tread','C4',t*10000+h*25000000)
for n,t in [('Db4',15006960000),('C4',16206750000),('C4',18205120000)]:
    check('tread','latch',n,t)
check('latch','roof','C4',16255250000)
check('keel','latch','Ab3',17806385000)
assert sum(map(len,score.values()))==530
for name,w,h in [('art/almanac',1376,768),('heartwood',848,848),('diapason',480,960),('fen',1216,684),('primaries',1024,576),('gatehouse',1152,648),('seal',544,306),('autumn',720,405)]:
    im=Image.open(name+'.png')
    assert im.size==(w,h)
    sys.stdout.buffer.write(im.convert('RGB' if name.startswith('art/') else 'RGBA').tobytes())
for part,name in enumerate("latch roof floor shadow glide keel hang ground pedal sole coat dust tread".split()):
    for a,p,h,v in score[name]:
        m=12*(int(p[-1])+1)+["C","Db","D","Eb","E","F","Gb","G","Ab","A","Bb","B"].index(p[:-1])
        print(part,a/1e8,h/1e8,v,m)
