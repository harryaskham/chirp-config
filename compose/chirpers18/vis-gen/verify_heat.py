"""The Glassblower, 01v11. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','fireside.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1080,108,192,3)
changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","fireside.mp4"))['frames']
assert len(pts)==1080 and all(abs(float(p["pts_time"])-i/24)<1e-6 for i,p in enumerate(pts))
del changes,raw,x
data=call('python3','-B','pontil.py')
length=6*1376*768+4*((1360**2+1408**2+1024**2+2*1216**2)*9//16+1536*576+1376*768*2)+1280*720*3
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./catalyst',*map(str,f),stdin=payload)
ids=[1,2,7,29,51,73,95,98,99,100,101,102,111,112,113,114,115,117,139,161,167,181,182,183,190,193,196,201,202,203,204,205,227,249,271,279,280,281,282,283,293,315,337,339,340,341,342,343,351,352,353,354,355,358,359,360,361,362,373,374,375,376,377,381,382,383,384,385,401,402,403,404,405,425,429,430,431,432,433,447,469,471,472,473,474,475,491,513,535,557,561,562,563,564,565,579,601,623,645,651,652,653,654,655,656,657,658,659,660,661,662,663,664,665,667,689,711,712,713,714,715,719,720,733,744,745,746,747,748,749,750,751,752,753,754,755,756,761,762,763,764,765,777,799,821,843,846,847,848,849,850,856,861,865,887,891,892,893,894,895,909,924,925,926,927,928,929,930,931,932,933,934,935,936,941,942,943,944,945,953,975,997,1019,1026,1027,1028,1029,1030,1041,1073,1074,1075,1076,1077,1078]
refs={}
worst=0
for start in range(0,len(ids),32):
    group=ids[start:start+32]
    sample=take(group,data)
    idx=sorted(set(i+d for i in group for d in (-1,0,1)))
    runs=[]
    for n in idx:
        if runs and runs[-1][1]==n-1:runs[-1][1]=n
        else:runs.append([n,n])
    select="select="+"+".join(r"between(n\,%d\,%d)"%tuple(pair) for pair in runs)
    decode=call(*command,"-i","fireside.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
    full=np.frombuffer(decode,np.uint8).reshape(len(idx),720,1280)
    check=call(*command,'-f','rawvideo','-video_size','1280x720','-pix_fmt','rgb24','-i','-','-pix_fmt','gray','-f','rawvideo','-',stdin=sample)
    for i,img in zip(group,np.frombuffer(check,np.uint8).reshape(-1,720,1280),strict=True):
        j=idx.index(i)
        err=np.abs(full[j-1:j+2].astype("f")-img).mean(axis=(1,2))
        worst=max(worst,float(err[1]))
        assert err.argmin()==1, (i,err)
        if i in [720,359,181,751,193,167,196,190,856,756,183,182,205,115,861,747,204]:
            offset=group.index(i)*2764800
            refs[i]=sample[offset:offset+2764800]
print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))
ref=refs.__getitem__
assert take([720,359],data)==ref(720)+ref(359)
for part,frame in enumerate([181,751,193,167,196,190,856,756,183,182,205,115,861,747,204]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10


import hashlib
last=take([0],data)
assert last==data[length-2764800:length]
print("raw first = Lending Library raw last",hashlib.sha256(last).hexdigest())
