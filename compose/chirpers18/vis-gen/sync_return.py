"""Proof sync for The Returning (10v9 beats 304 to 384); one ephemeral seed-zero extract on stdin.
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

film=Path("bookend.mp4")
dest=Path("returning-10.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="27/1" and int(s[0]["nb_frames"])==1200
pcm=sys.stdin.buffer.read()
assert len(pcm)==2133333*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="2056dfa92e5b064146f805fa980ce3a10d0210a8645794b581a25c0800b99183"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","432000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="1200" and v["r_frame_rate"]=="27/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==2133333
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
    for t in [0,*range(3600,2123000,24000),57144,61944,76033,80833,116033,120833,182700,187500,462422,467222,476311,481111,484089,488889,497977,502777,614089,618889,889089,893889,900755,905555,910755,915555,922422,927222,1020755,1025555,1315755,1320555,1325200,1330000,1337422,1342222,1346866,1351666,1436033,1440833,1742422,1747222,1749644,1754444,1764089,1768889,1771311,1776111,1928811,1933611,1982422,1987222,2022144,2026944,2030755,2035555,2070755,2075555,2088811,2093611,2133333-9600]:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# C and B transfers, the crossing, and the final Wire release.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),(49944,73944),(68833,92833),(108833,132833),(175500,199500),(455222,479222),(469111,493111),(476889,500889),(490777,514777),(606889,630889),(881889,905889),(893555,917555),(903555,927555),(915222,939222),(1013555,1037555),(1308555,1332555),(1318000,1342000),(1330222,1354222),(1339666,1363666),(1428833,1452833),(1735222,1759222),(1742444,1766444),(1756889,1780889),(1764111,1788111),(1921611,1945611),(1975222,1999222),(2014944,2038944),(2023555,2047555),(2063555,2087555),(2081611,2105611),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":[61944,80833,120833,187500,467222,481111,488889,502777,618889,893889,905555,915555,927222,1025555,1320555,1330000,1342222,1351666,1440833,1747222,1754444,1768889,1776111,1933611,1987222,2026944,2035555,2075555,2093611],"ticks":[223,291,435,675,1682,1732,1760,1810,2228,3218,3260,3296,3338,3692,4754,4788,4832,4866,5187,6290,6316,6368,6394,6961,7154,7297,7328,7472,7537],"origin":8106667,"end":10240000,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("returning-10.json").open("x") as f: json.dump(out,f)
print(out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
dest.chmod(0o400)

