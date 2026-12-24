"""The Third Hand, 07v10. No audio files. Compare raw on-demand pictures with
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
    raw=call(*command,'-i','voluntary.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
    x=np.frombuffer(raw,np.uint8).reshape(1920,108,192,3)
    changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
    print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
    assert changes.min()>0
    pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","voluntary.mp4"))['frames']
    assert len(pts)==1920 and all(abs(float(p["pts_time"])-i/34)<1e-6 for i,p in enumerate(pts))
    del changes,raw,x
    sys.exit(0)
data=call('python3','-B','vesper.py')
length=3*1376*768+4*(2*1440*810+1408*792+3*1120*630+1216*684+1024*576+1280*720)
assert length==34801920
strip=data[length:].decode().splitlines()
assert len(strip)==403
def take(f,payload):
    return call('./nocturne',*map(str,f),stdin=payload)
ids=[1,2,7,10,11,14,23,29,30,31,32,33,54,63,64,91,95,98,100,101,102,103,104,105,106,110,112,113,114,115,116,117,121,122,123,124,125,126,131,142,151,186,195,202,203,204,205,206,223,230,248,274,286,293,318,319,320,321,322,328,332,342,362,368,387,391,406,407,408,409,410,435,438,439,440,441,442,450,483,494,511,533,538,545,555,556,557,558,559,571,577,578,579,580,581,582,588,589,590,591,592,593,594,595,596,597,601,608,609,610,611,612,613,614,623,626,668,670,690,714,721,723,724,725,726,727,743,744,758,762,800,802,814,815,816,817,818,822,829,833,846,867,890,919,934,943,944,945,946,947,961,966,978,1002,1018,1019,1020,1021,1022,1044,1051,1066,1107,1110,1111,1133,1134,1135,1136,1137,1144,1154,1163,1171,1198,1222,1223,1224,1225,1226,1231,1242,1244,1280,1286,1291,1302,1330,1347,1374,1388,1418,1426,1427,1428,1429,1430,1439,1441,1451,1452,1453,1454,1455,1461,1462,1463,1464,1465,1469,1470,1471,1472,1473,1480,1494,1506,1508,1514,1515,1516,1517,1518,1520,1525,1526,1527,1528,1529,1530,1531,1532,1533,1538,1539,1540,1541,1542,1549,1550,1557,1575,1585,1586,1587,1588,1589,1594,1602,1607,1616,1628,1630,1631,1632,1633,1634,1638,1641,1643,1646,1647,1648,1649,1650,1670,1673,1682,1684,1689,1695,1700,1718,1726,1733,1734,1736,1754,1755,1756,1757,1758,1770,1804,1814,1820,1823,1834,1835,1836,1837,1838,1854,1858,1866,1867,1868,1869,1870,1883,1899,1909,1917,1918]
assert len(ids)==304
ids=ids[:150] if partid=="first" else ids[150:]
probe=[95,7,11,117,328,29,33,131,14,64,105,100,110]
refs={}
def selected():
    idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
    runs=[]
    for n in idx:
        if runs and runs[-1][1]==n-1:runs[-1][1]=n
        else:runs.append([n,n])
    select="select="+"+".join(r"between(n\,%d\,%d)"%tuple(pair) for pair in runs)
    with sp.Popen([*command,"-i","voluntary.mp4","-vf",select,"-frames:v",str(len(idx)),"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-"],stdout=sp.PIPE) as proc:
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
        if i in [1607,223,7,*probe]:
            offset=group.index(i)*2764800
            refs[i]=sample[offset:offset+2764800]
assert next(pictures,None) is None
print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))
ref=refs.__getitem__
if partid=="last":
    assert take([1607],data)==ref(1607)
    sys.exit(0)
assert take([223,7],data)==ref(223)+ref(7)
for part,frame in enumerate(probe):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10
