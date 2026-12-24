"""Threshold: at the last pick the lens goes through a pane in a wing."""
import sys
import math
import json
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageOps
from hush import Kettle,BASE,W,H,smooth

def cut(lo,hi,t):
    return smooth((t-lo)/(hi-lo))

def crop(im, centre, scale, roll=0, interp=Image.Resampling.BILINEAR):
    c,s=math.cos(roll)/scale,math.sin(roll)/scale
    x,y=centre
    return im.transform((W,H),Image.Transform.AFFINE,(c,-s,x-c*W/2+s*H/2,s,c,y-s*W/2-c*H/2),resample=interp)

def gild(im,u):
    return im.point([int(min(255, i*(1-u*f)+u*q)) for f,q in ((.21,83),(.36,51),(.64,14)) for i in range(256)])

class Window:
    def __init__(self,room):
        self.room=room
        self.plumage=Image.open(BASE/"art/upstairs.jpg").convert("RGB")
        self.ground=Image.open(BASE/"art/lights.jpg").convert("RGB")
        self.panes=Image.new("L",self.plumage.size)
        ink=ImageDraw.Draw(self.panes)
        for x0,x1 in [(993,1053),(1060,1121)]:
            for y0,y1 in [(285,341),(349,472)]:
                ink.rectangle((x0,y0,x1,y1),fill=255)
        self.panes=self.panes.filter(ImageFilter.GaussianBlur(.55))
        # Fixed depth arrangement; focus advances from the muntins to the spout.
        self.sky=self.ground.filter(ImageFilter.GaussianBlur(2.4))
        self.sky=ImageOps.mirror(self.sky)
        rng=np.random.default_rng(121)
        self.drops=[]
        for _ in range(163):
            self.drops.append((rng.uniform(-122,79),rng.uniform(-69,61),rng.uniform(.09,.72)))

    def frame(self,t):
        # -8 to 0 in score beats. Accelerate through the empty drum beat.
        q=cut(-8,0,t)
        z=.82+1.29*q+1.7*q*q+15*q**7+56*q**28
        rot=.021*math.sin(t*1.4)*(1-q)
        x=1091-323*(1-q)**3.2
        y=406-26*(1-q)+13*math.sin(t*1.6)*(1-q)
        outer=crop(self.plumage,(x,y),z,rot)
        matte=crop(self.panes,(x,y),z,rot)
        if z>4:
            blur=min(12.,(z-4)*.93)
            outer=outer.filter(ImageFilter.GaussianBlur(blur))
            matte=matte.filter(ImageFilter.GaussianBlur(blur))
        # The kitchen is set back behind the glass, moving more slowly.
        # As the camera catches up, the table fills the picture.
        width=min(1.0,.208*z+.12*cut(-6.75,-3.5,t))
        # Anchor the front pane's kettle. Don't let the masked image bleed black.
        dx=z*(1091-x)
        dy=z*(412-y)
        aim=(655-dx/width,331-dy/width)
        pull=cut(-5.6,-3.7,t)
        aim=(aim[0]*(1-pull)+512*pull,aim[1]*(1-pull)+288*pull)
        room=self.room.frame(t)
        warm=gild(room,1-cut(-5.9,-1,t))
        behind=crop(warm,aim,width)
        # Extend edge colour into the distant pane, where it is indistinct.
        miss=crop(Image.new("L",(W,H),255),aim,width)
        behind=Image.composite(behind,outer,miss.filter(ImageFilter.GaussianBlur(8)))
        if t< -2:behind=behind.filter(ImageFilter.GaussianBlur(2.6*cut(-2,-5,t)))
        # A faint, inverted view of the street glances across the pane, vanishing
        # before we reach the cup. Several minuscule flaws catch the glass notes.
        glass=1-cut(-4.64,-1.47,t)
        if glass>0:
            sheen=crop(self.sky,(681+136*math.sin(t*.54),340),1.25+.18*q,-.033*q)
            behind=Image.blend(behind,sheen,.17*glass)
            dots=Image.new("L",(W,H))
            d=ImageDraw.Draw(dots)
            for u,v,r in self.drops:
                px=512+(1091-x+u)*z;py=288+(406-y+v)*z
                a=max(.72,r*z)
                d.ellipse((px-a,py-a,px+a,py+a),fill=int(87*glass))
                d.ellipse((px-.9*a,py-.9*a,px+.21*a,py),fill=int(209*glass))
            behind=Image.composite(Image.new("RGB",(W,H),(255,230,187)),behind,dots.filter(ImageFilter.GaussianBlur(.45+z*.085)))
        return Image.composite(behind,outer,matte.point(lambda n: int(n*(.44+.56*cut(-7.95,-5.1,t)))))

