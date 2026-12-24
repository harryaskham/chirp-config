"""The Penny Divers, 08v10. No audio files. Compare raw on-demand pictures with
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
    raw=call(*command,'-i','springtide.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
    x=np.frombuffer(raw,np.uint8).reshape(2560,108,192,3)
    changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
    print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
    assert changes.min()>0
    pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","springtide.mp4"))['frames']
    assert len(pts)==2560 and all(abs(float(p["pts_time"])-i/32)<1e-6 for i,p in enumerate(pts))
    del changes,raw,x
    sys.exit(0)
data=call('python3','-B','bather.py')
length=2*3*1376*768+4*(3*1408*792+1440*810+864*864+1248*702+1376*768+1136*639)
assert length==38008896
strip=data[length:].decode().splitlines()
assert len(strip)==472
def take(f,payload):
    return call('./gainer',*map(str,f),stdin=payload)
ids=[1,2,5,6,7,13,19,20,21,25,26,27,35,39,44,45,46,47,49,50,51,52,53,54,56,57,58,62,68,79,96,102,104,105,106,108,109,110,111,114,115,116,117,126,127,128,129,130,138,151,163,164,165,169,174,177,194,196,197,198,199,200,216,217,223,230,254,255,256,257,258,266,267,268,281,302,308,313,318,319,320,321,325,326,327,339,340,341,345,346,347,351,364,365,366,369,370,371,372,373,376,377,378,382,406,407,408,419,420,421,422,425,428,429,430,431,437,446,447,448,463,464,465,479,480,481,494,498,499,500,511,512,513,536,549,550,576,577,578,586,622,628,633,638,639,640,641,684,685,686,689,690,691,692,693,697,702,724,742,744,745,746,748,749,750,751,757,767,768,769,770,798,799,800,814,856,870,883,906,942,948,953,958,959,960,961,965,966,967,985,986,987,1004,1005,1006,1009,1010,1011,1012,1013,1016,1017,1018,1019,1021,1022,1023,1024,1025,1062,1064,1065,1066,1068,1077,1086,1087,1088,1089,1090,1094,1103,1104,1105,1134,1156,1157,1158,1176,1190,1226,1262,1268,1273,1278,1279,1280,1281,1285,1286,1287,1292,1305,1306,1307,1324,1325,1326,1329,1330,1331,1332,1333,1336,1337,1338,1342,1382,1384,1385,1386,1388,1394,1395,1396,1397,1406,1407,1408,1409,1410,1438,1439,1440,1441,1454,1465,1468,1469,1470,1496,1510,1535,1536,1537,1546,1582,1588,1593,1598,1599,1600,1601,1607,1644,1645,1646,1647,1648,1649,1650,1651,1652,1653,1657,1662,1702,1705,1708,1717,1727,1740,1741,1742,1743,1744,1745,1746,1747,1749,1774,1791,1792,1793,1802,1805,1806,1807,1816,1830,1866,1902,1908,1913,1918,1919,1920,1921,1964,1965,1968,1969,1970,1971,1972,1973,1977,1982,2022,2025,2028,2037,2047,2048,2049,2050,2060,2061,2062,2065,2066,2067,2094,2116,2136,2150,2170,2186,2209,2222,2228,2233,2238,2239,2240,2241,2284,2285,2289,2290,2291,2292,2293,2297,2302,2303,2304,2305,2342,2345,2348,2349,2357,2367,2411,2414,2441,2456,2462,2470,2475,2479,2480,2481,2482,2486,2490,2491,2492,2496,2504,2506,2516,2526,2539,2540,2541,2542,2548,2553,2557,2558]
assert len(ids)==422
ids=ids[:211] if partid=="first" else ids[211:]
probe=[54,1024,47,49,1019,39,27,217,169,68,44,13,35,25,138,164]
refs={}
def selected():
    idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
    runs=[]
    for n in idx:
        if runs and runs[-1][1]==n-1:runs[-1][1]=n
        else:runs.append([n,n])
    select="select="+"+".join(r"between(n\,%d\,%d)"%tuple(pair) for pair in runs)
    with sp.Popen([*command,"-i","springtide.mp4","-vf",select,"-frames:v",str(len(idx)),"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-"],stdout=sp.PIPE) as proc:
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
