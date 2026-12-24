"""The Silvering, 09v9. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','meniscus.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1440,108,192,3)
changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","meniscus.mp4"))['frames']
assert len(pts)==1440 and all(abs(float(p["pts_time"])-2*i/59)<1e-6 for i,p in enumerate(pts))
del changes,raw,x
data=call('python3','-B','mica.py')
length=1584*672*6+(1376*768*2+1024*576*2+1088*612+848*477+1248*702)*4
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./lookingglass',*map(str,f),stdin=payload)
ids=[1,2,4,5,7,8,19,27,33,51,58,65,70,71,72,73,74,76,83,100,101,102,103,104,108,133,158,183,208,233,253,258,267,283,284,299,308,310,311,312,313,314,333,340,341,342,343,344,358,377,378,379,380,381,383,408,433,436,458,471,472,483,486,508,533,550,551,552,553,554,558,580,581,582,583,584,608,617,618,619,620,621,633,655,656,657,658,659,683,708,733,758,783,790,791,792,793,794,808,820,821,822,823,824,833,857,858,859,860,861,883,895,896,897,898,899,908,929,930,931,932,933,943,944,958,983,1008,1031,1032,1033,1034,1035,1058,1070,1071,1072,1073,1074,1083,1103,1104,1105,1106,1107,1108,1133,1142,1143,1144,1145,1146,1158,1183,1208,1229,1230,1231,1232,1233,1258,1270,1271,1272,1273,1274,1283,1293,1294,1295,1296,1297,1308,1333,1334,1335,1336,1337,1338,1358,1383,1384,1385,1386,1387,1438]
refs={}
worst=0
for start in range(0,len(ids),54):
    group=ids[start:start+54]
    sample=take(group,data)
    idx=sorted(set(i+d for i in group for d in (-1,0,1)))
    runs=[]
    for n in idx:
        if runs and runs[-1][1]==n-1:runs[-1][1]=n
        else:runs.append([n,n])
    select="select="+"+".join(r"between(n\,%d\,%d)"%tuple(pair) for pair in runs)
    decode=call(*command,"-i","meniscus.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
    full=np.frombuffer(decode,np.uint8).reshape(len(idx),576,1024)
    check=call(*command,'-f','rawvideo','-video_size','1024x576','-pix_fmt','rgb24','-i','-','-pix_fmt','gray','-f','rawvideo','-',stdin=sample)
    for i,img in zip(group,np.frombuffer(check,np.uint8).reshape(-1,576,1024),strict=True):
        j=idx.index(i)
        err=np.abs(full[j-1:j+2].astype("f")-img).mean(axis=(1,2))
        worst=max(worst,float(err[1]))
        assert err.argmin()==1, (i,err)
        if i in [944,471,5,76,65,51,299,284,267,486,253,436,7,4,19,27]:
            offset=group.index(i)*1769472
            refs[i]=sample[offset:offset+1769472]
print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))
ref=refs.__getitem__
assert take([944,471],data)==ref(944)+ref(471)
for part,frame in enumerate([5,76,65,51,299,284,267,486,253,436,7,4,19,27]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10

