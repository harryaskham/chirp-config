"""The Early Shadow, 02v11. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json
import numpy as np

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
raw=call(*command,'-i','halfpedal.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
x=np.frombuffer(raw,np.uint8).reshape(1200,108,192,3)
changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
assert changes.min()>0
pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","halfpedal.mp4"))['frames']
assert len(pts)==1200 and all(abs(float(p["pts_time"])-i/28)<1e-6 for i,p in enumerate(pts))
del changes,raw,x
data=call('python3','-B','kerb.py')
length=3*1376*768+4*((1408**2+1584**2+2*1216**2)*9//16+848*1264)
strip=data[length:].decode().splitlines()
assert len(strip)>40
def take(f,payload):
    return call('./halfway',*map(str,f),stdin=payload)
ids=[1,2,3,4,5,7,10,16,21,22,23,24,25,26,27,33,34,35,36,37,43,47,49,51,52,53,54,55,71,78,84,87,92,93,115,137,159,181,203,223,224,225,226,227,247,248,249,250,251,253,255,256,257,258,259,262,269,276,277,278,279,280,291,292,293,294,295,298,299,300,301,302,313,335,357,363,364,365,366,367,370,371,372,373,374,379,386,387,388,389,390,401,423,445,463,464,465,466,467,489,495,496,497,498,499,502,503,504,505,506,511,531,532,533,534,535,555,577,598,599,600,601,602,603,604,605,606,607,621,626,627,628,629,630,643,665,687,703,704,705,706,707,709,724,725,726,727,728,731,732,733,734,735,752,753,754,755,756,775,797,819,833,834,835,836,837,841,843,844,845,846,847,863,866,867,868,869,870,885,898,899,900,901,902,907,929,943,944,945,946,947,951,960,961,962,963,964,967,968,969,970,971,973,981,982,983,984,985,986,987,995,1017,1039,1047,1048,1049,1050,1051,1061,1083,1096,1097,1098,1099,1100,1105,1116,1117,1118,1119,1120,1127,1149,1151,1152,1153,1154,1155,1171,1176,1177,1178,1179,1180,1193,1197,1198]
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
    decode=call(*command,"-i","halfpedal.mp4","-vf",select,"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-")
    full=np.frombuffer(decode,np.uint8).reshape(len(idx),720,1280)
    check=call(*command,'-f','rawvideo','-video_size','1280x720','-pix_fmt','rgb24','-i','-','-pix_fmt','gray','-f','rawvideo','-',stdin=sample)
    for i,img in zip(group,np.frombuffer(check,np.uint8).reshape(-1,720,1280),strict=True):
        j=idx.index(i)
        err=np.abs(full[j-1:j+2].astype("f")-img).mean(axis=(1,2))
        worst=max(worst,float(err[1]))
        assert err.argmin()==1, (i,err)
        if i in [900,299,7,16,92,249,247,115,87,43,3,26,33,10,4,84,262,47,373,374,78,253]:
            offset=group.index(i)*2764800
            refs[i]=sample[offset:offset+2764800]
print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))
ref=refs.__getitem__
assert take([900,299],data)==ref(900)+ref(299)
for part,frame in enumerate([7,16,92,249,247,115,87,43,3,26,33,10,4,84,262,47,373,374,78,253]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10
