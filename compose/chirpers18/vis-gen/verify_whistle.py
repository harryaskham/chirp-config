"""Morning Lift, 09 to 10. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','kettles.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1152,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
data=call('python3','-B','morning.py')
length=1584*672*3+1216*684*3+(1152*648+912*1140+1248*702+2*1376*768)*4
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./orbiter',*map(str,f),stdin=payload)
ids=[1,6,10,16,24,27,28,30,31,37,54,58,66,67,78,86,87,102,107,119,126,150,158,159,174,198,213,214,221,222,226,227,228,246,247,248,270,272,294,302,303,311,318,337,338,342,364,365,366,370,390,401,414,421,430,431,432,433,434,435,436,438,462,469,470,471,472,473,474,475,479,480,486,510,511,514,515,516,517,534,537,538,543,555,558,570,575,576,578,582,606,630,638,654,675,677,678,679,683,702,705,710,711,726,750,755,756,774,777,778,798,815,816,822,846,870,894,918,942,947,948,966,968,988,990,992,993,1014,1015,1016,1038,1052,1053,1062,1086,1109,1150]
sample=take(ids,data)
idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
runs=[]
for n in idx:
    if runs and runs[-1][1]==n-1:runs[-1][1]=n
    else:runs.append([n,n])
select="select="+"+".join("between(n\\,%d\\,%d)"%tuple(pair) for pair in runs)
decode=call(*command,"-i","kettles.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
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
for part,frame in enumerate([30,24,10,107,31,58,37,16,435,638,570,473,435,578,435,555,705,683,436,675]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10
