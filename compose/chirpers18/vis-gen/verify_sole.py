"""Counterstep, 06 to 07. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','stepping.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1230,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
data=call('python3','-B','wetfoot.py')
length=1584*672*3+944*944*4+592*333*4
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./counterstep',*map(str,f),stdin=payload)
ids=[1,6,17,24,27,28,34,36,37,41,48,61,66,69,90,111,128,132,153,174,195,216,237,247,250,258,279,288,300,321,329,342,354,363,384,403,405,421,426,447,448,468,475,481,487,489,494,497,504,508,509,510,511,512,513,514,515,517,531,543,552,570,571,572,573,594,615,630,631,632,636,657,678,690,691,692,699,720,741,750,751,752,762,776,783,784,804,806,810,811,812,825,846,867,870,871,872,888,909,930,931,932,951,972,990,991,992,993,1013,1014,1015,1035,1050,1051,1052,1056,1073,1077,1088,1089,1090,1098,1110,1111,1112,1119,1140,1161,1170,1171,1172,1182,1193,1194,1195,1203,1228]
sample=take(ids,data)
idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
runs=[]
for n in idx:
    if runs and runs[-1][1]==n-1:runs[-1][1]=n
    else:runs.append([n,n])
select="select="+"+".join("between(n\\,%d\\,%d)"%tuple(pair) for pair in runs)
decode=call(*command,"-i","stepping.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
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
for part,frame in enumerate([28,66,41,36,61,34,448,28,36,37,17,250,514,514,515,1073,517,513,784,806,776]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10
