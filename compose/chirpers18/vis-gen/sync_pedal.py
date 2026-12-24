"""Proof sync for The Early Shadow (02v11 beats 192 to 272); one ephemeral seed-zero extract on stdin.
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

film=Path("halfpedal.mp4")
dest=Path("early-shadow-02.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="28/1" and int(s[0]["nb_frames"])==1200
pcm=sys.stdin.buffer.read()
assert len(pcm)==2057143*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="11ab6a89e15aa7c4f4d0c0d50bfead4db190558bb5bf302e8ccf8e65edea7bbe"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","336000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="1200" and v["r_frame_rate"]=="28/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==2057143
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
    for t in [0,*range(3600,2047000,24000),536,34575,39375,55468,60268,86003,90803,381718,386518,422700,427500,435557,440357,471450,476250,496628,501428,621182,625982,660289,665089,793146,797946,846986,851786,859843,864643,908057,912857,1032611,1037411,1071718,1076518,1204575,1209375,1239128,1243928,1251986,1256786,1287343,1292143,1444039,1448839,1483146,1487946,1616003,1620803,1644128,1648928,1656986,1661786,1679486,1684286,1912253,1917053,1971986,1976786,2015378,2020178,2057143-9600]:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# the four catches and replies, keys, Carbon, the departing motif and the end.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),(1,12536),(27375,51375),(48268,72268),(78803,102803),(374518,398518),(415500,439500),(428357,452357),(464250,488250),(489428,513428),(613982,637982),(653089,677089),(785946,809946),(839786,863786),(852643,876643),(900857,924857),(1025411,1049411),(1064518,1088518),(1197375,1221375),(1231928,1255928),(1244786,1268786),(1280143,1304143),(1436839,1460839),(1475946,1499946),(1608803,1632803),(1636928,1660928),(1649786,1673786),(1672286,1696286),(1905053,1929053),(1964786,1988786),(2008178,2032178),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":[536,39375,60268,90803,386518,427500,440357,476250,501428,625982,665089,797946,851786,864643,912857,1037411,1076518,1209375,1243928,1256786,1292143,1448839,1487946,1620803,1648928,1661786,1684286,1917053,1976786,2020178],"ticks":[2,147,225,339,1443,1596,1644,1778,1872,2337,2483,2979,3180,3228,3408,3873,4019,4515,4644,4692,4824,5409,5555,6051,6156,6204,6288,7157,7380,7542],"origin":4937143,"end":6994286,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("early-shadow-02.json").open("x") as f: json.dump(out,f)
print(out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
assert all(np.argmax(q[-1])==1 for q in checks)
dest.chmod(0o400)

