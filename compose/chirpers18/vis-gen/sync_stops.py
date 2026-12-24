"""Proof sync for The Concertina (06v10 beats 256 to 384); one ephemeral seed-zero extract on stdin.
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

film=Path("cavalcade.mp4")
dest=Path("concertina-06.mp4")
s=probe(film)
assert not dest.exists()
assert len(s)==1 and s[0]["r_frame_rate"]=="31/1" and int(s[0]["nb_frames"])==1920
pcm=sys.stdin.buffer.read()
assert len(pcm)==2972904*4
digest=hashlib.sha256(pcm).hexdigest()
assert digest=="72bb068a213f67e61be70e41ed2a3643fd7a88624ae10d7a47a887c2aad2493e"
sp.run(["ffmpeg","-nostdin","-n","-v","error","-threads","1","-i",str(film),"-f","s16le","-ar","48000","-ac","2","-i","pipe:0","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-threads:a","1","-movie_timescale","1488000","-movflags","+faststart",str(dest)],input=pcm,check=True)
v,a=probe(dest)
assert v["nb_frames"]=="1920" and v["r_frame_rate"]=="31/1"
assert a["sample_rate"]=="48000" and int(a["duration_ts"])==2972904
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
assert len(ref)==2972904 and 0<=len(y)-len(ref)<1024
assert abs(float(v["duration"])-1920/31)<1e-6 and abs(float(probe(dest)[1]["duration"])-2972904/48000)<1e-6

offsets=[]
for k in range(2):
    for t in [0,*range(3600,2963000,24000),0,726,7781,12581,24959,29759,107942,112742,125362,130162,148588,153388,197217,202017,251168,255968,379394,384194,436975,441775,496975,501775,568829,573629,587942,592742,657620,662420,686410,691210,692459,697259,751007,755807,773749,778549,868588,873388,878265,883065,940442,945242,959555,964355,1064071,1068871,1122620,1127420,1238265,1243065,1240200,1245000,1261491,1266291,1312055,1316855,1331168,1335968,1429636,1434436,1435684,1440484,1494233,1499033,1516975,1521775,1569233,1574033,1611813,1616613,1621491,1626291,1668184,1672984,1780200,1785000,1958265,1963065,1993104,1997904,2027942,2032742,2055281,2060081,2225362,2230162,2237459,2242259,2341491,2346291,2355039,2359839,2364717,2369517,2426894,2431694,2596975,2601775,2609071,2613871,2655039,2659839,2713104,2717904,2747942,2752742,2798507,2803307,2817620,2822420,2894797,2899597,2916088,2920888,2927942,2932742,2941491,2946291,2952136,2956936,2972904-9600]:
        p=max(0,t-2048)
        r=ref[t:t+9600,k].copy()
        seg=y[p:min(len(ref),t+9600+2048),k].copy()
        energy=np.r_[0,np.cumsum(seg.astype("d")**2)]
        a=np.correlate(seg,r,"valid") / np.sqrt((r@r)*(energy[len(r):]-energy[:-len(r)]))
        offsets.append([int(a.argmax()+p-t),round(float(a[t-p]),6)])
# Keep a separate fixed-support ±1 reading at the AAC attack, across
# all 23 handovers from plucked to sustained bass, octave drops and the return.
checks=[]
for start,end in [(1,9600),(1024,9600),(1,24000),(1,96000),(1,12726),(581,24581),(17759,41759),(100742,124742),(118162,142162),(141388,165388),(190017,214017),(243968,267968),(372194,396194),(429775,453775),(489775,513775),(561629,585629),(580742,604742),(650420,674420),(679210,703210),(685259,709259),(743807,767807),(766549,790549),(861388,885388),(871065,895065),(933242,957242),(952355,976355),(1056871,1080871),(1115420,1139420),(1231065,1255065),(1233000,1257000),(1254291,1278291),(1304855,1328855),(1323968,1347968),(1422436,1446436),(1428484,1452484),(1487033,1511033),(1509775,1533775),(1562033,1586033),(1604613,1628613),(1614291,1638291),(1660984,1684984),(1773000,1797000),(1951065,1975065),(1985904,2009904),(2020742,2044742),(2048081,2072081),(2218162,2242162),(2230259,2254259),(2334291,2358291),(2347839,2371839),(2357517,2381517),(2419694,2443694),(2589775,2613775),(2601871,2625871),(2647839,2671839),(2705904,2729904),(2740742,2764742),(2791307,2815307),(2810420,2834420),(2887597,2911597),(2908888,2932888),(2920742,2944742),(2934291,2958291),(2944936,2968936),(1,len(ref)-1),(len(ref)-24000,len(ref)-1)]:
    for k in [0,1,None]:
        r=ref[start:end,k].astype(float).ravel()
        def cross(i):
            v=y[start+i:end+i,k].astype(float).ravel()
            return float((r@v)/np.sqrt((r@r)*(v@v)))
        checks.append([start,end,k,[cross(i) for i in (-1,0,1)]])
print('fixed support, L R joint', [int(np.argmax(r[-1]))-1 for r in checks])
out={"fixed":checks,"events":[726,12581,29759,112742,130162,153388,202017,255968,384194,441775,501775,573629,592742,662420,691210,697259,755807,778549,873388,883065,945242,964355,1068871,1127420,1243065,1245000,1266291,1316855,1335968,1434436,1440484,1499033,1521775,1574033,1616613,1626291,1672984,1785000,1963065,1997904,2032742,2060081,2230162,2242259,2346291,2359839,2369517,2431694,2601775,2613871,2659839,2717904,2752742,2803307,2822420,2899597,2920888,2932742,2946291,2956936],"ticks":[3,52,123,466,538,634,835,1058,1588,1826,2074,2371,2450,2738,2857,2882,3124,3218,3610,3650,3907,3986,4418,4660,5138,5146,5234,5443,5522,5929,5954,6196,6290,6506,6682,6722,6915,7378,8114,8258,8402,8515,9218,9268,9698,9754,9794,10051,10754,10804,10994,11234,11378,11587,11666,11985,12073,12122,12178,12222],"origin":5945806,"end":8918710,"source_sha":digest,"film_sha":hashlib.sha256(dest.read_bytes()).hexdigest(),"packet_sha":avc(dest),"priming":1024,"padding":len(y)-len(ref),"lag":offsets}
with Path("concertina-06.json").open("x") as f: json.dump(out,f)
print(out["film_sha"],out["source_sha"],len(offsets),min(q[1] for q in offsets),set(q[0] for q in offsets),out["padding"])
assert all(q[0]==0 and q[1]>.95 for q in offsets)
assert all(np.argmax(r[-1])==1 for r in checks)
dest.chmod(0o400)

