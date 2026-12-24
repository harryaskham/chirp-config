"""Proof sync for The Night Post (06v9 beats 160 to 256); one ephemeral seed-zero extract on stdin.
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

film=Path("overnight.mp4")
dest=Path("night-post-06.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="31/1" and int(s[0]["nb_frames"])==1440
pcm=sys.stdin.buffer.read()
assert len(pcm)==2229677*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="d3c676da76af656a3acdb60aac9342a4985bbb586736b04e7aa5d930bf2f5986"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","1488000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="1440" and v["r_frame_rate"]=="31/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==2229677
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
    for t in [0,*range(3600,2215000,24000),855039,859839,878265,883065,889877,894677,947942,952742,1226652,1231452,1249877,1254677,1255684,1260484,1261490,1266290,1319555,1324355,1609636,1614436,1789877,1794677,1859555,1864355,2091813,2096613,2161490,2166290,2229677-9600]:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# both octave returns and the change of texture with Span and at the end even if a short-window peak disagrees.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),(847839,871839),(871065,895065),(882677,906677),(940742,964742),(1219452,1243452),(1242677,1266677),(1248484,1272484),(1254290,1278290),(1312355,1336355),(1602436,1626436),(1782677,1806677),(1852355,1876355),(2084613,2108613),(2154290,2178290),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":[859839,883065,894677,952742,1231452,1254677,1260484,1266290,1324355,1614436,1794677,1864355,2096613,2166290],"origin":3716129,"end":5945806,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("night-post-06.json").open("x") as f: json.dump(out,f)
print(out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
dest.chmod(0o400)

