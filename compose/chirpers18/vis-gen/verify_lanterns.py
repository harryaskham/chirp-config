"""The Kite String, 03v10. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','windward.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1350,108,192,3)
changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","windward.mp4"))['frames']
assert len(pts)==1350 and all(abs(float(p["pts_time"])-i/25)<1e-6 for i,p in enumerate(pts))
del changes,raw,x
data=call('python3','-B','sentinel.py')
length=2764800+3*1376*768+4*((1616**2+1344**2+1280**2+1216**2+704**2)*9//16)
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./luff',*map(str,f),stdin=payload)
ids=[1,2,3,6,7,8,9,10,29,38,41,48,51,52,53,54,55,62,75,97,98,121,144,156,157,158,159,160,161,167,190,198,213,231,232,233,234,235,236,256,257,258,259,260,268,269,270,271,272,282,305,314,328,330,351,370,371,372,373,374,379,381,382,383,384,385,396,397,398,399,400,403,404,405,406,407,411,420,421,422,423,424,443,466,489,512,524,525,526,527,528,535,538,539,540,541,542,543,546,547,548,549,550,554,555,556,557,558,581,604,627,633,650,673,687,688,689,690,691,692,693,696,703,704,705,706,707,719,720,721,722,723,724,726,727,728,729,730,742,765,788,808,809,810,811,812,813,814,815,816,817,824,825,826,827,828,831,832,833,834,835,846,847,848,849,850,854,855,856,857,858,880,903,926,949,956,957,958,959,960,972,981,982,983,984,985,995,1018,1041,1064,1078,1079,1080,1081,1082,1087,1110,1131,1132,1133,1134,1135,1154,1155,1156,1157,1158,1170,1171,1172,1173,1174,1176,1177,1178,1179,1180,1202,1225,1248,1271,1294,1313,1314,1315,1316,1317,1326,1327,1328,1329,1330,1346,1347,1348]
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
    decode=call(*command,"-i","windward.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
    full=np.frombuffer(decode,np.uint8).reshape(len(idx),720,1280)
    check=call(*command,'-f','rawvideo','-video_size','1280x720','-pix_fmt','rgb24','-i','-','-pix_fmt','gray','-f','rawvideo','-',stdin=sample)
    for i,img in zip(group,np.frombuffer(check,np.uint8).reshape(-1,720,1280),strict=True):
        j=idx.index(i)
        err=np.abs(full[j-1:j+2].astype("f")-img).mean(axis=(1,2))
        worst=max(worst,float(err[1]))
        assert err.argmin()==1, (i,err)
        if i in [1080,269,48,541,404,314,161,198,62,41,97,330,385,379,633,411]:
            offset=group.index(i)*2764800
            refs[i]=sample[offset:offset+2764800]
print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))
ref=refs.__getitem__
assert take([1080,269],data)==ref(1080)+ref(269)
for part,frame in enumerate([48,541,404,314,161,198,62,41,97,330,385,379,633,411]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10


import hashlib
last=take([0],data)
assert last==data[:2764800]
print("raw first = Lanczos-upscaled Southern Deep raw last",hashlib.sha256(last).hexdigest())
