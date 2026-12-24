"""Proof sync for The Silvering (09v9 beats 272 to 368); one ephemeral seed-zero extract on stdin.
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

film=Path("meniscus.mp4")
dest=Path("silvering-09.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="59/2" and int(s[0]["nb_frames"])==1440
pcm=sys.stdin.buffer.read()
assert len(pcm)==2343051*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="9b190cf1d34f9bdb0db670130e215831d38b27196e7cecbaf7912841f2db3ecb"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","2832000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="1440" and v["r_frame_rate"]=="59/2"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==2343051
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
    for t in [0,*range(3600,2331000,24000),112414,117214,161349,166149,502922,507722,551003,555803,612631,617431,893431,898231,941512,946312,1003139,1007939,1064583,1069383,1283939,1288739,1332020,1336820,1393648,1398448,1455092,1459892,1510068,1514868,1675302,1680102,1738942,1743742,1793187,1797987,1857010,1861810,1998570,2003370,2065322,2070122,2102237,2107037,2169051,2173851,2249044,2253844,2343051-9600]:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# 14 forward, 4 reverse transfers and the high reply, and at the end.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),(105214,129214),(154149,178149),(495722,519722),(543803,567803),(605431,629431),(886231,910231),(934312,958312),(995939,1019939),(1057383,1081383),(1276739,1300739),(1324820,1348820),(1386448,1410448),(1447892,1471892),(1502868,1526868),(1668102,1692102),(1731742,1755742),(1785987,1809987),(1849810,1873810),(1991370,2015370),(2058122,2082122),(2095037,2119037),(2161851,2185851),(2241844,2265844),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":[117214,166149,507722,555803,617431,898231,946312,1007939,1069383,1288739,1336820,1398448,1459892,1514868,1680102,1743742,1797987,1861810,2003370,2070122,2107037,2173851,2253844],"ticks":[480250000,680750000,2080250000,2277250000,2529750000,3680250000,3877250000,4129750000,4381500000,5280250000,5477250000,5729750000,5981500000,6206750000,6883750000,7144500000,7366750000,7628250000,8208250000,8481750000,8633000000,8906750000,9234500000],"origin":6638644,"end":8981695,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("silvering-09.json").open("x") as f: json.dump(out,f)
print(out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
dest.chmod(0o400)

