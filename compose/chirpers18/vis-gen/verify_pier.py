"""Borrowed Fair, 03 to 04. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','gallop.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(900,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
data=call('python3','-B','froth.py')
length=1248*702*4+1584*672*6+1376*768*8+1152*648*4+1536*576*4
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./waltzer',*map(str,f),stdin=payload)
ids=[1,4,11,16,24,32,36,52,64,71,82,88,104,109,120,132,146,159,172,181,192,202,215,227,235,249,262,280,302,316,329,341,361,377,384,397,400,410,415,418,419,420,421,422,425,432,439,440,441,447,454,466,473,479,494,513,531,548,566,579,580,581,583,594,601,602,613,633,643,665,685,699,723,740,756,771,778,792,798,803,822,835,850,881,898]
sample=take(ids,data)
idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
select="select="+"+".join("between(n\\,%d\\,%d)"%(i-1,i+1) for i in ids)
decode=call(*command,"-i","gallop.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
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
for part,frame in enumerate([16,64,11,82,181,104,104,1,52,36,11,425,685,432,803,594,685,548,583,602,602,594,835,432]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    if part in (12,16):assert cnt==0  # the two lower lines play in the dry pier shot
    else:assert cnt>60
