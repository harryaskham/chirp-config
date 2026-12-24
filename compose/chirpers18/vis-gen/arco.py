"""The Long Way Round. The empty space between the hands is part of the instrument.
28 frames/s = 10 pictures per quarter. In the aperture the thumb never enters.
"""
from pathlib import Path
import math,json,sys
from math import cos,sin,pi,exp
import numpy as np
from PIL import Image,ImageDraw,ImageChops,ImageOps,ImageFilter

D=Path(__file__).resolve().parent
E=json.loads((D/"breaths.json").read_bytes())
W,H=1152,648
F=ImageFilter.GaussianBlur
L=Image.Resampling.LANCZOS
def smooth(t):
    t=min(1,max(0,t))
    return t*t*(3-2*t)
def gate(a,b,t):return smooth((t-a)/(b-a))

def voice(k,t):
    return sum(v*gate(a,a+39,t)*exp(-max(0,t-a-d)/63) for a,p,d,v in E[k] if 0<=t-a<d+415)
# Exact paired lifts through the aperture, including the seventh shortened B.
turns=[]
for a,k,d,v in E["rim"]:
    if not 0<a<3800:continue
    (next_one,)= [n for n in E["round"] if n[0]==a+d and n[1]==k]
    turns.append((a,a+d,a+d+next_one[2],k,v,next_one[3]))
assert [n[3] for n in turns]==["F#4","D4","B4","E4","F#4","D4","B4"]
assert not [n for n in E["thumb"] if 0<=n[0]<4608]
assert E["round"] and any(t==3844 and p=="E5" and t+d==4145 for t,p,d,_ in E["round"])

def conduct(t):
    # Breath gives the initial sag. Catch it where the sustaining bar begins;
    # a high E eventually travels against the grain, from porcelain to walnut.
    breathe=voice("rim",t)
    rub=voice("round",t)
    glass=voice("glass",t)
    load=0;pitch=0;passage=0
    for a,b,c,p,w,v in turns:
        q=gate(a-25,b,t)
        load+=gate(a-60,a+110,t)*gate(c+73,b,t)*w
        height={"F#4":.63,"B4":.89,"D4":-.37,"E4":.09}[p]
        pitch+=height*gate(a-75,a+75,t)*gate(c+57,c-67,t)
        passage+=gate(b-51,b+10,t)*gate(c+124,c,t)*(.44+v)
    # The return is a long release to the opposite material, not an eighth hit.
    rev=gate(3776,4138,t)
    sing=gate(3724,4020,t)
    return breathe,rub,glass,load,pitch,passage,rev,sing

