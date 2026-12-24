"""Proof sync for The Third Hand (07v10d1 beats 224 to 352); one ephemeral seed-zero extract on stdin.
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

film=Path("voluntary.mp4")
dest=Path("third-hand-07.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="34/1" and int(s[0]["nb_frames"])==1920
pcm=sys.stdin.buffer.read()
assert len(pcm)==2710589*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="fe2de1ca29fcdffc50746d01d2c3f3595c3721d9449b1024d6c44ed1a7177b98"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","816000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="1920" and v["r_frame_rate"]=="34/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==2710589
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
assert len(ref)==2710589 and 0<=len(y)-len(ref)<1024
assert abs(float(v["duration"])-1920/34)<1e-6 and abs(float(probe(dest)[1]["duration"])-2710589/48000)<1e-6

ticks=[156500000,205982500,607250000,682250000,706500000,757250000,825750000,1006385000,1652250000,1906500000,1953750000,2130750000,2280750000,2456500000,2580750000,2606500000,3406495000,3553750000,3807250000,3857250000,3932250000,3965750000,4003750000,4055250000,4061750000,4152250000,4452250000,4803750000,4830750000,4956500000,5080750000,5330750000,5480750000,5556500000,5780750000,6403750000,6957250000,7006960000,7406385000,7756500000,7805120000,8157250000,8206750000,8530750000,8607250000,8680750000,8980750000,9252250000,9603750000,9686750000,9753750000,9756500000,9806385000,9957250000,10056500000,10107250000,10130750000,10182250000,10205120000,10265750000,10280750000,10324000000,10499000000,10580750000,10774000000,10852250000,10853750000,10936750000,10953750000,10983500000,11152250000,11156500000,11224000000,11257250000,11299000000,11455250000,11553750000,11557250000,11574000000,11706500000,12024000000,12152250000,12357500000,12453750000,12455750000,12553250000,12723750000]
events=[round((22400000000+t)*36/170000)-4743529 for t in ticks]
assert {160359,832712,2156242,2161085,2065500,2066083}<=set(events)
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
# three Tread -> Shadow transfers, C5 fork, Shadow -> Latch, and the dial.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),*((max(1,e-12000),min(len(ref)-1,e+12000)) for e in events),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":events,"ticks":ticks,"windows":windows,"origin":4743529,"end":7454118,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("third-hand-07.json").open("x") as f: json.dump(out,f)
print(len(checks),out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
assert all(np.argmax(r[-1])==1 for r in checks)
dest.chmod(0o400)

