"""Five-beat proof. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','sounding.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(432,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
data=call('python3','-B','pour.py')
length=1024*576*9+1376*768*4
count,*strip=data[length:].decode().splitlines()
assert int(count)==len(strip)
def take(f,payload):
    return call('./sounding',*map(str,f),stdin=payload)
ids=[13,42,61,93,122,141,145,180,230,274,286,301,324,359,384,410,428]
sample=take(ids,data)
check=call(*command,'-f','rawvideo','-video_size','1024x576','-pix_fmt','rgb24','-i','-','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-',stdin=sample)
worst=0
for i,img in zip(ids,np.frombuffer(check,np.uint8).reshape(-1,108,192,3),strict=True):
    err=np.abs(x[i-1:i+2].astype("f")-img).mean(axis=(1,2,3))
    worst=max(worst,float(err[1]))
    assert err.argmin()==1, (i,err)
print('alignment',len(ids),'lag0 worst RGB MAE',round(worst,4))
ref=lambda f:sample[ids.index(f)*1769472:ids.index(f)*1769472+1769472]
assert take([359,42],data)==ref(359)+ref(42)
for part,frame in enumerate([42,42,359,180,180,13,13,42,274]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+(str(len(lines))+"\n"+"\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    if part==3: assert cnt==0  # swimmer remains unseen through the upper entrance
    else: assert cnt>500
