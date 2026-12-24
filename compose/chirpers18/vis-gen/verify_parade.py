"""The Concertina, 06v10. No audio files. Compare raw on-demand pictures with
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
    raw=call(*command,'-i','cavalcade.mp4','-vf','scale=192:108:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
    x=np.frombuffer(raw,np.uint8).reshape(1920,108,192,3)
    changes=np.concatenate([np.abs(np.diff(x[i:i+241].astype("i2"),axis=0)).mean(axis=(1,2,3)) for i in range(0,len(x)-1,240)])
    print('motion min median max',np.percentile(changes,[0,50,100]),'largest',np.argsort(changes)[-4:])
    assert changes.min()>0
    pts=json.loads(call("ffprobe","-v","error","-select_streams","v","-show_frames","-show_entries","frame=pts_time","-of","json","cavalcade.mp4"))['frames']
    assert len(pts)==1920 and all(abs(float(p["pts_time"])-i/31)<1e-6 for i,p in enumerate(pts))
    del changes,raw,x
    sys.exit(0)
data=call('python3','-B','brassband.py')
length=3*1376*768+4*(1504*846+1152*648+1408*792+1280*720+1184*666+1216*684+1024*576)
strip=data[length:].decode().splitlines()
assert len(strip)==546
def take(f,payload):
    return call('./jamboree',*map(str,f),stdin=payload)
ids=[1,2,3,5,6,7,8,9,10,11,15,17,18,19,20,21,24,48,50,54,71,72,73,74,75,82,83,84,85,86,87,97,98,99,100,101,128,129,130,131,132,140,163,164,165,166,167,171,183,223,226,246,247,248,249,250,269,283,284,285,286,287,312,322,323,324,325,326,355,368,369,370,371,372,381,382,383,384,385,398,426,427,428,429,430,441,444,445,446,447,448,449,450,451,452,484,486,487,488,489,490,494,495,496,497,498,501,502,503,504,505,527,562,563,564,565,566,568,569,570,571,572,608,609,610,611,612,613,621,622,623,624,625,656,688,689,690,691,692,699,726,727,728,729,730,742,743,744,745,746,785,801,802,803,804,805,806,816,817,818,819,820,828,848,849,850,851,852,861,862,863,864,865,871,914,924,925,926,927,928,929,930,931,932,957,966,967,968,969,970,981,982,983,984,985,990,991,992,993,994,1000,1015,1016,1017,1018,1019,1042,1043,1044,1045,1046,1048,1049,1050,1051,1052,1078,1079,1080,1081,1082,1086,1129,1151,1152,1153,1154,1155,1172,1215,1238,1239,1240,1241,1242,1258,1266,1267,1268,1269,1270,1288,1289,1290,1291,1292,1301,1311,1312,1313,1314,1315,1328,1329,1330,1331,1332,1344,1387,1430,1438,1439,1440,1441,1442,1446,1447,1448,1449,1450,1473,1486,1487,1488,1489,1490,1513,1514,1515,1516,1517,1522,1523,1524,1525,1526,1528,1529,1530,1531,1532,1559,1568,1569,1570,1571,1572,1602,1607,1645,1678,1679,1680,1681,1682,1686,1687,1688,1689,1690,1716,1717,1718,1719,1720,1731,1734,1735,1736,1737,1738,1753,1754,1755,1756,1757,1774,1776,1777,1778,1779,1780,1808,1809,1810,1811,1812,1817,1821,1822,1823,1824,1825,1860,1871,1872,1873,1874,1875,1884,1885,1886,1887,1888,1892,1893,1894,1895,1896,1901,1902,1903,1904,1905,1908,1909,1910,1911,1912,1916,1917,1918]
assert len(ids)==372
ids=ids[:184] if partid=="first" else ids[184:]
refs={}
def selected():
    idx=sorted(set(i+d for i in ids for d in (-1,0,1)))
    runs=[]
    for n in idx:
        if runs and runs[-1][1]==n-1:runs[-1][1]=n
        else:runs.append([n,n])
    select="select="+"+".join(r"between(n\,%d\,%d)"%tuple(pair) for pair in runs)
    with sp.Popen([*command,"-i","cavalcade.mp4","-vf",select,"-frames:v",str(len(idx)),"-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-"],stdout=sp.PIPE) as proc:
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
        if i in [1607,223,5,5,9,17,8,15,50,87,426,3,19,48,430,24,163,11,171]:
            offset=group.index(i)*2764800
            refs[i]=sample[offset:offset+2764800]
assert next(pictures,None) is None
print('alignment',len(ids),'lag0 worst luma MAE',round(worst,4))
ref=refs.__getitem__
if partid=="last":
    assert take([1607],data)==ref(1607)
    sys.exit(0)
assert take([223,5],data)==ref(223)+ref(5)
for part,frame in enumerate([5,9,17,8,15,50,87,426,3,19,48,430,24,163,11,171]):
    lines=[q for q in strip if int(q.split()[0])!=part]
    payload=data[:length]+("\n".join(lines)+"\n").encode()
    dry=np.frombuffer(take([frame],payload),np.uint8)
    wet=np.frombuffer(ref(frame),np.uint8)
    cnt=int(np.any(dry.reshape(-1,3)!=wet.reshape(-1,3),axis=1).sum())
    print('mute',part,frame,cnt)
    assert cnt>10
# No beads or dragon in the close-up of the first attack.
dry=data[:length]+("\n".join(q for q in strip if int(q.split()[0])!=11)+"\n").encode()
assert take([11],dry)==ref(11)
print("Chips before the dragon at 11 unchanged")
# The player's eyes are still outside the frame at 8.
dry=data[:length]+("\n".join(q for q in strip if int(q.split()[0])!=13)+"\n").encode()
assert take([8],dry)==ref(8)
print("Beam before the tilt up at 8 unchanged")
