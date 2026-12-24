"""Proof sync for The Ballroom (08v9 beats 128 to 240); one ephemeral seed-zero extract on stdin.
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

film=Path("quadrille.mp4")
dest=Path("ballroom-08.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="32/1" and int(s[0]["nb_frames"])==2240
pcm=sys.stdin.buffer.read()
assert len(pcm)==3360000*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="6acf0753266ece7f5a3431dd8ca1a648f43ea71dfa9d41e140f3376f6ef812f6"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","48000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="2240" and v["r_frame_rate"]=="32/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==3360000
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
    for t in [0,*range(3600,3349000,24000),125825,130625,130513,135313,153013,157813,175513,180313,191138,195938,633013,637813,636763,641563,671138,675938,1113013,1117813,1120513,1125313,1151138,1155938,1565513,1570313,1600513,1605313,1615513,1620313,1625513,1630313,2073013,2077813,2088013,2092813,2105513,2110313,2525513,2530313,2545513,2550313,2553013,2557813,2568013,2572813,2585513,2590313,3005825,3010625,3010513,3015313,3033013,3037813,3040513,3045313,1630312,2590312,3045312,3360000-9600]:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# the D3/D4/D5 hinges including exact half-sample ties (centre upward; also probe lower where plan rounds down) and at the end even if a short-window peak disagrees.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),(118625,142625),(123313,147313),(145813,169813),(168313,192313),(183938,207938),(625813,649813),(629563,653563),(663938,687938),(1105813,1129813),(1113313,1137313),(1143938,1167938),(1558313,1582313),(1593313,1617313),(1608313,1632313),(1618313,1642313),(2065813,2089813),(2080813,2104813),(2098313,2122313),(2518313,2542313),(2538313,2562313),(2545813,2569813),(2560813,2584813),(2578313,2602313),(2998625,3022625),(3003313,3027313),(3025813,3049813),(3033313,3057313),(1618312,1642312),(2578312,2602312),(3033312,3057312),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":[130625,135313,157813,180313,195938,637813,641563,675938,1117813,1125313,1155938,1570313,1605313,1620313,1630313,2077813,2092813,2110313,2530313,2550313,2557813,2572813,2590313,3010625,3015313,3037813,3045313],"ticks":[418,433,505,577,627,2041,2053,2163,3577,3601,3699,5025,5137,5185,5217,6649,6697,6753,8097,8161,8185,8233,8289,9634,9649,9721,9745],"origin":3840000,"end":7200000,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("ballroom-08.json").open("x") as f: json.dump(out,f)
print(out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
dest.chmod(0o400)

