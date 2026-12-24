"""Proof sync for The Tide Watch (04v9 beats 416 to 544); one ephemeral seed-zero extract on stdin.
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

film=Path("hours.mp4")
dest=Path("tide-watch-04.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="28/1" and int(s[0]["nb_frames"])==1280
pcm=sys.stdin.buffer.read()
assert len(pcm)==2194285*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="d4373fb464b3a87655d9a4833e195ed73ede090f0211738fa21194d92eae0ff0"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","336000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="1280" and v["r_frame_rate"]=="28/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==2194285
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
    for t in [0,*range(3600,2181000,24000),117878,122678,125200,130000,940735,945535,951450,956250,961092,965892,969664,974464,1033057,1037857,1042700,1047500,1054307,1059107,1770021,1774821,1819664,1824464,1860200,1865000,1873057,1877857,1881628,1886428,2042878,2047678,2089664,2094464,2115735,2120535,2132878,2137678,2141450,2146250,2194285-9600]:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# both E5 transfers and the two final high and low quartets and at the end even if a short-window peak disagrees.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),(110678,134678),(118000,142000),(933535,957535),(944250,968250),(953892,977892),(962464,986464),(1025857,1049857),(1035500,1059500),(1047107,1071107),(1762821,1786821),(1812464,1836464),(1853000,1877000),(1865857,1889857),(1874428,1898428),(2035678,2059678),(2082464,2106464),(2108535,2132535),(2125678,2149678),(2134250,2158250),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":[122678,130000,945535,956250,965892,974464,1037857,1047500,1059107,1774821,1824464,1865000,1877857,1886428,2047678,2094464,2120535,2137678,2146250],"origin":7131429,"end":9325714,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("tide-watch-04.json").open("x") as f: json.dump(out,f)
print(out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
dest.chmod(0o400)

