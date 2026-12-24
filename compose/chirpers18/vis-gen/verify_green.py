"""Green Again, After You. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','after-you.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(720,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
data=call('python3','-B','zebra.py')
head=data.split(b'\n',1)[0]
strip=data.split(b'\n',int(head)+1)
length=sum(len(s)+1 for s in strip[:-1])
strip=[s.decode() for s in strip[1:-1]]
assert len(strip)==int(head)>50
def take(f,payload):
    return call('./again',*map(str,f),stdin=payload)
ids=[1,6,15,16,19,24,28,35,42,48,59,63,73,83,92,101,120,145,148,171,191,203,216,233,239,240,241,247,251,266,278,290,316,332,365,387,391,393,402,411,444,454,480,505,547,608,609,661,662,666,667,668]
sample=take(ids,data)
idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
select="select="+"+".join("between(n\\,%d\\,%d)"%(i-1,i+1) for i in ids)
decode=call(*command,"-i","after-you.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
full=np.frombuffer(decode,np.uint8).reshape(len(idx),720,1280)
check=call(*command,'-f','rawvideo','-video_size','1280x720','-pix_fmt','rgb24','-i','-','-pix_fmt','gray','-f','rawvideo','-',stdin=sample)
worst=0
for i,img in zip(ids,np.frombuffer(check,np.uint8).reshape(-1,720,1280),strict=True):
    j=idx.index(i)
    diff=np.abs(full[j-1:j+2].astype("f")-img)
    # After the cut settles, test the moving elements, not the held masonry.
    if i>=666:diff=diff[:,348:385,1162:1176]
    elif i>=608:diff=diff[:,129:340,181:284]
    elif i>=480:diff=diff[:,20:271,700:1279]
    err=diff.mean(axis=(1,2))
    worst=max(worst,float(err[1]))
    assert err.argmin()==1, (i,err)
print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))
ref=lambda f:sample[ids.index(f)*2764800:ids.index(f)*2764800+2764800]
assert take([411,42],data)==ref(411)+ref(42)
for part,frame in enumerate([6,216,145,35,19,387,387,120,393,28,266,28,241,28,28,171,28,191]):
    lines=[]
    for q in strip:
        a=q.split()
        if int(a[0])==part:a[3]='0'
        lines.append(' '.join(a))
    payload=head+b'\n'+("\n".join(lines)+"\n").encode()+data[length:]
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    if part in (11,13,14,15,16): assert cnt==0  # resting lanes; rock finishes before the crossing
    else: assert cnt>100
