"""Second tap 01v12d2. Compare raw and decoded, isolate individual controls."""
import subprocess as sp
import json,sys
partid=sys.argv[1]
assert partid in ("motion","0","1","2","3","4")
import numpy as np

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
if partid=="motion":
    raw=call(*command,'-i','firstlight.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
    x=np.frombuffer(raw,np.uint8).reshape(4500,108,192,3)
    changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
    print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
    for i in [1080,2160]:print("seam",i,changes[i-3:i+2])
    assert changes.min()>0
    pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","firstlight.mp4"))['frames']
    assert len(pts)==4500 and all(abs(float(p["pts_time"])-i/24)<1e-6 for i,p in enumerate(pts))
    del changes,raw,x
    sys.exit(0)
import hashlib

import os
part=int(partid)
kind=min(part,2)
start0=[0,1080,2160][kind]
first,last=[(0,1080),(1080,2160),(2160,2940),(2940,3720),(3720,4500)][part]
loaders=['loans','refire','operatorline']
exe=['./vellum','./duplex','./nightline'][kind]
data=call('python3','-B',loaders[kind]+'.py')
if kind==0:
    head,body=data.split(b'\n',1)
    notes=body.split(b'\n',int(head))
    plates=notes.pop()
    strip=[n.decode() for n in notes]
    assert len(strip)==290
elif kind==1:
    length=6*1376*768+4*((1360**2+1408**2+1024**2+2*1216**2)*9//16+1536*576+1376*768*2)+1280*720*3
    strip=data[length:].decode().splitlines()
    assert len(strip)==304
else:
    length=1280*720*3+3*(1376*768*2+1584*672)+4*(848*1264+sum(w*(w*9//16) for w in (1472,1408,1536,1344,1464,1216,704,1584,1216,1408,1376,1280)))
    strip=data[length:].decode().splitlines()
    assert len(strip)==643
print("input",len(data),len(strip))
def take(ids,payload):
    return call(exe,*[str(i-start0) for i in ids],stdin=payload)
probe=[[2,27,109,118,278,221,412,253,184,183,385,19,162,388,664],
       [181,751,193,167,196,190,856,756,183,182,205,115,861,747,204],
       [266,272,283,363,376,273,238,315,274,255,385,295,233,250,295],[],[]][part]
control=[n+start0 for n in probe]
points=[151000000,953000000,1029375000,1723500000,1750250000,1830125000,2753000000,3541250000,3966250000,4001000000,4153000000,4229375000,4353750000,4950250000,5753750000,5829375000,7201000000,7353000000,7429375000,7541250000,7553750000,7966250000,8953750000,9029375000,9153000000,9600000000,9723500000,10553000000,10629375000,11350250000,12153750000,12229375000,12802250000,12923500000,13753000000,13829375000,14550250000,15201000000,15353750000,15429375000,15553000000,16101000000,16151000000,16267625000,16351000000,16426000000,16953000000,17141250000,17566250000,17676000000,17787750000,17867625000,17950250000,18025250000,18553750000,18741250000,19166250000,19200000000,20001000000,20153000000,20229375000,20341250000,20353750000,20693750000,20766250000,20923500000,20950250000,21030125000,21141250000,21566250000,21753750000,21829375000,23353000000,23429375000,24801000000,24953750000,25029375000,25153000000,25493750000,25602250000,26389250000,26553000000,26629375000,27201000000,27387750000,27403000000,27467625000,27550250000,27700250000,28136000000,28153750000,28341250000,28353000000,28503000000,28936000000,28941250000,28951000000,29301000000,29736000000,29753000000,30103750000,30725125000,30900250000,31336000000,31703000000,33750250000,34119500000,34322750000,34394250000,34553750000,34629375000,34741250000,35202250000,35277250000,35341250000,36950250000,37753750000,37829375000,38551000000,40000000000]
boundaries=[*range(0,2160,360),*range(2160,4500,260),4500]
marks=set(control+list(range(first,last,13))+[first+11,last-22])
for j in [*boundaries,*[round(p*11.25/1e8) for p in points],2170,2226,2242,3345,3972,4497]:
    marks.update([j-1,j,j+1])
ids=sorted(n for n in marks if first<=n<last and 0<n<4499)
order=[ids[-1],ids[0]]
control2=control.copy()
control.extend(order)
refs={}
def selected():
    idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
    runs=[]
    for n in idx:
        if runs and runs[-1][1]==n-1:runs[-1][1]=n
        else:runs.append([n,n])
    select="select="+"+".join(r"between(n\,%d\,%d)"%tuple(pair) for pair in runs)
    with sp.Popen([*command,"-i","firstlight.mp4","-vf",select,"-frames:v",str(len(idx)),"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-"],stdout=sp.PIPE) as proc:
        ring={}
        for n in idx:
            ring[n]=np.frombuffer(proc.stdout.read(720*1280),np.uint8).reshape(720,1280)
            if n-1 in ids:
                yield n-1,np.stack([ring[n-2],ring[n-1],ring[n]])
            for old in list(ring):
                if old<=n-2:del ring[old]
        assert proc.stdout.read()==b"" and proc.wait()==0
pictures=selected()
worst=0
for start in range(0,len(ids),19):
    group=ids[start:start+19]
    sample=take(group,data)
    check=call(*command,'-f','rawvideo','-video_size','1280x720','-pix_fmt','rgb24','-i','-','-pix_fmt','gray','-f','rawvideo','-',stdin=sample)
    for i,img in zip(group,np.frombuffer(check,np.uint8).reshape(-1,720,1280),strict=True):
        frame,full=next(pictures)
        assert frame==i
        err=np.abs(full.astype("f")-img).mean(axis=(1,2))
        worst=max(worst,float(err[1]))
        assert err.argmin()==1, (i,err)
        if i in control:
            offset=group.index(i)*2764800
            refs[i]=sample[offset:offset+2764800]
assert next(pictures,None) is None
print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))

assert take(order,data)==b''.join(refs[i] for i in order)
for part,frame in enumerate(control2):
    lines=[q for q in strip if int(q.split()[0])!=part]
    if kind==0:payload=(str(len(lines))+"\n"+"\n".join(lines)+"\n").encode()+plates
    elif kind==1:payload=data[:length]+("\n".join(lines)+"\n").encode()
    else:
        payload=data
        os.environ['MUTE']=str(part)
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(refs[frame],np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print("mute",part,frame,cnt)
    assert cnt>10
