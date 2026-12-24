"""Proof sync for Southern Deep (03v9 beats 140 to 230); one ephemeral seed-zero extract on stdin.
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

film=Path("onward.mp4")
dest=Path("southern-deep-03.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="24/1" and int(s[0]["nb_frames"])==1296
pcm=sys.stdin.buffer.read()
assert len(pcm)==2592000*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="2fadc37c498dbb0eecb1ac85bfc9e595e207540616c41fd83574f9ff31b8e5a0"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","336000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="1296" and v["r_frame_rate"]=="24/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==2592000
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
    for t in [0,*range(3600,2578000,24000),870096,874896,879696,942888,947688,952488,1158096,1162896,1167696,1230888,1235688,1240488,1430904,1435704,1440504,1632432,1637232,1642032,1878672,1883472,1888272,2208432,2213232,2218032,2454672,2459472,2464272,2527824,2532624,2537424,2592000-9600]:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# two B3 pairs, Wheel, Vapour and Rail and at the end even if a short-window peak disagrees.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),(867696,891696),(940488,964488),(1155696,1179696),(1228488,1252488),(1428504,1452504),(1630032,1654032),(1876272,1900272),(2206032,2230032),(2452272,2476272),(2525424,2549424),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":[879696,952488,1167696,1240488,1440504,1642032,1888272,2218032,2464272,2537424],"origin":4032000,"end":6624000,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("southern-deep-03.json").open("x") as f: json.dump(out,f)
print(out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
dest.chmod(0o400)

