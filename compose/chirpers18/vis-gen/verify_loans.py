"""The Lending Library, first 96 beats of Inside Lane v10. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','library.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1080,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
print('motion across 22.5',changes[536:543])
del x,raw
times=call('ffprobe','-v','error','-show_entries','frame=best_effort_timestamp_time','-of','json','-select_streams','v:0','library.mp4')
pts=[float(f["best_effort_timestamp_time"]) for f in json.loads(times)["frames"]]
assert len(pts)==1080 and np.max(np.abs(np.array(pts)-np.arange(1080)/24))<.000001
data=call('python3','-B','loans.py')
head,body=data.split(b'\n',1)
notes=body.split(b'\n',int(head))
plates=notes.pop()
strip=[n.decode() for n in notes]
assert len(strip)>40
def take(f,payload):
    return call('./vellum',*map(str,f),stdin=payload)
ids=[1,2,5,19,24,27,32,43,62,81,100,109,113,118,119,138,143,144,145,157,162,165,166,176,180,181,182,183,184,185,186,192,193,194,195,196,197,214,221,233,240,251,252,253,255,268,269,270,271,276,278,290,296,309,328,331,347,348,349,350,360,361,366,382,383,384,385,387,388,398,399,400,404,412,421,423,440,442,453,461,480,499,504,515,516,517,518,519,520,536,537,538]
ids+=sorted(set([539,540,541,542,543,544,546,551,553,565,591,614,624,629,630,631,652,653,654,655,656,657,660,664,670,676,677,680,694,704,719,720,721,763,791,804,813,835,849,850,851,859,877,891,898,899,900,901,912,920,922,923,924,925,930,936,956,972,999,1011,1012,1013,1014,1015,1016,1024,1033,1044,1050,1066,1070,1077,1078]+list(range(549,1077,23))))
def alignment(ids):
    sample=take(ids,data)
    idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
    runs=[]
    for n in idx:
        if runs and runs[-1][1]==n-1:runs[-1][1]=n
        else:runs.append([n,n])
    select="select="+"+".join("between(n\\,%d\\,%d)"%tuple(pair) for pair in runs)
    decode=call(*command,"-i","library.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
    full=np.frombuffer(decode,np.uint8).reshape(len(idx),720,1280)
    check=call(*command,'-f','rawvideo','-video_size','1280x720','-pix_fmt','rgb24','-i','-','-pix_fmt','gray','-f','rawvideo','-',stdin=sample)
    worst=0
    for i,img in zip(ids,np.frombuffer(check,np.uint8).reshape(-1,720,1280),strict=True):
        j=idx.index(i)
        err=np.abs(full[j-1:j+2].astype("f")-img).mean(axis=(1,2))
        worst=max(worst,float(err[1]))
        assert err.argmin()==1, (i,err)
    print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))
    for f in ids:
        if f in wanted:
            n=ids.index(f)*2764800
            saved[f]=sample[n:n+2764800]
wanted=[2,27,109,118,278,221,412,253,184,183,385,19,162,388,664,936,1024,24,421,540,539]
saved={}
for start in range(0,len(ids),40):alignment(ids[start:start+40])
print('total',len(ids))
ref=lambda f:saved[f]
assert take([540,421,539,24],data)==ref(540)+ref(421)+ref(539)+ref(24)
for part,frame in enumerate(wanted[:17]):
    part=min(part,14)
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=(str(len(lines))+"\n"+"\n".join(lines)+"\n").encode()+plates
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10
