"""Southern Deep, 03v9. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','onward.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1296,108,192,3)
changes=np.abs(np.diff(x.astype("i2"),axis=0)).mean(axis=(1,2,3))
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","onward.mp4"))['frames']
assert len(pts)==1296 and all(abs(float(p["pts_time"])-i/24)<1e-6 for i,p in enumerate(pts))
del changes,raw,x
data=call('python3','-B','gradient.py')
length=1024*576*9+(1376*768+1152*648+1216*684+1248*702)*4+1024*1024*3
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./subway',*map(str,f),stdin=payload)
ids=sorted(set([742,756,68,739,1,2,14,34,40,49,56,66,92,118,144,170,196,222,248,274,300,326,352,378,404,420,421,422,423,424,426,430,431,432,433,438,439,440,441,442,444,448,456,459,465,474,475,476,477,478,480,482,496,497,498,499,500,502,508,534,560,582,583,584,585,586,588,593,612,618,619,620,621,622,624,638,664,690,716,718,719,720,721,722,724,740,742,752,768,791,794,819,820,821,822,823,825,831,846,863,864,872,898,924,942,943,944,945,946,948,950,963,964,965,966,967,969,976,1002,1028,1054,1080,1106,1107,1108,1109,1110,1111,1113,1132,1158,1184,1210,1230,1231,1232,1233,1234,1236,1251,1252,1253,1254,1255,1257,1262,1267,1268,1269,1270,1271,1273,1294]))
sample=take(ids,data)
idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
runs=[]
for n in idx:
    if runs and runs[-1][1]==n-1:runs[-1][1]=n
    else:runs.append([n,n])
select="select="+"+".join("between(n\\,%d\\,%d)"%tuple(pair) for pair in runs)
decode=call(*command,"-i","onward.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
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
assert take([864,431],data)==ref(864)+ref(431)
for part,frame in enumerate([34,49,480,465,739,722,459,68,791,756,740,742,752,831]):
    lines=[q for q in strip[1:] if int(q.split()[0])!=part]
    payload=data[:length]+(str(len(lines))+"\n"+"\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10

