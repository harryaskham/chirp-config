"""Join all three v12d2 movements. Preserve every packet."""
import subprocess as sp, json
from pathlib import Path
import hashlib
pieces=[(i,360) for i in range(0,2160,360)]+[(i,260) for i in range(2160,4500,260)]
final='firstlight.mp4'
def packets(path,n):
    p=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_packets','-show_data_hash','sha256','-show_entries','stream=codec_name,time_base,duration_ts,nb_frames:packet=pts,dts,duration,data_hash','-of','json',path]))
    v,=p['streams']
    assert v['codec_name']=='h264' and v['time_base']=='1/12288' and v['duration_ts']==512*n
    rows=p['packets']
    assert len(rows)==n and sorted(a['pts'] for a in rows)==list(range(0,n*512,512))
    assert all(a['dts']==(i-2)*512 and a['duration']==512 for i,a in enumerate(rows))
    return [(a['pts']//512-i,a['data_hash']) for i,a in enumerate(rows)]
rows=[]
for i,n in pieces:rows.extend(packets(f'tap-{i}.mp4',n))
manifest="".join(f"file tap-{i}.mp4\nduration {n/24:.6f}\n" for i,n in pieces)
with open("first.ffconcat","x") as f:f.write(manifest)
sp.run(['ffmpeg','-nostdin','-n','-v','error','-threads','1','-f','concat','-safe','1','-auto_convert','0','-i','second.ffconcat','-map','0:v','-c:v','copy','-movie_timescale','48000','-movflags','+faststart',final],check=True)
orig=packets("secondtap.mp4",4500)
print("auto convert",sum(x!=y for x,y in zip(rows,orig)),[(i,x[0],y[0]) for i,(x,y) in enumerate(zip(rows,orig)) if x!=y][:17])
assert packets(final,4500)==rows
with open(final,"rb") as f:print(final,len(rows),Path(final).stat().st_size,hashlib.file_digest(f,'sha256').hexdigest())
