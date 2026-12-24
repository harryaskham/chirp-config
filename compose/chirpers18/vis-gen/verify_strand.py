"""The Harpist, 05v9. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','recital.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1980,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","recital.mp4"))['frames']
assert len(pts)==1980 and all(abs(float(p["pts_time"])-i/33)<1e-6 for i,p in enumerate(pts))
del changes,raw,x
data=call('python3','-B','riverbank.py')
length=(1584*672+1376*768)*6+(1152*648+800*800+1280*720+1104*621+1024*576)*4
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./harpist',*map(str,f),stdin=payload)
ids=[1,2,3,6,8,11,31,53,71,80,98,143,188,213,216,217,218,219,220,226,233,253,254,255,256,257,261,262,263,264,265,278,323,368,387,413,458,503,548,593,638,659,660,683,728,773,818,846,847,848,849,850,852,863,908,953,963,964,965,966,967,996,997,998,999,1000,1007,1008,1009,1010,1011,1026,1027,1028,1029,1030,1043,1088,1133,1178,1206,1207,1208,1209,1210,1223,1268,1277,1278,1279,1280,1281,1313,1319,1320,1358,1386,1387,1388,1389,1390,1403,1448,1454,1455,1456,1457,1458,1493,1538,1583,1628,1634,1635,1636,1637,1638,1673,1718,1763,1808,1814,1815,1816,1817,1818,1853,1898,1900,1901,1902,1903,1904,1905,1906,1907,1908,1915,1916,1917,1918,1919,1943,1959,1960,1961,1962,1963,1978]
sample=take(ids,data)
idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
runs=[]
for n in idx:
    if runs and runs[-1][1]==n-1:runs[-1][1]=n
    else:runs.append([n,n])
select="select="+"+".join("between(n\\,%d\\,%d)"%tuple(pair) for pair in runs)
decode=call(*command,"-i","recital.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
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
assert take([1320,659],data)==ref(1320)+ref(659)
for part,frame in enumerate([226,852,8,31,213,8,11,80,8,387,31,6,71,3]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10

