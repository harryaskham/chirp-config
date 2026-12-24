"""The Conductors, 02v10. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','platform-dance.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1080,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
j=json.load(open('fares.json'))
for tick,reply in zip((675,2211,3747,5283),(900,2508,3996,5364)):
    on,p,d,_=next(q for q in j["ring"] if q[0]==tick)
    assert on+d==reply
    assert next(q for q in j['draught'] if q[0]==reply)[1]==p[0]+'4'
    assert any(q[0]==on and q[0]+q[2]>reply and q[1]==p for q in j['held'])
data=call('python3','-B','cuebox.py')
length=1584*672*3+(1376*774+1152*1152+704*396)*4
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./matin',*map(str,f),stdin=payload)
ids=sorted(set([112,249,1,2,3,4,6,8,11,24,29,33,41,52,53,56,75,84,98,103,104,105,106,107,108,121,123,128,139,140,141,142,143,144,167,190,198,213,236,241,259,282,305,328,343,344,345,346,347,348,351,368,371,374,390,391,392,393,394,395,397,403,420,421,443,466,489,512,535,558,581,583,584,585,586,587,588,604,617,622,623,624,625,626,627,650,673,686,696,719,742,765,788,811,823,824,825,826,827,828,834,836,837,838,839,840,841,843,857,880,886,903,926,936,937,938,939,940,941,945,949,956,957,958,959,960,961,972,995,1018,1031,1041,1056,1057,1058,1059,1060,1061,1064,1078]))
sample=take(ids,data)
idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
runs=[]
for n in idx:
    if runs and runs[-1][1]==n-1:runs[-1][1]=n
    else:runs.append([n,n])
select="select="+"+".join("between(n\\,%d\\,%d)"%tuple(pair) for pair in runs)
decode=call(*command,"-i","platform-dance.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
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
for part,frame in enumerate([41,3,686,3,368,53,3,3,56,33,11,123,443,144,241,112,249,198,108]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10
