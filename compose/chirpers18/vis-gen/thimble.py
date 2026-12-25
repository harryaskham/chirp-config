"""The last passenger · Green Again 10v12d2. Composite the original street behind the miniature.
No audio. Times are integer exposures in the 27fps song, not the album timeline."""
from pathlib import Path
from PIL import Image,ImageFilter,ImageChops,ImageDraw,ImageEnhance,ImageStat
import math,sys,os,subprocess as sp,json,hashlib
import numpy as np
from math import cos,sin,pi
src=Path("passenger")
out=Path("thimble");out.mkdir(mode=0o700)
def read(p):return json.loads(p.read_text())
trace=read(src/"register.json")
assert trace==read(Path("goodbye2/register.json"))
assert [r[0] for r in trace]==list(range(2316,2455))
q=read(Path("greenlift.json"))
im=Image.open("art/parade.jpg").convert("RGB")
warm=Image.open("art/backwater.jpg").convert("RGB")
w,h=768,432
def light(x):return max(0,min(1,x))
def s(l,r,t):
    k=light((t-l)/(r-l))
    return k*k*(3-2*k)
def pos(t,l,r):
    return .5-.5*cos(pi*light((t-l)/(r-l)))
def crop(o,x,y,size,blur):
    assert x>=0 and x+size<=o.width and y>=0 and y+size*9/16<=o.height
    return o.resize((w,h),Image.Resampling.BICUBIC,box=(x,y,x+size,y+size*9/16)).filter(ImageFilter.GaussianBlur(blur))
yy,xx=np.mgrid[:h,:w].astype('f')
vignette=1-.092*((yy-h/2)/(h/2))**2-.126*((xx-w/2)/(w/2))**2
tints=np.array([1.01,.978,.97],dtype='f')
def street(n,t,door,lift,push):
    track=pos(t,14847,15442)
    back=pos(t,15462,15646)
    slide=track-.48*back
    x=101+317*slide+155*push
    y=70-46*lift+37*back+83*push
    size=963-357*push-80*back
    a=crop(im,x,y,size,1.77+7.19*push+.94*back)
    b=crop(warm,96+224*slide+129*push,y,874-287*push,2.68+8*push)
    sky=Image.blend(b,a,.92-.138*push)
    sparks=Image.new("RGB",(w,h));draw=ImageDraw.Draw(sparks)
    for i in range(39):
        x=(85.4*i-304*slide-87*push+31)%846-39
        y=239+41*sin(i*1.7)+37*lift+99*push-25*back
        r=1.663+2.94*sin(i*3.71)**2+1.72*push
        draw.ellipse((x-r,y-r,x+r,y+r),fill=(216,117,47) if i%4 else (77,113,155))
    sky=ImageChops.add(sky,sparks.filter(ImageFilter.GaussianBlur(2.86+push*2.55)))
    sky=ImageEnhance.Brightness(sky).enhance(.952-.114*door)
    return sky
def develop(row):
    n,t,_,_,hook,foot,door,lift,push=row
    a=Image.open(src/f"{n}.png")
    assert a.size==(w,h) and a.mode=='RGBA'
    if t>15343:assert math.dist(hook,foot)<.0001
    sky=street(n,t,door,lift,push)
    subject=ImageEnhance.Color(a).enhance(.954)
    sky.paste(subject,(0,0),a)
    linear=np.asarray(sky,dtype='f')
    lum=linear@np.array([.27,.61,.12],dtype='f')
    halation=Image.fromarray(np.uint8(linear*np.clip((lum-177)/73,0,1)[:,:,None])).filter(ImageFilter.GaussianBlur(7))
    lit=(linear+np.asarray(halation)*(.143-.078*push))*vignette[:,:,None]*tints+[1,1,4]
    return Image.fromarray(np.uint8(np.clip(lit,0,255)))
master=out/"last-passenger.mp4"
p=sp.Popen(['ffmpeg','-hide_banner','-nostdin','-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s','768x432','-r','27','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-an','-c:v','libx264','-preset','fast','-crf','14','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-threads','2','-movflags','+faststart',str(master)],stdin=sp.PIPE)
frames=[];deltas=[];previous=None;stamps=[]
for row in trace:
    n=row[0];a=develop(row)
    if n in (2316,2333,2349,2354,2358,2368,2372,2375,2378,2382,2387,2395,2397,2403,2412,2426,2433,2444,2454):a.save(out/f"{n}.png")
    p.stdin.write(a.tobytes())
    small=a.resize((192,108),Image.Resampling.LANCZOS)
    if previous is not None:deltas.append((sum(ImageStat.Stat(ImageChops.difference(small,previous)).mean)/3,n))
    previous=small
    frames.append(a)
p.stdin.close();assert p.wait()==0
assert min(deltas)[0]>0
opt=json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(master)]))['streams']
assert len(opt)==1 and int(opt[0]['nb_read_frames'])==139 and opt[0]['r_frame_rate']=='27/1'
print('silent',master.stat().st_size,hashlib.sha256(master.read_bytes()).hexdigest(),'change',min(deltas),max(deltas),'hook worst',max(math.dist(r[4],r[5]) for r in trace if r[1]>=15343),flush=True)
def gif(name,indices,width,ncol):
    a=[frames[i-2316].resize((width,round(width*9/16)),Image.Resampling.LANCZOS).quantize(ncol,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE) for i in indices]
    d=[(round(100*(i-indices[0])/27)-round(100*(j-indices[0])/27))*10 for i,j in zip(indices[1:]+[min(2455,indices[-1]+2)],indices)]
    path=out/(name+'.gif')
    a[0].save(path,save_all=True,append_images=a[1:],optimize=True,loop=0,duration=d,disposal=2)
    f=Image.open(path);assert f.n_frames==len(a)
    duration=0
    for i in range(f.n_frames):f.seek(i);duration+=f.info['duration']
    assert duration==sum(d)
    print(path,path.stat().st_size,f.n_frames,f.size,duration,flush=True)
    return path.stat().st_size
whole=list(range(2316,2455,2))
if gif('wave',whole,296,96)>2097151:
    if gif('waveTwo',whole,264,96)>2097151:gif('waveThree',whole,240,80)
if gif('open',list(range(2344,2386,2)),512,160)>2097151:
    gif('close',list(range(2344,2386,2)),432,128)
if gif('answer',list(range(2387,2455,2)),396,128)>2097151:
    gif('reply',list(range(2387,2455,2)),356,112)
