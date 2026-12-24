"""Proof sync for The Glassblower (01v11 beats 96 to 192); one ephemeral seed-zero extract on stdin.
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

film=Path("fireside.mp4")
dest=Path("glassblower-01.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="24/1" and int(s[0]["nb_frames"])==1080
pcm=sys.stdin.buffer.read()
assert len(pcm)==2160000*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="84f1f76435fb961a14fef3b1603da47fa6972d9f9cf96aa92be36d39f6385032"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","432000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="1080" and v["r_frame_rate"]=="24/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==2160000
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
    for t in [0,*range(3600,2150000,24000),196125,200925,221438,226238,400875,405675,556294,561094,677625,682425,700350,705150,715706,720506,744394,749194,760538,765338,801600,806400,857850,862650,941438,946238,1120875,1125675,1301269,1306069,1311579,1316379,1321125,1325925,1420350,1425150,1486978,1491778,1495416,1500216,1503853,1508653,1520869,1525669,1691981,1696781,1780350,1785150,1846978,1851778,1855416,1860216,1863853,1868653,1880869,1885669,2051981,2056781,2144288,2149088,2160000-9600]:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# A and B transfers, the last two rising notes and the end.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),(188925,212925),(214238,238238),(393675,417675),(549094,573094),(670425,694425),(693150,717150),(708506,732506),(737194,761194),(753338,777338),(794400,818400),(850650,874650),(934238,958238),(1113675,1137675),(1294069,1318069),(1304379,1328379),(1313925,1337925),(1413150,1437150),(1479778,1503778),(1488216,1512216),(1496653,1520653),(1513669,1537669),(1684781,1708781),(1773150,1797150),(1839778,1863778),(1848216,1872216),(1856653,1880653),(1873669,1897669),(2044781,2068781),(2137088,2159999),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":[200925,226238,405675,561094,682425,705150,720506,749194,765338,806400,862650,946238,1125675,1306069,1316379,1325925,1425150,1491778,1500216,1508653,1525669,1696781,1785150,1851778,1860216,1868653,1885669,2056781,2149088],"beats":[8.93,10.055,18.03,24.9375,30.33,31.34,32.0225,33.2975,34.015,35.84,38.34,42.055,50.03,58.0475,58.50575,58.93,63.34,66.30125,66.67625,67.05125,67.8075,75.4125,79.34,82.30125,82.67625,83.05125,83.8075,91.4125,95.515],"origin":2160000,"end":4320000,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("glassblower-01.json").open("x") as f: json.dump(out,f)
print(out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
dest.chmod(0o400)