class Wake:
    """The china lip occludes the reflection. Draw in the plane of the liquid."""
    def __init__(self,room):
        self.room=room
        self.cup=Image.open(BASE/"cup.png").convert("RGB")
        self.street=ImageOps.flip(Image.open(BASE/"art/lights.jpg").convert("RGB").crop((41,65,1335,593))).resize((529,354),Image.Resampling.LANCZOS)
        self.roi=(231,104,760,458)
        self.surface=np.array(self.cup.crop(self.roi),dtype="f")
        y,x=np.mgrid[104:458,231:760].astype("f")
        # The front edge is clipped by the concave ceramic, not by a flat oval.
        self.u=x-495
        self.v=(y-284)*1.49
        r=np.hypot(self.u,self.v)
        self.mask=np.clip((247-r)/7,0,1)[:,:,None]
        self.x=x-231
        self.y=y-104
        self.depth=np.clip((252-r)/64,0,1)

    def frame(self,t):
        s=cut(16.1,20.7,t)
        dy=np.zeros_like(self.u)
        dx=np.zeros_like(dy)
        wake=np.zeros_like(dy)
        # Distinct impact centres tied to note, not a row of evenly-spaced beats.
        for a,d,vel,key in self.room.notes["thumb"]:
            age=t-a
            if not 0<=age<4:continue
            cx,cy={"A":(41,-44),"E":(2,23),"B":(-70,-12),"C":(39,57),"G":(0,0)}[key]
            u=self.u-cx
            v=self.v-cy
            r=np.hypot(u,v)+1
            f=r-144*age
            amp=self.depth*vel*cut(0,.11,age)*cut(4,.4,age)
            wave=amp*np.exp(-.00048*(f+19)**2)
            bend=wave*np.sin(.144*f)
            dx+=u/r*bend
            dy+=v/r*bend
            wake+=wave*np.cos(.144*f)*(.34+v/r)
        # The room is reflected first, then a reverse view of the street.
        reflection=self.street.copy()
        k=cut(16.9,23.83,t)
        # Let a pair of much smaller swifts fly across the window patch.
        for late in [0,.61]:
            u=k-late*.22
            x=561-657*u
            y=86+74*math.sin(4*u)+late*34
            if not -34<x<566:continue
            brush=ImageDraw.Draw(reflection)
            size=42-late*32
            for side in (-1,1):
                outline=[]
                for i in range(19):
                    w=i/18
                    slope=.53*math.sin(15*u+.8*w+late*3.4)-.25
                    outline.append((x+size*(w*w*.46-.17*w-side*w*slope),y+side*size*w))
                for i in range(18,-1,-1):
                    px,py=outline[i]
                    outline.append((px+size*.224*(1-(i/18)**2),py))
                brush.polygon(outline,fill=(18,18,34))
            brush.line((x-.16*size,y,x+.39*size,y),fill=(22,23,39),width=max(1,int(size*.12)))
        # Surface normal displacement, same slope for the room and the reflections.
        rr=np.asarray(reflection,dtype="f")
        base=self.surface
        mix=(.05+.65*s)*self.mask
        ground=base*(1-mix)+rr*mix
        x=np.clip(self.x+dx*37,0,527.99)
        y=np.clip(self.y+dy*29,0,352.99)
        i=x.astype("i");j=y.astype("i")
        a=(x-i)[:,:,None].astype("f")
        b=(y-j)[:,:,None].astype("f")
        flick=(ground[j,i]*(1-a)+ground[j,i+1]*a)*(1-b)+(ground[j+1,i]*(1-a)+ground[j+1,i+1]*a)*b
        glint=np.maximum(0,wake)**2
        flick+=wake[:,:,None]*np.array([63,46,21],dtype="f")
        flick+=glint[:,:,None]*np.array([194,164,110],dtype="f")
        frame=self.cup.copy()
        color=base*(1-self.mask)+flick*self.mask
        frame.paste(Image.fromarray(np.clip(color,0,255).astype("uint8")),self.roi[:2])
        return crop(frame,(512-16*k,288-10*k),1.008+.58*k,0,Image.Resampling.BICUBIC)

def main():
    room=Kettle(BASE/"velvet",json.loads((BASE/"turn.json").read_bytes()))
    window=Window(room)
    wake=Wake(room)
    for n in map(int,sys.argv[1:]):
        t=n*(128/1440)-8
        if t<0: im=window.frame(t)
        elif t<16: im=room.frame(t)
        else: im=wake.frame(t)
        sys.stdout.buffer.write(im.tobytes())

if __name__=="__main__":
    main()
