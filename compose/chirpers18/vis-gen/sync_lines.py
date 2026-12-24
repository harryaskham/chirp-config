"""Proof sync for Inside Lane (01v12d2 all 400 beats, seed zero, no padding); one ephemeral seed-zero extract on stdin.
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

film=Path("firstlight.mp4")
dest=Path("inside-lane-01-v12.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="24/1" and int(s[0]["nb_frames"])==4500
with film.open("rb") as f:assert hashlib.file_digest(f,"sha256").hexdigest()=="46bd483d7a101b549e827c6c585d0d6d0d0ea22c1073a32358e1767613fda42b"
pcm=sys.stdin.buffer.read()
assert len(pcm)==9000000*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="299df9b8f468a5e5f66c4923e9f81e4e32150dc8625a28275e28736ea12cec1f"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","48000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="4500" and v["r_frame_rate"]=="24/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==9000000
assert int(v["start_pts"])==int(a["start_pts"])==0
pkt=json.loads(run("ffprobe","-v","error","-show_packets","-of","json","-read_intervals","%+#8","-select_streams","a:0",str(dest)))["packets"][0]
assert -pkt["pts"]==pkt["side_data_list"][0]["skip_samples"]==1024
def avc(movie):
    return run("ffmpeg","-nostdin","-v","error","-threads","1","-i",str(movie),"-map","0:v:0","-f","hash","-c","copy","-").decode().strip()

assert avc(film)==avc(dest)
packets=json.loads(run("ffprobe","-v","error","-show_packets","-select_streams","a:0","-show_entries","packet=pts,duration","-of","json",str(dest)))["packets"]
assert packets[-1]["pts"]+packets[-1]["duration"]==9000000
assert all(q["pts"]==(i-1)*1024 for i,q in enumerate(packets))
print("AAC",len(packets),packets[-1])
decoded=run("ffmpeg","-nostdin","-v","error","-xerror","-threads","1","-i",str(dest),"-vn","-f","s16le","-")
toarray=lambda x: np.frombuffer(x,"<i2").reshape(-1,2).astype("f")
ref=toarray(pcm)
y=toarray(decoded)
assert len(ref)==9000000 and 0<=len(y)-len(ref)<1024
assert abs(float(v["duration"])-187.5)<1e-6 and abs(float(probe(dest)[1]["duration"])-9000000/48000)<1e-6

# Always round absolute sample boundaries first.
ticks=[151000000,953000000,1029375000,1723500000,1750250000,1830125000,2753000000,3541250000,3966250000,4001000000,4153000000,4229375000,4353750000,4950250000,5753750000,5829375000,7201000000,7353000000,7429375000,7541250000,7553750000,7966250000,8953750000,9029375000,9153000000,9600000000,9723500000,10553000000,10629375000,11350250000,12153750000,12229375000,12802250000,12923500000,13753000000,13829375000,14550250000,15201000000,15353750000,15429375000,15553000000,16101000000,16151000000,16267625000,16351000000,16426000000,16953000000,17141250000,17566250000,17676000000,17787750000,17867625000,17950250000,18025250000,18553750000,18741250000,19166250000,19200000000,20001000000,20153000000,20229375000,20341250000,20353750000,20693750000,20766250000,20923500000,20950250000,21030125000,21141250000,21566250000,21753750000,21829375000,23353000000,23429375000,24801000000,24953750000,25029375000,25153000000,25493750000,25602250000,26389250000,26553000000,26629375000,27201000000,27387750000,27403000000,27467625000,27550250000,27700250000,28136000000,28153750000,28341250000,28353000000,28503000000,28936000000,28941250000,28951000000,29301000000,29736000000,29753000000,30103750000,30725125000,30900250000,31336000000,31703000000,33750250000,34119500000,34322750000,34394250000,34553750000,34629375000,34741250000,35202250000,35277250000,35341250000,36950250000,37753750000,37829375000,38551000000,40000000000]
events=[(t*22500+50000000)//100000000 for t in ticks]
assert {2160000,4320000,9000000,*[4320000+i for i in (1842244,1845675,1860216,1878806,1912556,3600506,3617381)]}<=set(events)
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
# every written shared-pitch handoff, each of Thread’s held notes, and the seams.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),*((max(1,e-12000),min(len(ref)-1,e+12000)) for e in events),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        def cross(i):
            rv=rr=vv=0.
            for a0 in range(start,end,131072):
                a1=min(end,a0+131072)
                r=ref[a0:a1,k].astype(float).ravel()
                v=y[a0+i:a1+i,k].astype(float).ravel()
                rv+=r@v
                rr+=r@r
                vv+=v@v
            return float(rv/np.sqrt(rr*vv))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print("fixed support, L R joint",set(int(np.argmax(r[-1]))-1 for r in checks))
out={"fixed":checks,"events":events,"ticks":ticks,"windows":windows,"origin":0,"end":9000000,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("inside-lane-01-v12.json").open("x") as f: json.dump(out,f)
print(len(checks),out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
assert all(np.argmax(r[-1])==1 for r in checks)
dest.chmod(0o400)

