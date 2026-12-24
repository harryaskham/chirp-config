"""Proof sync for The Four Locks (07v9 beats 144 to 336); one ephemeral seed-zero extract on stdin.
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

film=Path("lockflight.mp4")
dest=Path("four-locks-07.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="34/1" and int(s[0]["nb_frames"])==2880
pcm=sys.stdin.buffer.read()
assert len(pcm)==4065882*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="6f9f78b2b3bacbf2d76985365ac8693ed88c8d0b3d13b4d741d06278c60e0d8f"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","816000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="2880" and v["r_frame_rate"]=="34/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==4065882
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
    for t in [0,*range(3600,4050000,24000),123794,128594,155559,160359,666335,671135,801441,806241,822617,827417,1732937,1737737,1817912,1822712,1833794,1838594,1902434,1907234,2410693,2415493,2495559,2500359,2506147,2510947,3173144,3177944,3257728,3262528,3342166,3346966,3416735,3421535,3427217,3432017,3437488,3442288,3765964,3770764,3829676,3834476,3850402,3855202,4065882-9600]:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# all four valves, both C4 returns and the three-way transfer and at the end even if a short-window peak disagrees.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),(116594,140594),(148359,172359),(659135,683135),(794241,818241),(815417,839417),(1725737,1749737),(1810712,1834712),(1826594,1850594),(1895234,1919234),(2403493,2427493),(2488359,2512359),(2498947,2522947),(3165944,3189944),(3250528,3274528),(3334966,3358966),(3409535,3433535),(3420017,3444017),(3430288,3454288),(3758764,3782764),(3822476,3846476),(3843202,3867202),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":[128594,160359,671135,806241,827417,1737737,1822712,1838594,1907234,2415493,2500359,2510947,3177944,3262528,3346966,3421535,3432017,3442288,3770764,3834476,3855202],"origin":3049412,"end":7115294,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("four-locks-07.json").open("x") as f: json.dump(out,f)
print(out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
dest.chmod(0o400)

