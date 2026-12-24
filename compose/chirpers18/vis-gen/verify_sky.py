"""The Ballroom, 08v9. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','quadrille.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(2240,108,192,3)
changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","quadrille.mp4"))['frames']
assert len(pts)==2240 and all(abs(float(p["pts_time"])-i/32)<1e-6 for i,p in enumerate(pts))
del changes,raw,x
data=call('python3','-B','minuet.py')
length=1376*768*3+(1376*774*2+1152*648*2+1024*576+1376*768)*4
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./gavotte',*map(str,f),stdin=payload)
ids=[1,2,3,4,8,13,29,31,40,48,74,85,86,87,88,89,90,91,92,103,104,105,106,107,108,118,119,120,121,122,128,129,130,131,132,133,147,163,168,208,248,288,328,368,384,408,423,424,425,426,427,428,429,430,447,448,449,450,451,452,453,488,528,568,608,648,688,728,743,744,745,746,747,748,749,750,751,752,768,769,770,771,772,773,808,848,888,895,896,928,968,1004,1008,1045,1046,1047,1048,1049,1068,1069,1070,1071,1072,1078,1079,1080,1081,1082,1085,1086,1087,1088,1089,1128,1168,1173,1208,1248,1288,1328,1343,1344,1368,1383,1384,1385,1386,1387,1393,1394,1395,1396,1397,1405,1406,1407,1408,1409,1448,1488,1528,1568,1608,1648,1685,1686,1687,1688,1689,1698,1699,1700,1701,1702,1703,1704,1705,1706,1707,1713,1714,1715,1716,1717,1725,1726,1727,1728,1729,1768,1791,1792,1808,1848,1888,1928,1968,2005,2006,2007,2008,2009,2010,2011,2012,2023,2024,2025,2026,2027,2028,2029,2030,2031,2032,2048,2088,2128,2168,2208,2238]
refs={}
worst=0
for start in range(0,len(ids),54):
    group=ids[start:start+54]
    sample=take(group,data)
    idx=sorted(set(i+d for i in group for d in (-1,0,1)))
    runs=[]
    for n in idx:
        if runs and runs[-1][1]==n-1:runs[-1][1]=n
        else:runs.append([n,n])
    select="select="+"+".join(r"between(n\,%d\,%d)"%tuple(pair) for pair in runs)
    decode=call(*command,"-i","quadrille.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
    full=np.frombuffer(decode,np.uint8).reshape(len(idx),576,1024)
    check=call(*command,'-f','rawvideo','-video_size','1024x576','-pix_fmt','rgb24','-i','-','-pix_fmt','gray','-f','rawvideo','-',stdin=sample)
    for i,img in zip(group,np.frombuffer(check,np.uint8).reshape(-1,576,1024),strict=True):
        j=idx.index(i)
        err=np.abs(full[j-1:j+2].astype("f")-img).mean(axis=(1,2))
        worst=max(worst,float(err[1]))
        assert err.argmin()==1, (i,err)
        if i in [1792,447,3,147,4,13,108,91,3,1173,3,163,1004,40,29,31,74,384]:
            offset=group.index(i)*1769472
            refs[i]=sample[offset:offset+1769472]
print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))
ref=refs.__getitem__
assert take([1792,447],data)==ref(1792)+ref(447)
for part,frame in enumerate([3,147,4,13,108,91,3,1173,3,163,1004,40,29,31,74,384]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10

