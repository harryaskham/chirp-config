"""Proof sync for The Projectionist (10v10d2 beats 240 to 384, before 26178 silent pad frames); one ephemeral seed-zero extract on stdin.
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

film=Path("upperdeck.mp4")
dest=Path("projectionist-10.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="27/1" and int(s[0]["nb_frames"])==2160
pcm=sys.stdin.buffer.read()
assert len(pcm)==3840000*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="cce49756008ca8ede1ee4fdad39dfe6fad01145a0e2863c825cd8ef2dbadd35e"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","1296000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="2160" and v["r_frame_rate"]=="27/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==3840000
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
assert len(ref)==3840000 and 0<=len(y)-len(ref)<1024
assert abs(float(v["duration"])-80)<1e-6 and abs(float(probe(dest)[1]["duration"])-3840000/48000)<1e-6

# Always round absolute sample boundaries first.
ticks=[1,2,146,289,290,331,433,434,589,673,674,798,867,1297,1320,1441,1536,1759,1827,1892,1971,1973,2209,2211,2401,2569,3072,3295,3363,3428,3507,3509,3745,3747,4447,4591,4608,4831,4899,4964,5043,5045,5281,5283,5473,5641,6144,6367,6435,6500,6579,6581,6817,6819,7441,7537,7826,7876,7904,7954,8258,8372,8498,8582,9314,9362,9404,9440,9464,9482,9602,9666,9746,9836,9986,10070,10081,10249,10802,10898,10932,10952,10976,11010,11090,11154,11234,11331,11474,11558,12050,12051,12194,12195,12434,12460,12512,12538,12579,12961,13058,13059,13060,13105,13298,13394,13441,13472,13616,13681]
events=[round((23040+t)*2880000/10368)-6400000 for t in ticks]
assert set([3640278,3693889,3720556,3733611,3742222,3782222,3800278])<=set(events)
windows=sorted(set([0,len(ref)-9600,*range(3600,len(ref)-9600,24000),*(max(0,min(e-d,len(ref)-9600)) for e in events for d in (0,4800))]))
offsets=[]
for k in range(2):
    for t in windows:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# the repeated D/B handoffs, C and B shutter actions, E and A.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),*((max(1,e-12000),min(len(ref)-1,e+12000)) for e in events),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print("fixed support, L R joint",set(int(np.argmax(r[-1]))-1 for r in checks))
out={"fixed":checks,"events":events,"ticks":ticks,"windows":windows,"origin":6400000,"end":10240000,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("projectionist-10.json").open("x") as f: json.dump(out,f)
print(len(checks),out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
assert all(np.argmax(r[-1])==1 for r in checks)
dest.chmod(0o400)

