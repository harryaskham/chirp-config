"""The Projectionist, 10v10. No audio files. Compare raw on-demand pictures with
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
    raw=call(*command,'-i','upperdeck.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
    x=np.frombuffer(raw,np.uint8).reshape(2160,108,192,3)
    changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
    print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
    assert changes.min()>0
    pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","upperdeck.mp4"))['frames']
    assert len(pts)==2160 and all(abs(float(p["pts_time"])-i/27)<1e-6 for i,p in enumerate(pts))
    del changes,raw,x
    sys.exit(0)
import hashlib
data=call('python3','-B','splicer.py')
length=3*1584*672+4*(sum(w*w*9//16 for w in [1376,1216,1280,1440,1376,1216])+560*1019+1248*702+848*1264)+2*1280*720*3
assert length==42323520
strip=data[length:].decode().splitlines()
assert len(strip)==466
def take(f,payload):
    return call('./nitrate',*map(str,f),stdin=payload)


ends=length-848*1264*4
edge=data[ends-5529600:ends]
assert take([0,2159],data)==edge
print("boundary",hashlib.sha256(edge[:2764800]).hexdigest(),hashlib.sha256(edge[2764800:]).hexdigest())

ids=[1,2,3,4,5,7,8,9,22,23,24,38,44,45,46,51,52,53,54,67,68,69,87,91,92,93,101,104,105,106,124,125,126,134,135,136,140,143,164,187,200,202,203,204,205,206,207,211,216,223,224,225,226,239,240,241,249,251,267,274,275,276,284,285,286,289,295,296,297,304,306,307,308,309,318,344,345,346,374,375,376,400,401,402,403,416,479,480,481,514,515,516,524,525,526,528,535,536,537,547,548,549,584,585,586,603,677,694,695,696,702,712,713,716,717,718,719,720,721,737,753,754,755,756,764,765,766,775,776,777,787,788,789,800,824,825,826,834,854,855,856,869,871,880,881,882,897,903,959,960,961,978,994,995,996,1004,1005,1006,1015,1016,1017,1027,1028,1029,1064,1065,1066,1074,1123,1162,1163,1164,1177,1178,1179,1198,1199,1200,1201,1222,1223,1224,1230,1231,1232,1234,1235,1236,1238,1242,1243,1244,1288,1289,1290,1291,1307,1308,1309,1311,1327,1328,1329,1340,1341,1342,1434,1439,1440,1441,1454,1455,1456,1462,1463,1464,1468,1469,1470,1474,1475,1476,1478,1479,1480,1481,1482,1483,1499,1500,1501,1509,1510,1511,1522,1523,1524,1529,1536,1537,1538,1559,1560,1561,1572,1573,1574,1575,1576,1600,1601,1602,1604,1607,1679,1680,1681,1687,1688,1689,1702,1703,1704,1707,1708,1709,1710,1711,1712,1714,1715,1716,1719,1720,1721,1732,1733,1734,1742,1743,1744,1749,1754,1755,1756,1769,1770,1771,1792,1793,1794,1805,1806,1807,1839,1882,1883,1884,1904,1905,1906,1917,1919,1920,1921,1942,1943,1944,1946,1947,1948,1954,1955,1956,1958,1959,1960,1964,1965,1966,2015,2024,2025,2026,2039,2040,2041,2042,2047,2048,2049,2059,2072,2077,2078,2079,2086,2092,2093,2094,2099,2100,2101,2104,2105,2106,2121,2127,2128,2129,2136,2137,2138,2139,2143,2147,2148,2149,2152,2153,2155,2156,2157,2158]
assert len(ids)==364
ids=ids[:168] if partid=="first" else ids[168:]
probe=[143,51,8,211,251,289,267,249,216,346,125,306,897,318,164,187,871,403]
refs={}
def selected():
    idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
    runs=[]
    for n in idx:
        if runs and runs[-1][1]==n-1:runs[-1][1]=n
        else:runs.append([n,n])
    select="select="+"+".join(r"between(n\,%d\,%d)"%tuple(pair) for pair in runs)
    with sp.Popen([*command,"-i","upperdeck.mp4","-vf",select,"-frames:v",str(len(idx)),"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-"],stdout=sp.PIPE) as proc:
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
        if i in [1607,223,7,101,*probe]:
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
    if part==13:
        # Earlier Box: the projector hasn't come into view.
        assert take([101],payload)==ref(101)
