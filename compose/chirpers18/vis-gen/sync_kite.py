"""Proof sync for The Kite String (03v10 beats 230 to 320); one ephemeral seed-zero extract on stdin.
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

film=Path("windward.mp4")
dest=Path("kite-string-03.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="25/1" and int(s[0]["nb_frames"])==1350
pcm=sys.stdin.buffer.read()
assert len(pcm)==2592000*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="af4c8ac0a5f2d74518c9ea88a49259021b933bfa431b85581812efb553d2bf5c"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","432000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="1350" and v["r_frame_rate"]=="25/1"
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
    for t in [0,*range(3600,2580000,24000),10896,15696,97296,102096,298896,303696,443472,448272,709944,714744,730392,735192,759192,763992,773232,778032,804624,809424,1004496,1009296,1034304,1039104,1048128,1052928,1061808,1066608,1318488,1323288,1321512,1326312,1349232,1354032,1380624,1385424,1560048,1564848,1580496,1585296,1595472,1600272,1624128,1628928,1637808,1642608,1882896,1887696,2170896,2175696,2213808,2218608,2244624,2249424,2257296,2262096,2545296,2550096,2592000-9600]:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# the G relays, lower E, Wiper reversals and the end.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),(3696,27696),(90096,114096),(291696,315696),(436272,460272),(702744,726744),(723192,747192),(751992,775992),(766032,790032),(797424,821424),(997296,1021296),(1027104,1051104),(1040928,1064928),(1054608,1078608),(1311288,1335288),(1314312,1338312),(1342032,1366032),(1373424,1397424),(1552848,1576848),(1573296,1597296),(1588272,1612272),(1616928,1640928),(1630608,1654608),(1875696,1899696),(2163696,2187696),(2206608,2230608),(2237424,2261424),(2250096,2274096),(2538096,2562096),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":[15696,102096,303696,448272,714744,735192,763992,778032,809424,1009296,1039104,1052928,1066608,1323288,1326312,1354032,1385424,1564848,1585296,1600272,1628928,1642608,1887696,2175696,2218608,2249424,2262096,2550096],"ticks":[218,1418,4218,6226,9927,10211,10611,10806,11242,14018,14432,14624,14814,18379,18421,18806,19242,21734,22018,22226,22624,22814,26218,30218,30814,31242,31418,35418],"origin":6624000,"end":9216000,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("kite-string-03.json").open("x") as f: json.dump(out,f)
print(out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
assert all(np.argmax(q[-1])==1 for q in checks)
dest.chmod(0o400)