class Shot:
    def __init__(self):
        self.pipes=Image.open(D/"pipes.png").convert("RGB").resize((1280,720),L).filter(F(3.79))
        self.pipes=self.pipes.point([int(x*k) for k in (.50,.647,.766) for x in range(256)])
        alpha=Image.open(D/"duet.png").convert("RGBA")
        self.hands=[alpha.crop((x,0,x+W//2,H)) for x in (0,W//2)]
        anchors=json.loads((D/"duet.json").read_bytes())
        self.pins=[(anchors[n][0]*W,anchors[n][1]*H) for n in ("cedar","china")]
        self.haze=Image.new("L",(W,H))
        ImageDraw.Draw(self.haze).ellipse((185,78,985,610),fill=243)
        self.haze=self.haze.filter(F(136))
        rng=np.random.default_rng(313)
        self.dust=rng.uniform(size=(117,5))
        self.shadow=ImageChops.invert(self.haze).point(lambda x:round(.62*x))

    def palm(self,im,i,dx,dy,theta):
        # Hinge about the ruby axle. The pivot follows the carriage.
        ox=576*i
        px,py=(87,461) if i==0 else (1073,176)
        ct,st=cos(theta),sin(theta)
        x,y=self.pins[i]
        x,y=px+dx+ct*(x-px)-st*(y-py),py+dy+st*(x-px)+ct*(y-py)
        # Inverse map for the raster.
        mat=(ct,st,px-ox-ct*(px+dx)-st*(py+dy),-st,ct,py+st*(px+dx)-ct*(py+dy))
        obj=self.hands[i].transform((W,H),Image.Transform.AFFINE,mat,Image.Resampling.BICUBIC)
        im.paste(obj,(0,0),obj.getchannel("A"))
        return x,y

    def frame(self,f):
        t=f*9.6;sec=f/28
        br,ru,gl,load,pitch,passage,rev,sing=conduct(t)
        change=gate(3642,4160,t)
        drift=20*sin(sec*.31)-36*change
        bg=self.pipes.transform((W,H),Image.Transform.AFFINE,(1,0,65+drift,0,1,37+14*sin(sec*.34)),Image.Resampling.BILINEAR)
        dust=Image.new("L",(W,H));d=ImageDraw.Draw(dust)
        for u,v,r,sp,phase in self.dust:
            x=u*W+23*cos(sec*.68+phase*19)+drift*sp*.52
            y=H*((v-sec*.014*(.63+sp))%1)
            k=r**3*2+.13
            d.ellipse((x-k,y-k,x+k,y+k),fill=int((.5+.5*cos(phase*10+sec))*136+11))
        dust=ImageChops.add(dust.filter(F(.92)),dust.filter(F(4)))
        bg=ImageChops.screen(bg,ImageOps.colorize(dust,(0,0,0),(255,187,87)))
        # Preserve negative space in the last high circuit by opening the hands.
        x0,y0=self.palm(bg,0,7+27*load+14*passage-44*sing,7*ru,-.108*br-.034*pitch+.038*sing+.011*sin(sec*1.42))
        x1,y1=self.palm(bg,1,-13-14*ru-18*passage+48*sing,-6*load,-.091*ru-.042*passage+.036*pitch+.024*sing+.013*cos(sec))
        # A continuous shuttle; exact first contact of each bar with its flute.
        travel=0
        for a,b,c,p,w,v in turns:
            travel+=gate(a+.13*(b-a),b,t)*gate(c+66,c-8,t)
        travel=travel*(1-rev)+rev*(1-gate(3844,4145,t))
        travel=min(1,max(0,travel))
        # Projected silk. Subdivide at 2x and attenuate instead of switching on/off.
        pad=280
        xoff,yoff=576-pad,310-pad
        width=4*pad
        th=Image.new("L",(width,width));p=ImageDraw.Draw(th)
        drag=gate(3751,3928,t)*gate(4231,4110,t)
        bow=34+33*br+12*pitch-56*passage-34*sing
        def cord(u,filament=0):
            tension=sin(pi*u)
            bend=sin(pi*2*u-sec*1.19)*9
            flex=(.7+.5*br)*sin(u*10-sec*1.63+filament*.54)*filament
            x=x0*(1-u)+x1*u+(.098*bow+bend*.58+flex*.33)*tension
            y=y0*(1-u)+y1*u+(bow+bend+flex-21*drag+sin(2*pi*u+sec)*24*sing)*tension
            return (x-xoff)*2,(y-yoff)*2
        for strand in range(-8,9):
            strength=(.63+load*.34)*exp(-.041*strand*strand)
            p.line([cord(i/67,strand*2.45) for i in range(68)],fill=int(179*strength),width=1)
        p.line([cord(i/140) for i in range(141)],width=2,fill=247)
        for i in range(23):
            u=(i/23+sec*.053)%1
            x,y=cord(u)
            n=2.2+sin(i*41+sec*1.65)
            p.ellipse((x-n,y-n,x+n,y+n),fill=188)
        # A winding stays for each completed pair, like loose hair left on a bow.
        for j,(on,end,_,name,w,_) in enumerate(turns):
            pressure=gate(end,end+45,t)*gate(4110,3660,t)
            if pressure<=0:continue
            u=(j+1)/8
            xx,yy=cord(u)
            xx2,yy2=cord(u+.012)
            theta=math.atan2(yy2-yy,xx2-xx)
            arc=[]
            width=(9+8*cos(t*.008+j)+j*2)*pressure
            for k in range(35):
                phi=k*pi/17
                x=sin(phi)*4
                y=cos(phi)*width
                arc.append((xx+x*cos(theta)-y*sin(theta),yy+x*sin(theta)+y*cos(theta)))
            p.line(arc,fill=round(pressure*166),width=2)
        knot=cord(travel)
        a,b=knot
        k=5.5+gl*6+passage*8+4*br
        p.ellipse((a-k,b-k,a+k,b+k),fill=255)
        self.bird(p,a,b,sec,change,rev,t)
        strand=th.resize((pad*2,pad*2),L)
        cloud=strand.filter(F(8))
        halation=ImageChops.add(strand.filter(F(2.35)),cloud,scale=.92)
        glow=ImageChops.add(cloud,cloud.filter(F(20)),scale=.58)
        col=ImageOps.colorize(halation,(0,0,0),(255,188,76))
        col=ImageChops.screen(col,ImageOps.colorize(glow,(0,0,0),(255,121,46)))
        col=ImageChops.screen(col,ImageOps.colorize(strand,(0,0,0),(255,241,188)))
        patch=bg.crop((xoff,yoff,xoff+pad*2,yoff+pad*2))
        bg.paste(ImageChops.screen(patch,col),(xoff,yoff))
        # Window-blue reflection advancing over the china as the flute emerges.
        if br>.01:
            veil=Image.new("L",patch.size)
            v=ImageDraw.Draw(veil)
            u=x1-xoff-15;v0=y1-yoff-13
            v.ellipse((u-50,v0-41,u+44,v0+57),fill=int(92*br))
            veil=veil.filter(F(37.41))
            bg.paste(ImageChops.screen(bg.crop((xoff,yoff,xoff+pad*2,yoff+pad*2)),ImageOps.colorize(veil,(0,0,0),(91,185,255))),(xoff,yoff))
        bg=Image.composite(bg.point(lambda v:int(.29*v)),bg,self.shadow)
        scale=.924-.275*gate(77,3619,t)+.25*gate(3730,4588,t)
        x=576-578*scale+23*sin(sec*.39)-9*sing
        y=326-324*scale+11*sin(sec*.42)
        return bg.transform((1024,576),Image.Transform.AFFINE,(1.125*scale,0,x,0,1.125*scale,y),Image.Resampling.BICUBIC)

    def bird(self,p,a,b,sec,change,rev,t):
        # The E climbs out of the resonating wire. The central strand stays put.
        if t<3420:return
        wake=gate(3420,3784,t);fly=gate(3844,4582,t)
        x=a*(1-change)+change*(555-61*fly)
        y=b*(1-change)+change*(517-220*fly**1.54)
        size=wake*(.11+.78*change+.173*fly)
        flutter=sin(5.47*sec+.1)*(.17+.62*rev)
        if t<4210:
            attach=gate(4210,4080,t)
            p.line([(a*(1-u)+x*u,b*(1-u)+y*u+35*sin(pi*u)) for u in (i/21 for i in range(22))],fill=int(199*attach),width=2)
        # Construct the veins and the long, swept primaries, leaving the air between.
        for side in (-1,1):
            def section(u,j):
                m=sin(pi*u)
                dx=side*(221*u+36*m+8*j*m)
                dy=-87*u-37*m+(flutter*117-17*side)*u*u+74*j*m+16*u*side
                return x+size*(dx+.226*dy),y+size*(dy-.226*dx)
            for j in range(5):
                p.line([section(k/32,j/4) for k in range(33)],fill=238 if j in [0,4] else 77,width=3 if j in [0,4] else 1)
            for j in range(2,21):
                u=j/21
                p.line([section(u+.077*cos(v*pi/2),v) for v in [0,.21,.52,.79,1]],fill=131,width=1)
            p.line([(x,y-13*size),(x+side*19*size,y+11*size),(x+side*11*size,y+31*size),(x+side*22*size,y+62*size),(x,y+41*size)],fill=235,width=3)
        p.polygon([(x-9*size,y-11*size),(x+8*size,y-34*size),(x+11*size,y-12*size),(x,y+34*size)],fill=229)
        p.ellipse((x-12*size,y-19*size,x+12*size,y+4*size),outline=249,width=3)

if __name__=="__main__":
    shot=Shot()
    for n in map(int,sys.argv[1:]):
        sys.stdout.buffer.write(shot.frame(n).tobytes())
