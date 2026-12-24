"""Proof sync for The Catch (04v10 beats 336 to 560); one ephemeral seed-zero extract on stdin.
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

film=Path("circus.mp4")
dest=Path("the-catch-04.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="28/1" and int(s[0]["nb_frames"])==2240
pcm=sys.stdin.buffer.read()
assert len(pcm)==3840000*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="c477c2f17964a0adb5861f79d23dde0771eaa86c7584ee37cacd42d26b1c69df"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","336000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="2240" and v["r_frame_rate"]=="28/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==3840000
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
assert len(y)==len(ref)==3840000
assert float(v["duration"])==80 and float(probe(dest)[1]["duration"])==80

offsets=[]
for k in range(2):
    for t in [0,*range(3600,3830000,24000),235736,240536,510021,514821,784307,789107,1150021,1154821,1332879,1337679,1602879,1607679,1607164,1611964,1607343,1612143,1615914,1620714,1626807,1631607,1881450,1886250,1881629,1886429,1901093,1905893,1909664,1914464,2151450,2156250,2155736,2160536,2247164,2251964,2700021,2704821,2704307,2709107,3047164,3051964,3138593,3143393,3203950,3208750,3231629,3236429,3244486,3249286,3253057,3257857,3321450,3326250,3478236,3483036,3487164,3491964,3504307,3509107,3512879,3517679,3595736,3600536,3630200,3635000,3653057,3657857,3733057,3737857,3758771,3763571,3796629,3801429,3840000-9600]:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# the catches, both double releases, the final brush of light and the end.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),(228536,252536),(502821,526821),(777107,801107),(1142821,1166821),(1325679,1349679),(1595679,1619679),(1599964,1623964),(1600143,1624143),(1608714,1632714),(1619607,1643607),(1874250,1898250),(1874429,1898429),(1893893,1917893),(1902464,1926464),(2144250,2168250),(2148536,2172536),(2239964,2263964),(2692821,2716821),(2697107,2721107),(3039964,3063964),(3131393,3155393),(3196750,3220750),(3224429,3248429),(3237286,3261286),(3245857,3269857),(3314250,3338250),(3471036,3495036),(3479964,3503964),(3497107,3521107),(3505679,3529679),(3588536,3612536),(3623000,3647000),(3645857,3669857),(3725857,3749857),(3751571,3775571),(3789429,3813429),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":[240536,514821,789107,1154821,1337679,1607679,1611964,1612143,1620714,1631607,1886250,1886429,1905893,1914464,2156250,2160536,2251964,2704821,2709107,3051964,3143393,3208750,3236429,3249286,3257857,3326250,3483036,3491964,3509107,3517679,3600536,3635000,3657857,3737857,3763571,3801429],"ticks96":[1347,2883,4419,6467,7491,9003,9027,9028,9076,9137,10563,10564,10673,10721,12075,12099,12611,15147,15171,17091,17603,17969,18124,18196,18244,18627,19505,19555,19651,19699,20163,20356,20484,20932,21076,21288],"origin":5760000,"end":9600000,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("the-catch-04.json").open("x") as f: json.dump(out,f)
print(out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
assert all(np.argmax(r[-1])==1 for r in checks)
dest.chmod(0o400)

