"""Proof sync for The Penny Divers (08v10d2 beats 192 to 320); one ephemeral seed-zero extract on stdin.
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

film=Path("springtide.mp4")
dest=Path("penny-divers-08.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="32/1" and int(s[0]["nb_frames"])==2560
pcm=sys.stdin.buffer.read()
assert len(pcm)==3840000*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="796f836a7818256cb7883f0a338bbf72a857d81c45da06bf3b506cf3177ffdc9"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","816000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="2560" and v["r_frame_rate"]=="32/1"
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
assert abs(float(v["duration"])-2560/32)<1e-6 and abs(float(probe(dest)[1]["duration"])-3840000/48000)<1e-6

# 96 ticks per beat. Probe both sample neighbours of every half-sample,
# including the nominally simultaneous Wire and Node attacks.
ticks=[31,98,127,214,243,272,505,529,553,609,620,788,945,956,1232,1280,1567,1634,1663,1750,1779,1808,1953,2017,2065,2145,2228,2305,2396,2768,3286,3315,3577,3601,3692,3836,4639,4735,4822,4851,4880,4904,5113,5217,5228,5300,5553,6175,6271,6358,6387,6416,6649,6697,6753,6764,6908,6913,7052,7904,7923,8355,8372,8383,8671,9450,9459,9836,9891,9919,10995,10996,11906,11907,11955,12194]
events=sorted({(625*t+k)//2 for t in ticks for k in [0,1]})
assert {1525000,1532500,2005000,1597812,1597813,1630312,1630313,1633750}<=set(events)
for i,gap in enumerate([29,29,29,29,29,19,9,-1]):
    assert {1536*i+243-gap,1536*i+243}<=set(ticks)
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
# all eight takeoff pairs, F5 and D exchanges and both final G3s.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),*((max(1,e-12000),min(len(ref)-1,e+12000)) for e in events),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print("fixed support, L R joint",set(int(np.argmax(r[-1]))-1 for r in checks))
out={"fixed":checks,"events":events,"ticks":ticks,"windows":windows,"origin":5760000,"end":9600000,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("penny-divers-08.json").open("x") as f: json.dump(out,f)
print(len(checks),out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
assert all(np.argmax(r[-1])==1 for r in checks)
dest.chmod(0o400)

