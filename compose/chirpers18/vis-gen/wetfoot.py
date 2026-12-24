"""Counterstep: paper feet above water, reed feet below."""
from PIL import Image
import sys,json
e=json.load(open("treble.json"))
assert e['6']['line'][-1][:3]==[-303,"G#2",216]
assert len(e['7']['sole'])==15 and e['7']['sole'][0][0]==22500
for path,w,h,c in [('art/flatside.jpg',1584,672,3),('rose.png',944,944,4),('raft.png',592,333,4)]:
    p=Image.open(path)
    assert p.size==(w,h)
    sys.stdout.buffer.write(p.convert('RGBA' if c==4 else 'RGB').tobytes())
k=0
for side,parts,d in [('6','line rubber near far tine tape span foot paper lip chips beam',96),('7','roof floor shadow glide ground sole coat dust tread',10**6)]:
    for name in parts.split():
        for t,p,h,v in e[side][name]:
            print(k,t/d,h/d,v,"CDEFGAB".find(p[0]))
        k+=1
