"""Under the Flyover, Landings. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','underpass.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(720,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
data=call('python3','-B','locks.py')
length=(1200*675+1152*648+1376*768)*3
strip=data[length:].decode().splitlines()
assert len(strip)>50
def take(f,payload):
    return call('./egret',*map(str,f),stdin=payload)
ids=[1,13,28,42,53,76,122,148,173,203,239,240,249,282,292,293,294,295,296,307,308,324,359,360,366,384,409,410,428,515,534,539,540,553,587,606,611,619,620,681,718]
sample=take(ids,data)
idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
select="select="+"+".join("between(n\\,%d\\,%d)"%(i-1,i+1) for i in ids)
decode=call(*command,"-i","underpass.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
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
assert take([359,42],data)==ref(359)+ref(42)
for part,frame in enumerate([13,28,42,76,13,203,203,13,13,42,53,249]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    # The 20 step timestamps also index the walk; preserve contacts, mute pressure.
    if part==8:
        lines=[q if not q.startswith("8 ") else " ".join(q.split()[:3]+["0",q.split()[4]]) for q in strip]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>100
