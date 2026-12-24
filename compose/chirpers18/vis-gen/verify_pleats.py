"""Paper Tide, 05 to 06. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','gully.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1185,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
data=call('python3','-B','keelson.py')
length=1584*672*3+720*405*4
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./reynard',*map(str,f),stdin=payload)
ids=[1,4,11,16,24,28,32,36,41,52,64,71,82,88,104,109,120,127,128,129,132,146,159,172,181,192,202,215,227,235,249,262,280,302,308,309,310,316,329,341,361,377,384,397,400,410,415,418,419,420,421,422,425,432,439,440,458,464,465,466,467,488,489,493,494,495,496,497,498,504,513,531,538,548,556,566,575,586,587,589,594,613,630,631,632,633,665,668,669,670,685,699,713,719,720,721,723,735,736,737,740,751,756,761,772,778,792,803,835,850,854,855,857,865,875,881,898,912,915,916,917,918,938,952,987,1012,1037,1061,1078,1125,1139,1144,1161,1183]
sample=take(ids,data)
idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
runs=[]
for n in idx:
    if runs and runs[-1][1]==n-1:runs[-1][1]=n
    else:runs.append([n,n])
select="select="+"+".join("between(n\\,%d\\,%d)"%tuple(pair) for pair in runs)
decode=call(*command,"-i","gully.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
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
for part,frame in enumerate([88,71,4,4,11,36,52,4,41,467,548,723,756,778,751,594,633,756,835,938,1144,756]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10
