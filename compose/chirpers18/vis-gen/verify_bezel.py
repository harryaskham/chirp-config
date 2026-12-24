"""The Tide Watch, 04v9. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','hours.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1280,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","hours.mp4"))['frames']
assert len(pts)==1280 and all(abs(float(p["pts_time"])-i/28)<1e-6 for i,p in enumerate(pts))
del changes,raw,x
data=call('python3','-B','turnover.py')
length=(864*486+1376*768)*3+(1152*648+1152*1152+960*540*2)*4
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./clepsydra',*map(str,f),stdin=payload)
ids=[1,2,3,5,6,8,14,22,36,48,51,56,67,70,71,72,73,74,75,76,77,78,83,98,129,160,191,222,253,284,315,346,377,408,418,439,470,501,532,550,551,552,553,554,556,557,558,559,560,561,562,563,564,565,566,567,568,569,570,594,603,604,605,606,607,609,610,611,612,613,616,617,618,619,620,625,643,644,656,687,718,749,780,811,842,873,904,935,966,997,1028,1033,1034,1035,1036,1037,1059,1062,1063,1064,1065,1066,1086,1087,1088,1089,1090,1093,1094,1095,1096,1097,1098,1099,1100,1101,1102,1121,1152,1183,1192,1193,1194,1195,1196,1214,1220,1221,1222,1223,1224,1235,1236,1237,1238,1239,1245,1246,1247,1248,1249,1250,1251,1252,1253,1254,1278]
sample=take(ids,data)
idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
runs=[]
for n in idx:
    if runs and runs[-1][1]==n-1:runs[-1][1]=n
    else:runs.append([n,n])
select="select="+"+".join("between(n\\,%d\\,%d)"%tuple(pair) for pair in runs)
decode=call(*command,"-i","hours.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
full=np.frombuffer(decode,np.uint8).reshape(len(idx),576,1024)
check=call(*command,'-f','rawvideo','-video_size','1024x576','-pix_fmt','rgb24','-i','-','-pix_fmt','gray','-f','rawvideo','-',stdin=sample)
worst=0
for i,img in zip(ids,np.frombuffer(check,np.uint8).reshape(-1,576,1024),strict=True):
    j=idx.index(i)
    err=np.abs(full[j-1:j+2].astype("f")-img).mean(axis=(1,2))
    worst=max(worst,float(err[1]))
    assert err.argmin()==1, (i,err)
print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))
ref=lambda f:sample[ids.index(f)*1769472:ids.index(f)*1769472+1769472]
assert take([644,643],data)==ref(644)+ref(643)
for part,frame in enumerate([6,418,56,8,48,6,51,71,3,22,22,3,14,83,14,77,6,14]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10

