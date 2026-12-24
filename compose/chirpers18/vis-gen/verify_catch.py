"""The Catch, 04v10. No audio files. Compare raw on-demand pictures with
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
    raw=call(*command,'-i','circus.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
    x=np.frombuffer(raw,np.uint8).reshape(2240,108,192,3)
    changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
    print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
    assert changes.min()>0
    pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","circus.mp4"))['frames']
    assert len(pts)==2240 and all(abs(float(p["pts_time"])-i/28)<1e-6 for i,p in enumerate(pts))
    del changes,raw,x
    sys.exit(0)
data=call('python3','-B','fair.py')
length=3*1376*768+4*(1536*864+2*1440*810+3*1328*747+1376*774)
strip=data[length:].decode().splitlines()
assert len(strip)==677
def take(f,payload):
    return call('./limelight',*map(str,f),stdin=payload)
ids=[1,2,3,5,6,8,14,16,17,22,23,34,35,38,44,48,55,56,84,95,122,127,134,138,139,140,141,142,145,173,187,193,212,222,223,224,225,226,251,290,298,299,300,301,302,329,368,407,446,447,448,449,450,458,459,460,461,462,485,524,563,602,641,670,671,672,673,674,675,676,680,690,700,702,706,719,758,778,779,780,781,782,797,836,875,894,895,896,897,898,914,936,937,938,939,940,941,942,943,944,945,946,947,950,951,952,953,954,985,992,1031,1070,1098,1099,1100,1101,1102,1109,1110,1111,1112,1113,1114,1115,1116,1117,1118,1119,1120,1121,1122,1148,1187,1226,1256,1257,1258,1259,1260,1261,1262,1265,1304,1312,1313,1314,1315,1316,1342,1343,1344,1345,1346,1382,1421,1460,1499,1538,1566,1567,1568,1569,1570,1576,1577,1578,1579,1580,1581,1582,1616,1655,1694,1733,1772,1778,1779,1780,1781,1782,1790,1791,1792,1793,1794,1811,1832,1833,1834,1835,1836,1850,1870,1871,1872,1873,1874,1886,1887,1888,1889,1890,1893,1894,1895,1896,1897,1898,1899,1900,1901,1902,1928,1938,1939,1940,1941,1942,1957,1967,2006,2014,2015,2016,2017,2018,2030,2031,2032,2033,2034,2035,2036,2037,2038,2039,2045,2046,2047,2048,2049,2050,2051,2052,2053,2054,2084,2098,2099,2100,2101,2102,2118,2119,2120,2121,2122,2123,2132,2133,2134,2135,2136,2162,2164,2178,2179,2180,2181,2182,2193,2194,2195,2196,2197,2201,2216,2217,2218,2219,2220,2237,2238]
assert len(ids)==283
ids=ids[:144] if partid=="first" else ids[144:]
refs={}
def selected():
    idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
    runs=[]
    for n in idx:
        if runs and runs[-1][1]==n-1:runs[-1][1]=n
        else:runs.append([n,n])
    select="select="+"+".join(r"between(n\,%d\,%d)"%tuple(pair) for pair in runs)
    with sp.Popen([*command,"-i","circus.mp4","-vf",select,"-frames:v",str(len(idx)),"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-"],stdout=sp.PIPE) as proc:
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
        if i in [1792,223,5,34,84,6,44,8,35,145,3,23,22,14,16,55,122,38,48,142]:
            offset=group.index(i)*2764800
            refs[i]=sample[offset:offset+2764800]
assert next(pictures,None) is None
print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))
ref=refs.__getitem__
if partid=="last":
    assert take([1792],data)==ref(1792)
    sys.exit(0)
assert take([223,5],data)==ref(223)+ref(5)
for part,frame in enumerate([5,34,84,6,44,8,35,145,3,23,22,14,16,55,122,38,48,142]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10
