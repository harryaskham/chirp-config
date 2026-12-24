"""Penny Moon, 07 to 08. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','branches.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1120,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
data=call('python3','-B','struck.py')
length=1584*672*3+864*864*4+1344*756*3+1152*648*3
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./moonrise',*map(str,f),stdin=payload)
ids=[1,6,24,28,29,32,33,35,39,50,53,60,72,85,94,110,116,119,138,141,148,160,182,198,204,221,226,227,228,248,254,270,292,311,314,336,358,370,380,401,402,421,424,446,468,475,479,480,481,482,483,484,485,490,511,512,514,517,520,529,534,543,556,567,568,578,600,611,612,622,641,642,644,666,677,678,688,710,731,732,754,767,768,776,798,801,802,803,820,831,832,840,842,864,886,887,888,908,924,930,931,932,952,961,962,974,996,997,998,1018,1040,1051,1052,1062,1087,1088,1118]
sample=take(ids,data)
idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
runs=[]
for n in idx:
    if runs and runs[-1][1]==n-1:runs[-1][1]=n
    else:runs.append([n,n])
select="select="+"+".join("between(n\\,%d\\,%d)"%tuple(pair) for pair in runs)
decode=call(*command,"-i","branches.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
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
for part,frame in enumerate([32,32,33,39,53,148,35,32,60,110,53,483,520,484,529,484,483,803,803,924,840,483]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10
