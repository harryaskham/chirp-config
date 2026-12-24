"""The Horse Painter, 05v10. No audio files. Compare raw on-demand pictures with
the film and with each score control removed independently."""
import subprocess as sp
import json,sys
partid=sys.argv[1]
assert partid in ("motion","first","last")
import numpy as np

def call(*args,stdin=None):
    return sp.check_output(args,input=stdin)

command=['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-filter_threads','1']
if partid=="motion":
    raw=call(*command,'-i','brushstroke.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
    x=np.frombuffer(raw,np.uint8).reshape(1800,108,192,3)
    changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
    print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
    assert changes.min()>0
    pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","brushstroke.mp4"))['frames']
    assert len(pts)==1800 and all(abs(float(p["pts_time"])-i/33)<1e-6 for i,p in enumerate(pts))
    del changes,raw,x
    sys.exit(0)
data=call('python3','-B','hoghair.py')
length=3*1376*768+4*(1504*846+1536*864+1344*756+1200*675+1328*747)
strip=data[length:].decode().splitlines()
assert len(strip)==351
def take(f,payload):
    return call('./willow',*map(str,f),stdin=payload)
ids=[1,2,3,5,6,8,10,11,21,36,37,38,39,40,42,44,47,48,49,50,51,71,72,73,74,75,77,109,110,111,112,113,116,126,127,128,129,130,137,138,139,140,141,143,154,155,156,157,158,174,175,176,177,178,191,192,193,194,195,209,212,213,214,215,216,223,229,230,231,232,233,242,246,247,248,249,250,275,287,288,289,290,291,308,341,348,349,350,351,352,374,407,440,456,457,458,459,460,461,462,463,464,473,475,476,477,478,479,491,494,495,496,497,498,506,519,520,521,522,523,539,540,572,590,605,638,647,648,649,650,651,671,676,677,678,679,680,691,692,693,694,695,696,697,698,699,700,704,718,719,720,721,722,723,737,770,791,803,813,836,869,902,922,923,924,925,926,935,942,943,944,945,946,968,1001,1030,1031,1032,1033,1034,1067,1075,1076,1077,1078,1079,1100,1133,1134,1135,1136,1137,1138,1153,1154,1155,1156,1157,1166,1199,1210,1211,1212,1213,1214,1231,1232,1233,1234,1235,1265,1298,1331,1344,1345,1346,1347,1348,1364,1378,1379,1380,1381,1382,1384,1385,1386,1387,1388,1397,1398,1399,1400,1401,1430,1439,1440,1441,1442,1443,1463,1487,1488,1489,1490,1491,1496,1498,1499,1500,1501,1502,1512,1513,1514,1515,1516,1529,1532,1533,1534,1535,1536,1562,1595,1607,1615,1616,1617,1618,1619,1628,1661,1694,1720,1721,1722,1723,1724,1727,1750,1751,1752,1753,1754,1760,1773,1774,1775,1776,1777,1793,1796,1797,1798]
assert len(ids)==295
ids=ids[:161] if partid=="first" else ids[161:]
refs={}
def selected():
    idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
    runs=[]
    for n in idx:
        if runs and runs[-1][1]==n-1:runs[-1][1]=n
        else:runs.append([n,n])
    select="select="+"+".join(r"between(n\,%d\,%d)"%tuple(pair) for pair in runs)
    with sp.Popen([*command,"-i","brushstroke.mp4","-vf",select,"-frames:v",str(len(idx)),"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-"],stdout=sp.PIPE) as proc:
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
for start in range(0,len(ids),32):
    group=ids[start:start+32]
    sample=take(group,data)
    check=call(*command,'-f','rawvideo','-video_size','1280x720','-pix_fmt','rgb24','-i','-','-pix_fmt','gray','-f','rawvideo','-',stdin=sample)
    for i,img in zip(group,np.frombuffer(check,np.uint8).reshape(-1,720,1280),strict=True):
        frame,full=next(pictures)
        assert frame==i
        err=np.abs(full.astype("f")-img).mean(axis=(1,2))
        worst=max(worst,float(err[1]))
        assert err.argmin()==1, (i,err)
        if i in [1607,223,5,8,42,21,6,540,813,308,349,143,10,116,590,723,791,491]:
            offset=group.index(i)*2764800
            refs[i]=sample[offset:offset+2764800]
assert next(pictures,None) is None
print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))
ref=refs.__getitem__
if partid=="last":
    assert take([1607],data)==ref(1607)
    sys.exit(0)
assert take([223,5],data)==ref(223)+ref(5)
for part,frame in enumerate([42,21,6,540,813,308,349,143,10,116,590,723,791,491]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10

# The first chords only modulate the pigment; the unpainted wash is still
# monochrome at frame eight. Keep the negative alongside the coloured shot.
dry=data[:length]+("\n".join(q for q in strip if int(q.split()[0])!=5)+"\n").encode()
assert take([8],dry)==ref(8)
print("Bank before pigment at 8 unchanged")
