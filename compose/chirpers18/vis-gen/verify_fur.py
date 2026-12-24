"""Night Watch, 08 to 09. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','snowbell.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1192,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
data=call('python3','-B','fur.py')
length=1584*672*3+(1456*720+2*1136*639+1248*702+864*864)*4
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./malkin',*map(str,f),stdin=payload)
ids=[1,4,6,15,20,24,29,33,42,52,57,66,70,75,79,98,119,121,144,167,181,190,213,221,226,227,228,236,259,272,282,305,311,315,328,351,370,374,397,401,420,421,443,458,462,466,469,471,472,473,474,475,476,478,479,480,489,510,511,512,514,517,535,543,558,574,581,592,593,595,597,604,618,627,640,650,652,660,661,673,696,712,713,719,742,750,765,771,780,781,788,811,814,832,833,834,852,857,858,880,892,900,901,903,926,949,952,953,958,972,975,976,990,995,1002,1018,1020,1021,1032,1041,1050,1051,1054,1064,1072,1073,1087,1092,1095,1096,1110,1129,1132,1133,1140,1141,1170,1171,1190]
sample=take(ids,data)
idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
runs=[]
for n in idx:
    if runs and runs[-1][1]==n-1:runs[-1][1]=n
    else:runs.append([n,n])
select="select="+"+".join("between(n\\,%d\\,%d)"%tuple(pair) for pair in runs)
decode=call(*command,"-i","snowbell.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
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
assert take([421,24],data)==ref(421)+ref(24)
for part,frame in enumerate([42,181,57,6,315,79,33,33,70,66,20,4,15,476,771,1170,1002,995,858,597,1129,478,958,595,640,618]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10
