"""The breath left in the room. Screen-space accents on a Cycles miniature.
Input is a static camera, its projected anchors and beat-domain events only.
No music render, files or clocks needed at draw time.
"""
from pathlib import Path
import math
import json
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageOps
import numpy as np

BASE = Path(__file__).resolve().parent
W,H = (1024,576)
C = (255,224,185)
HONEY = (255,170,60)

def bell(t,centre,width):
    return math.exp(-((t-centre)/width)**2)

def smooth(t):
    t=min(1,max(0,t))
    return t*t*(3-2*t)

class Kettle:
    def __init__(self, base, events):
        self.image=Image.open(base.with_suffix(".png")).convert("RGB")
        assert self.image.size==(W,H)
        self.notes=events
        self.lens=json.loads(base.with_suffix(".json").read_text())
        self.tea=self.xy("tea")
        self.mouth=self.xy("spout")
        self.glint=Image.new("RGB",(W,H))
        self.glint.paste(self.image,(0,0))
        self.glint=self.glint.point(lambda x:max(0,(x-123)*1.78))
        self.pulse=Image.new("L",(W,H))
        d=ImageDraw.Draw(self.pulse)
        d.ellipse((524,252,844,495),fill=240)
        d.ellipse((400,217,555,281),fill=138)
        self.pulse=self.pulse.filter(ImageFilter.GaussianBlur(19))
        # Register the glint on the actual chasing. Same projection as the
        # 53 mm Blender camera, not a row of post-production LEDs.
        camera=np.array([-.16,.0-6.41,2.03])
        aim=np.array([0,0,.784])-camera
        aim/=np.linalg.norm(aim)
        right=np.cross(aim,[0,0,1]);right/=np.linalg.norm(right)
        up=np.cross(right,aim)
        def project(p):
            a=np.array(p)-camera
            f=53/36*W/(a@aim)
            return ((W/2+f*(a@right))*3,(H/2-f*(a@up))*3)
        mask=Image.new("L",(W*3,H*3))
        d=ImageDraw.Draw(mask)
        for j in range(13):
            a=-math.pi/2+(j-6)*.174
            pts=[]
            for k in range(-9,10):
                u=k/9;t=a+u*.072
                pts.append(project((.72+.723*math.cos(t),.723*math.sin(t),.362+.026*math.sin(j*1.3)+.035*math.sin(abs(u)*math.pi))))
            d.line(pts,fill=255,width=8)
        self.coins=mask.resize((W,H),Image.Resampling.LANCZOS)
        self.coins=ImageChops.add(self.coins,self.coins.filter(ImageFilter.GaussianBlur(3)))
        # Light from the pane dims behind steam, not on the near lip of the vessel.
        base=self.image.copy()
        shade=Image.new("L",(W,H))
        d=ImageDraw.Draw(shade)
        d.ellipse((-150,-260,688,277),fill=160)
        self.image=Image.composite(base.point([int(x*r) for r in (.61,.69,.91) for x in range(256)]),base,shade.filter(ImageFilter.GaussianBlur(36)))

    def xy(self,key):
        u,v,_=self.lens[key]
        return W*u,H*v

    def voice(self,name,t):
        return sum(vel*smooth((t-a)/.17)*math.exp(-max(0,t-a-d)*3.4)
                   for a,d,vel,k in self.notes[name] if 0<=t-a<=d+3)

    def steam(self,im,t):
        # Trace vapour parcels forward from the spout. The note heard as a parcel
        # leaves remains in its density when it reaches the curl two beats later.
        xo,yo=self.mouth
        area=(int(xo)-245,0,int(xo)+114,int(yo)+14)
        sx=xo-area[0]-2
        sy=yo-2
        plume=Image.new("L",(area[2]-area[0],area[3]))
        packets=[]
        for i in range(156):
            u=i/155
            born=t-u*3.8
            push=self.voice("valve",born)
            inhale=self.voice("intake",born)
            drift=self.voice("thread",born)
            age=math.sqrt(u)
            x=sx-69*(1-math.exp(-6*u))-83*u+18*math.sin(u*8+born*2)*age
            x+=u*51*math.sin(2.47*born)+24*inhale*age-23*u*drift
            y=sy-226*u-13*push*age
            amp=(.46+push*.56+inhale*.51)*smooth((1-u)/.56)*smooth(u/.047)
            packets.append((u,x,y,amp,age,born))
        # Soft core, separating filaments. No independently random pixels.
        for k in range(14):
            sheet=Image.new("L",plume.size)
            d=ImageDraw.Draw(sheet)
            prev=None
            for u,x,y,amp,age,born in packets:
                tau=k*2.399
                q=tau+born*1.9+u*6+t*.19
                s=(k-6)/6
                width=4+35*u
                point=(x+width*(s*.42+math.cos(q)*.76+math.sin(3*q-u*2)*.26),
                       y+width*(math.sin(q)*.55+math.cos(3*q+tau)*.17))
                if prev:
                    d.line([prev,point],fill=round(78*amp),width=3+int(5*u))
                prev=point
            plume=ImageChops.add(plume,sheet.filter(ImageFilter.GaussianBlur(.82+k*.27)))
        fog=ImageChops.add(plume,plume.filter(ImageFilter.GaussianBlur(11)),scale=1.42)
        # Warm edge light, with enough extinction to read against pale clouds.
        base=im.crop(area)
        im.paste(Image.new("RGB",base.size,(252,243,211)),area[:2],fog)
        return im

    def ripple(self,im,t):
        x0,y0=self.tea
        # Perspective ellipse corresponding to the surface, clipped inside the china lip.
        size=76
        box=(int(x0)-size,int(y0)-26,int(x0)+size,int(y0)+28)
        tea=np.array(im.crop(box)).astype("f")
        dy,dx=np.mgrid[-26:28,-size:size].astype("f")
        dy=(dy+1)*3.66
        r0=np.sqrt(dx*dx+dy*dy)
        damp=np.clip((62-r0)/5,0,1)
        light=np.zeros_like(dx)
        for a,d,v,k in self.notes["thumb"]:
            dt=t-a
            if 0<=dt<=1.72:
                r=np.hypot(dx-(ord(k)-67)*6,dy+6)
                f=r-82*dt
                gate=v*smooth(dt/.1)*smooth((1.72-dt)/1.24)
                light+=gate*np.sin(.48*f)*np.exp(-.003*(f+8)**2)*.93
        off=np.clip(np.rint(light*damp*3)+np.arange(54)[:,None],0,53).astype(int)
        c=tea[off,np.arange(size*2)]
        c+=light[:,:,None]*damp[:,:,None]*np.array([121,85,43],dtype="f")
        im.paste(Image.fromarray(np.clip(c,0,255).astype("uint8")),box[:2])
        return im

    def reflections(self,im,t):
        # A moving occluder outside. Behind the shadow an engraved bird fills with light.
        shadow=Image.new("L",(W,H))
        draw=ImageDraw.Draw(shadow)
        for a,d,v,k in self.notes["wrist"]:
            dt=t-a
            if -.6<dt<2.4:
                x=620+493*dt
                draw.polygon([(x-387,H),(x-47,0),(x+175,0),(x-205,H)],fill=int(135*v))
        if shadow.getbbox():
            shadow=shadow.filter(ImageFilter.GaussianBlur(38))
            im=Image.composite(im.point(lambda x:int(x*.59)),im,shadow)
        halo=Image.new("L",(W,H));d=ImageDraw.Draw(halo)
        for a,dur,v,k in self.notes["light"]:
            u=t-a
            if 0<=u<1.69:
                xx=552+250*smooth(u/1.6)
                v*=smooth(u/.15)*smooth((1.7-u)/.8)
                d.ellipse((xx-63,194,xx+63,544),fill=min(255,int(v*249)))
        halo=halo.filter(ImageFilter.GaussianBlur(23))
        h=ImageChops.multiply(halo,self.pulse)
        boost=ImageChops.multiply(self.glint,Image.merge("RGB",(h,h,h)))
        im=ImageChops.add(im,boost)
        filigree=ImageChops.multiply(halo,self.coins).point(lambda x:min(x*2.7,255))
        im=Image.composite(Image.new("RGB",im.size,(255,236,143)),im,filigree)
        # One reflection with a distorted flank and a delayed wingtip; the
        # movement doesn't occur until the neck of the thumb phrase clears.
        for a,dur,v,k in self.notes["thread"]:
            u=(t-a)/dur
            if 0<u<1:
                x=532+306*smooth(u)
                y=352-18*u+11*math.sin(5*u)
                scale=66*math.sin(math.pi*u)**.46
                bank=.4*math.cos(u*4)
                shadow=Image.new("L",(W,H))
                ink=ImageDraw.Draw(shadow)
                for sign in (-1,1):
                    wing=[]
                    for i in range(25):
                        s=i/24
                        tip=math.sin(10*u-1.5*s)*.34*s
                        wing.append((x+sign*s*scale,y+scale*(s*bank*sign+tip+s*s*.64-s*.43)))
                    for i in range(24,-1,-1):
                        p,q=wing[i]
                        wing.append((p,q+scale*.188*(1-(i/24)**2)))
                    ink.polygon(wing,fill=220)
                ink.ellipse((x-scale*.1,y-scale*.15,x+scale*.1,y+scale*.3),fill=205)
                mask=ImageChops.multiply(shadow.filter(ImageFilter.GaussianBlur(1.89)),self.pulse)
                im=Image.composite(Image.new("RGB",im.size,(30,18,29)),im,mask)
        return im

    def frame(self,t):
        return self.steam(self.ripple(self.reflections(self.image.copy(),t),t),t)

if __name__=="__main__":
    camera=Kettle(BASE/"velvet",json.loads((BASE/"turn.json").read_bytes()))
    for n in map(int,sys.argv[1:]):
        sys.stdout.buffer.write(camera.frame(n*128/1440).tobytes())
