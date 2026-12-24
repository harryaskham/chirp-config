"""The Night Post, 06v9. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','overnight.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1440,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","overnight.mp4"))['frames']
assert len(pts)==1440 and all(abs(float(p["pts_time"])-i/31)<1e-6 for i,p in enumerate(pts))
del changes,raw,x
data=call('python3','-B','pouches.py')
length=1584*672*3+(1504*846+640*640+544*306+544*1088)*4
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./dispatch',*map(str,f),stdin=payload)
ids=[1,2,3,8,31,39,48,53,68,70,71,82,83,97,101,108,117,132,147,163,166,193,194,225,229,233,256,287,318,349,380,411,442,473,495,496,504,535,552,553,554,555,556,557,558,566,567,568,569,570,571,572,573,575,576,577,578,579,580,581,597,612,613,614,615,616,617,618,628,659,690,721,752,783,792,793,794,795,796,797,798,807,808,809,810,811,812,813,814,815,816,817,818,819,820,821,845,852,853,854,855,856,857,858,876,907,938,969,991,992,1000,1031,1040,1041,1042,1043,1044,1045,1046,1062,1093,1124,1155,1156,1157,1158,1159,1160,1161,1162,1186,1201,1202,1203,1204,1205,1206,1207,1217,1248,1279,1310,1341,1351,1352,1353,1354,1355,1356,1357,1372,1396,1397,1398,1399,1400,1401,1402,1403,1438]
sample=take(ids,data)
idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
runs=[]
for n in idx:
    if runs and runs[-1][1]==n-1:runs[-1][1]=n
    else:runs.append([n,n])
select="select="+"+".join("between(n\\,%d\\,%d)"%tuple(pair) for pair in runs)
decode=call(*command,"-i","overnight.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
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
assert take([992,495],data)==ref(992)+ref(495)
for part,frame in enumerate([3,82,53,68,193,166,1046,3,108,229,31,233,147,117,97]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10

