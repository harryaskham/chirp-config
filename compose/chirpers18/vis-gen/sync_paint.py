"""Proof sync for The Horse Painter (05v10 beats 192 to 312); one ephemeral seed-zero extract on stdin.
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

film=Path("brushstroke.mp4")
dest=Path("horse-painter-05.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="33/1" and int(s[0]["nb_frames"])==1800
pcm=sys.stdin.buffer.read()
assert len(pcm)==2618182*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="403e20f27104997bf6198f842d7dde19cc97a60104c0e8bb216e0f3f55616691"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","528000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="1800" and v["r_frame_rate"]=="33/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==2618182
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
assert len(ref)==2618182 and 0<=len(y)-len(ref)<1024
assert abs(float(v["duration"])-1800/33)<1e-6 and abs(float(probe(dest)[1]["duration"])-2618182/48000)<1e-6

offsets=[]
for k in range(2):
    for t in [0,*range(3600,2608000,24000),51054,55854,66873,71673,102054,106854,156600,161400,181964,186764,196800,201600,222054,226854,251836,256636,276600,281400,306382,311182,355636,360436,415964,420764,504327,509127,662018,666818,667691,672491,688691,693491,717218,722018,753109,757909,938564,943364,981273,986073,1009854,1014654,1042636,1047436,1368436,1373236,1496345,1501145,1562345,1567145,1647654,1652454,1758164,1762964,1789364,1794164,1953545,1958345,2001873,2006673,2030454,2035254,2091327,2096127,2161418,2166218,2176745,2181545,2197473,2202273,2226273,2231073,2500418,2505218,2543618,2548418,2576345,2581145,2618182-9600]:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# the strokes, tow line, both C5 notes, return to the paint box and the end.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),(43854,67854),(59673,83673),(94854,118854),(149400,173400),(174764,198764),(189600,213600),(214854,238854),(244636,268636),(269400,293400),(299182,323182),(348436,372436),(408764,432764),(497127,521127),(654818,678818),(660491,684491),(681491,705491),(710018,734018),(745909,769909),(931364,955364),(974073,998073),(1002654,1026654),(1035436,1059436),(1361236,1385236),(1489145,1513145),(1555145,1579145),(1640454,1664454),(1750964,1774964),(1782164,1806164),(1946345,1970345),(1994673,2018673),(2023254,2047254),(2084127,2108127),(2154218,2178218),(2169545,2193545),(2190273,2214273),(2219073,2243073),(2493218,2517218),(2536418,2560418),(2569145,2593145),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":[55854,71673,106854,161400,186764,201600,226854,256636,281400,311182,360436,420764,509127,666818,672491,693491,722018,757909,943364,986073,1014654,1047436,1373236,1501145,1567145,1652454,1762964,1794164,1958345,2006673,2035254,2096127,2166218,2181545,2202273,2231073,2505218,2548418,2581145],"beats":[2.56,3.285,4.8975,7.3975,8.56,9.24,10.3975,11.7625,12.8975,14.2625,16.52,19.285,23.335,30.5625,30.8225,31.785,33.0925,34.7375,43.2375,45.195,46.505,48.0075,62.94,68.8025,71.8275,75.7375,80.8025,82.2325,89.7575,91.9725,93.2825,96.0725,99.285,99.9875,100.9375,102.2575,114.8225,116.8025,118.3025],"origin":4189091,"end":6807273,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("horse-painter-05.json").open("x") as f: json.dump(out,f)
print(out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
assert all(np.argmax(r[-1])==1 for r in checks)
dest.chmod(0o400)

