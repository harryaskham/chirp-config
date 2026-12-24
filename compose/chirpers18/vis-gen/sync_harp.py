"""Proof sync for The Harpist (05v9 beats 96 to 228); one ephemeral seed-zero extract on stdin.
Preserve the picture packet stream. No temporary audio file. Machine private.
"""
import subprocess as sp
import os
import sys
import hashlib
import json
from pathlib import Path
import numpy as np

os.umask(0o077)
def run(*a,**kw):
    return sp.check_output(a,**kw)

def probe(f):
    return json.loads(run("ffprobe","-v","error","-show_streams","-of","json",str(f)))["streams"]

film=Path("recital.mp4")
dest=Path("harpist-05.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="33/1" and int(s[0]["nb_frames"])==1980
pcm=sys.stdin.buffer.read()
assert len(pcm)==2880000*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="cd1780f2e37a72709682c4bba0ae15caa1975db6c3d294d8c2eafa422be0b564"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","528000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="1980" and v["r_frame_rate"]=="33/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==2880000
assert int(v["start_pts"])==int(a["start_pts"])==0
pkt=json.loads(run("ffprobe","-v","error","-show_packets","-of","json","-read_intervals","%+#8","-select_streams","a:0",str(dest)))["packets"][0]
assert -pkt["pts"]==pkt["side_data_list"][0]["skip_samples"]==1024
def avc(movie):
    return run("ffmpeg","-nostdin","-v","error","-threads","1","-i",str(movie),"-map","0:v:0","-f","hash","-c","copy","-").decode().strip()

assert avc(film)==avc(dest)
decoded=run("ffmpeg","-nostdin","-v","error","-xerror","-threads","1","-i",str(dest),"-vn","-f","s16le","-")
toarray=lambda x: np.frombuffer(x,"<i2").reshape(-1,2).astype("f")
ref=toarray(pcm)
y=toarray(decoded)
assert 0<=len(y)-len(ref)<1024

offsets=[]
for k in range(2):
    for t in [0,*range(3600,2865000,24000),312873,317673,366764,371564,377182,381982,1229237,1234037,1398328,1403128,1446764,1451564,1462910,1467710,1491055,1495855,1752873,1757673,1855964,1860764,2014691,2019491,2112928,2117728,2374746,2379546,2636564,2641364,2762237,2767037,2767473,2772273,2783237,2788037,2847655,2852455,2880000-9600]:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# both D4 transfers, all Pawls and the final held flute and at the end even if a short-window peak disagrees.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),(305673,329673),(359564,383564),(369982,393982),(1222037,1246037),(1391128,1415128),(1439564,1463564),(1455710,1479710),(1483855,1507855),(1745673,1769673),(1848764,1872764),(2007491,2031491),(2105728,2129728),(2367546,2391546),(2629364,2653364),(2755037,2779037),(2760273,2784273),(2776037,2800037),(2840455,2864455),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":[317673,371564,381982,1234037,1403128,1451564,1467710,1495855,1757673,1860764,2019491,2117728,2379546,2641364,2767037,2772273,2788037,2852455],"origin":2094545,"end":4974545,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("harpist-05.json").open("x") as f: json.dump(out,f)
print(out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
dest.chmod(0o400)

