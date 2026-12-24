"""The Returning, 10v9. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np
from pathlib import Path

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','bookend.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1200,108,192,3)
changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","bookend.mp4"))['frames']
assert len(pts)==1200 and all(abs(float(p["pts_time"])-i/27)<1e-6 for i,p in enumerate(pts))
del changes,raw,x
data=call('python3','-B','street.py')
length=4*(1376*768*2+sum((1376>>i)*(768>>i)*2 for i in range(4))+560*1019+1248*702+1536*864+1056*594*2+1152*648*3+1136*639+704*396+864*864)+1280*720*3
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./returning',*map(str,f),stdin=payload)
ids=[1,2,7,8,9,11,25,33,34,35,36,37,38,39,43,44,45,46,47,66,67,68,69,70,98,103,104,105,106,107,126,128,158,164,187,188,218,229,248,261,262,263,264,265,269,270,271,272,273,274,275,276,277,278,281,282,283,284,285,308,338,346,347,348,349,350,368,387,398,404,405,428,458,488,501,502,503,504,505,507,508,509,510,511,513,514,515,516,517,518,520,521,522,523,524,548,575,576,577,578,579,608,638,668,698,728,741,742,743,744,745,746,747,748,749,750,753,754,755,756,757,758,759,760,761,762,788,808,809,810,811,812,818,848,878,908,938,968,981,982,983,984,985,986,987,988,989,993,994,995,996,997,998,999,1000,1001,1028,1058,1086,1087,1088,1089,1090,1116,1117,1118,1119,1120,1138,1139,1140,1141,1142,1143,1144,1145,1146,1147,1148,1164,1166,1167,1168,1169,1170,1176,1177,1178,1179,1180,1184,1190,1193,1196,1197,1198]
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
    decode=call(*command,"-i","bookend.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
    full=np.frombuffer(decode,np.uint8).reshape(len(idx),720,1280)
    check=call(*command,'-f','rawvideo','-video_size','1280x720','-pix_fmt','rgb24','-i','-','-pix_fmt','gray','-f','rawvideo','-',stdin=sample)
    for i,img in zip(group,np.frombuffer(check,np.uint8).reshape(-1,720,1280),strict=True):
        j=idx.index(i)
        err=np.abs(full[j-1:j+2].astype("f")-img).mean(axis=(1,2))
        worst=max(worst,float(err[1]))
        assert err.argmin()==1, (i,err)
        if i in [810,404,7,9,1146,39,9,25,8,2,34,11,8,68,164,126,387,187,275,229]:
            offset=group.index(i)*2764800
            refs[i]=sample[offset:offset+2764800]
print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))
ref=refs.__getitem__
assert take([810,404],data)==ref(810)+ref(404)
for part,frame in enumerate([7,9,1146,39,9,25,8,2,34,11,8,68,164,126,387,187,275,229]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert (cnt==0 if part==14 else cnt>10)


import hashlib
last=take([1199],data)
assert last==data[length-2764800:length]
print("raw opening picture = raw ending picture",hashlib.sha256(last).hexdigest())
