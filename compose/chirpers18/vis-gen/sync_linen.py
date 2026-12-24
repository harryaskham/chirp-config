"""Proof sync for The Wash Line (09v10d1 beats 192 to 352); one ephemeral seed-zero extract on stdin.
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

film=Path("highwire.mp4")
dest=Path("wash-line-09.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="59/2" and int(s[0]["nb_frames"])==2400
pcm=sys.stdin.buffer.read()
assert len(pcm)==3905084*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="71180c7194f83afa82014eefc3f547a2958d9c8e4a2ef746e77d9d887a5302ae"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","2832000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="2400" and v["r_frame_rate"]=="59/2"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==3905084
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
assert len(ref)==3905084 and 0<=len(y)-len(ref)<1024
assert abs(float(v["duration"])-4800/59)<1e-6 and abs(float(probe(dest)[1]["duration"])-3905084/48000)<1e-6

# Score in 10^8 ticks per beat; always round the absolute time first.
ticks=[12000000,307000000,329000000,372090000,413500000,482000000,513500000,531000000,555250000,812000000,930500000,1032000000,1054000000,1282250000,1612000000,1972090000,2412000000,2642000000,4012000000,4232000000,4299250000,4857000000,4956250000,5032000000,5063500000,5238500000,5331000000,5388250000,6232000000,7763870000,8405250000,8480250000,8602250000,8680750000,10005250000,10080250000,10202250000,10277250000,10454750000,10529750000,10882250000,11212000000,11605250000,11680250000,11802250000,11877250000,12012000000,12054750000,12057000000,12129750000,12210000000,12254000000,12306500000,12381500000,12482250000,13205250000,13280250000,13402250000,13477250000,13612000000,13617500000,13654750000,13657000000,13729750000,13730500000,13854000000,13906500000,13907000000,13981500000,14082250000,14131750000,14206750000,14412000000,14805250000,14882250000,14883750000,15002250000,15144500000,15212000000,15217500000,15254750000,15366750000,15454000000,15506500000,15628250000,15682250000]
events=[round((19200000000+t)*2880000/11800000000)-4686102 for t in ticks]
assert set([80298,100922,117640,125329,129600,135518,227105,251878,1185437,1209661,1235837,1278549,1301125,1521030,3351173,3394251,3449105,3467410])<=set(events)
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
# the five-part D, both string exchanges, the glass and its reversals.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),*((max(1,e-12000),min(len(ref)-1,e+12000)) for e in events),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print("fixed support, L R joint",set(int(np.argmax(r[-1]))-1 for r in checks))
out={"fixed":checks,"events":events,"ticks":ticks,"windows":windows,"origin":4686102,"end":8591186,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("wash-line-09.json").open("x") as f: json.dump(out,f)
print(len(checks),out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
assert all(np.argmax(r[-1])==1 for r in checks)
dest.chmod(0o400)

