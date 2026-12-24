"""The Wash Line, 09v10. No audio files. Compare raw on-demand pictures with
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
    raw=call(*command,'-i','highwire.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
    x=np.frombuffer(raw,np.uint8).reshape(2400,108,192,3)
    changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
    print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
    assert changes.min()>0
    pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","highwire.mp4"))['frames']
    assert len(pts)==2400 and all(abs(float(p["pts_time"])-2*i/59)<1e-6 for i,p in enumerate(pts))
    del changes,raw,x
    sys.exit(0)
data=call('python3','-B','hems.py')
length=3*1584*672+4*(2*1536*864+1440*810+1248*702+2*1376*774+6*992*688+1216*684)
assert length==50207232
strip=data[length:].decode().splitlines()
assert len(strip)==568
def take(f,payload):
    return call('./kites',*map(str,f),stdin=payload)
ids=[1,2,3,7,14,16,24,33,40,45,46,47,48,49,50,52,53,55,56,57,58,59,61,62,63,66,67,71,72,73,75,76,77,78,79,80,81,82,83,84,109,111,121,122,123,139,140,141,144,145,154,155,156,157,158,159,166,175,191,192,193,210,223,239,240,241,242,243,295,296,297,315,318,355,361,362,363,395,396,397,479,480,481,528,532,601,602,603,618,634,635,636,639,644,645,646,692,719,720,721,725,728,729,730,742,743,744,750,752,754,755,756,759,760,761,763,781,785,786,787,791,796,799,800,801,802,807,808,809,815,852,856,906,934,935,936,944,951,959,960,961,1073,1133,1164,1165,1166,1199,1200,1201,1260,1261,1262,1271,1272,1273,1276,1284,1285,1289,1290,1291,1301,1302,1303,1304,1340,1384,1413,1423,1439,1440,1441,1481,1500,1501,1502,1511,1512,1513,1529,1530,1531,1539,1541,1542,1543,1556,1567,1568,1569,1578,1579,1580,1582,1599,1607,1624,1631,1632,1633,1659,1679,1680,1681,1682,1683,1699,1721,1740,1741,1742,1751,1752,1753,1769,1770,1771,1781,1782,1783,1801,1802,1803,1807,1808,1809,1810,1816,1818,1819,1820,1831,1832,1833,1837,1838,1839,1845,1846,1847,1849,1856,1857,1858,1871,1872,1873,1903,1919,1920,1921,1948,1959,1971,1980,1981,1982,1991,1992,1993,2002,2009,2010,2011,2021,2022,2023,2029,2041,2042,2043,2044,2047,2048,2049,2050,2051,2058,2059,2060,2061,2077,2078,2079,2085,2086,2087,2096,2097,2098,2111,2112,2113,2114,2119,2120,2121,2122,2130,2131,2132,2133,2143,2159,2160,2161,2162,2163,2168,2199,2201,2220,2221,2222,2226,2231,2232,2233,2234,2249,2250,2251,2261,2271,2272,2273,2280,2281,2282,2283,2284,2287,2288,2289,2304,2305,2306,2317,2318,2319,2325,2326,2327,2338,2343,2344,2345,2351,2352,2353,2371,2397,2398]
assert len(ids)==353
ids=ids[:165] if partid=="first" else ids[165:]
probe=[7,1276,59,109,79,67,53,33,58,166,16,145,48,355]
refs={}
def selected():
    idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
    runs=[]
    for n in idx:
        if runs and runs[-1][1]==n-1:runs[-1][1]=n
        else:runs.append([n,n])
    select="select="+"+".join(r"between(n\,%d\,%d)"%tuple(pair) for pair in runs)
    with sp.Popen([*command,"-i","highwire.mp4","-vf",select,"-frames:v",str(len(idx)),"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-"],stdout=sp.PIPE) as proc:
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
        if i in [1607,223,7,24,*probe]:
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
    if part==11:
        # On the earlier Shoe the lens stays centred on the eye:
        # wire and paws are both outside the shot.
        assert take([24],payload)==ref(24)
