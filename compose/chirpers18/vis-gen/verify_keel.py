"""The Four Locks, 07v9. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','lockflight.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(2880,108,192,3)
changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","lockflight.mp4"))['frames']
assert len(pts)==2880 and all(abs(float(p["pts_time"])-i/34)<1e-6 for i,p in enumerate(pts))
del changes,raw,x
data=call('python3','-B','waterways.py')
length=1376*768*3+(848*848+480*960+1216*684+1024*576+1152*648+544*306+720*405)*4
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./windlass',*map(str,f),stdin=payload)
ids=[1,2,8,50,89,90,91,92,93,96,112,113,114,115,116,134,176,218,244,247,260,285,302,303,317,323,334,344,356,367,386,428,470,473,474,475,476,477,512,543,544,554,569,570,571,572,573,584,585,586,587,588,596,638,680,722,764,806,848,890,932,974,1016,1058,1087,1088,1100,1142,1184,1226,1229,1230,1231,1232,1233,1268,1289,1290,1291,1292,1293,1300,1301,1302,1303,1304,1310,1349,1350,1351,1352,1353,1394,1436,1478,1520,1562,1604,1631,1632,1646,1688,1709,1710,1711,1712,1713,1730,1769,1770,1771,1772,1773,1777,1778,1779,1780,1781,1814,1856,1898,1940,1982,2024,2066,2108,2150,2175,2176,2192,2234,2249,2250,2251,2252,2253,2276,2309,2310,2311,2312,2313,2318,2360,2369,2370,2371,2372,2373,2402,2422,2423,2424,2425,2426,2429,2430,2431,2432,2433,2436,2437,2438,2439,2440,2444,2486,2528,2570,2612,2654,2661,2669,2670,2671,2672,2673,2696,2714,2715,2716,2717,2718,2719,2720,2729,2730,2731,2732,2733,2738,2780,2822,2864,2878]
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
    decode=call(*command,"-i","lockflight.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
    full=np.frombuffer(decode,np.uint8).reshape(len(idx),576,1024)
    check=call(*command,'-f','rawvideo','-video_size','1024x576','-pix_fmt','rgb24','-i','-','-pix_fmt','gray','-f','rawvideo','-',stdin=sample)
    for i,img in zip(group,np.frombuffer(check,np.uint8).reshape(-1,576,1024),strict=True):
        j=idx.index(i)
        err=np.abs(full[j-1:j+2].astype("f")-img).mean(axis=(1,2))
        worst=max(worst,float(err[1]))
        assert err.argmin()==1, (i,err)
        if i in [2176,543,96,244,244,317,285,2661,356,367,247,303,334,323,115]:
            offset=group.index(i)*1769472
            refs[i]=sample[offset:offset+1769472]
print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))
ref=refs.__getitem__
assert take([2176,543],data)==ref(2176)+ref(543)
for part,frame in enumerate([96,244,244,317,285,2661,356,367,247,303,334,323,115]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10

