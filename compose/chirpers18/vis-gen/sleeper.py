"""One Stop Short, pass nine. The softness in the sound precedes the attack.
Read the 96-tick score relative to beat 128, never the padded render duration.
"""
from pathlib import Path
import math
import sys
import json
from PIL import Image, ImageDraw, ImageChops, ImageFilter, ImageOps, ImageEnhance
import numpy as np
from math import sin,cos,exp,pi

D=Path(__file__).resolve().parent
W,H=1024,576
E=json.loads((D/"trace.json").read_bytes())
L=Image.Resampling.LANCZOS
F=ImageFilter.GaussianBlur

def ease(x):
    return 0 if x<0 else 1 if x>1 else x*x*(3-2*x)

def ease2(a,b,x):
    return ease((x-a)/(b-a))

def env(voice,t,attack=.12,release=.78):
    return sum(v*ease2(a,a+attack*96,t)*exp(-max(0,t-a-d)/(release*96)) for a,d,v,k in E[voice] if 0<t-a<d+release*440)

def flash(voice,t):
    return sum(v*math.exp(-(t-a)/28.) for a,d,v,k in E[voice] if 0<=t-a<193)

def hand(seed):
    # Little fingers clear less of the dew than the broad heel. Draw the gaps
    # between pads and a worn line at the base of each finger joint.
    rng=np.random.default_rng(seed)
    mask=Image.new("L",(160,180));pen=ImageDraw.Draw(mask)
    pen.ellipse((46,76,120,144),fill=204)
    pen.ellipse((49,87,97,152),fill=232)
    pen.ellipse((75,104,116,147),fill=205)
    for x,y,u,v,width in [(57,91,43,40,12),(73,87,67,18,13),(90,83,96,10,14),(107,93,131,36,12),(54,115,17,85,19)]:
        for f0,f1 in [(0,.37),(.397,.695),(.726,1)]:
            p=(x+(u-x)*f0,y+(v-y)*f0)
            q=(x+(u-x)*f1,y+(v-y)*f1)
            w=width*(1-f1*.18)
            pen.line((p,q),fill=218,width=int(w))
            for a,b in (p,q):
                pen.ellipse((a-w*.45,b-w*.43,a+w*.45,b+w*.43),fill=211)
        for t in [.42,.68]:
            a=x+(u-x)*t;b=y+(v-y)*t
            pen.line((a-5,b-1,a+5,b+1),width=2,fill=56)
    pen.arc((22,92,80,162),-83,-11,fill=94,width=2)
    pen.arc((57,96,142,145),175,266,fill=89,width=3)
    pen.arc((43,55,122,115),18,114,fill=72,width=2)
    m=np.array(mask.filter(F(1.55)),dtype="f")
    grain=rng.normal(.88,.31,m.shape)
    p=Image.fromarray(np.uint8(np.clip(m*grain,0,255)))
    return p.filter(F(.55))

class Rain:
    def __init__(self):
        self.base=Image.open(D/"bay.png").convert("RGB")
        self.glass=Image.new("L",(W,H))
        d=ImageDraw.Draw(self.glass)
        d.polygon([(378,0),(880,0),(867,106),(857,118),(854,154),(862,164),(856,257),(570,234),(537,231),(524,216),(376,202)],fill=255)
        d.polygon([(941,0),(1024,0),(1024,269),(913,262)],fill=255)
        d.line([(373,32),(468,44),(543,43),(718,32),(882,18)],fill=0,width=7)
        d.line([(479,45),(467,78),(475,89),(488,88),(495,78),(479,45)],fill=0,width=6)
        d.line([(726,31),(714,63),(721,74),(734,74),(740,65),(726,31)],fill=0,width=6)
        d.line([(376,211),(523,226),(541,235)],width=25,fill=0)
        self.glass=self.glass.filter(F(1.65))
        self.parts=Image.open(D/"art/terrace.jpg").convert("RGB")
        self.street=self.parts.resize((1460,735),L).filter(F(2.3))
        self.street=ImageEnhance.Color(self.street).enhance(.85)
        self.street=self.street.point([int(v*k) for k in (.66,.64,.83) for v in range(256)])
        self.walk=Image.new("RGB",(4380,735))
        for i in range(3):self.walk.paste(self.street if i%2==0 else ImageOps.mirror(self.street),(1460*i,0))
        self.paw=hand(51).resize((133,154),L).rotate(14,Image.Resampling.BICUBIC)
        self.small=ImageOps.mirror(hand(87)).resize((103,123),L).rotate(-16,Image.Resampling.BICUBIC)
        self.pile=np.array(json.loads((D/"bay.json").read_bytes())["pile"])*[W,H,1]
        self.rng=np.random.default_rng(155)
        self.fibres=[]
        for i in range(4600):
            u,v=self.rng.uniform(.06,.484),self.rng.uniform(.061,.911)
            w=exp(-(((u-.282)/.184)**2+((v-.414)/.34)**2)*.84)
            if self.rng.random()>w:continue
            x,y,_=self.pile[int(u*80-1),int(v*40-1)]
            h=w*(2+self.rng.exponential(7.8))
            self.fibres.append((x+self.rng.uniform(-4,4),y+self.rng.uniform(-2,2),min(41,h),self.rng.random()*6.28,self.rng.random(),int(4*v)))
        self.fibres.sort(key=lambda f:f[1])
        self.drops=[]
        for i in range(700):
            x,y=self.rng.uniform(378,1024),self.rng.uniform(-61,275)
            r=.39+min(4.2,self.rng.exponential(.61))
            self.drops.append((x,y,r,self.rng.uniform(0,6.28)))
        self.arm=Image.new("L",(W,H))
        d=ImageDraw.Draw(self.arm)
        d.polygon([(47,303),(296,368),(337,389),(349,406),(336,475),(326,421),(285,404),(44,353)],fill=255)
        self.arm=self.arm.filter(F(2.4))
        self.arm.paste(0,(0,0,W,287))
        self.fore=self.base.filter(F(9))
        self.mist=Image.new("L",(W,H))
        ink=ImageDraw.Draw(self.mist)
        ink.ellipse((402,-57,867,351),fill=213)
        self.mist=self.mist.filter(F(46))
        self.noise=Image.fromarray(self.rng.normal(212,31,(H,W)).clip(0,255).astype("uint8"))
        self.mist=ImageChops.multiply(self.mist,self.noise)
        self.vignette=Image.new("L",(W,H))
        ImageDraw.Draw(self.vignette).ellipse((-97,-111,1081,635),fill=212)
        self.vignette=self.vignette.filter(F(148))
        self.shadow=ImageChops.invert(self.vignette).point(lambda v: min(225,int(v*.78)))

    def outside(self,t):
        walk=1326+56*t/96+8*math.sin(t/301)
        ext=self.walk.transform((W,H),Image.Transform.AFFINE,(1,0,walk,-.02,1,145+8*math.sin(t/213)),resample=Image.Resampling.BILINEAR)
        light=env("air",t,.66,1.48)
        # Slightly prismatical drops with a moving pinlight split in two.
        ext=Image.blend(ext,ext.filter(F(9.3)),min(.96,.33+light*.81))
        heat=Image.new("L",(W,H))
        d=ImageDraw.Draw(heat)
        for i in range(9):
            x=397+i*196-81*t/96
            y=113+(i%3)*12
            r=(22+11*math.sin(i*1.63))
            d.ellipse((x-r,y-r,x+r,y+r),fill=143+(i%2)*32,outline=195,width=2)
        glow=heat.filter(F(19))
        heat=ImageChops.add(heat.filter(F(1.64)),glow)
        ext=ImageChops.screen(ext,ImageOps.colorize(heat,(0,0,0),(255,159,74)))
        steam=Image.new("RGB",(W,H),(126,161,184))
        strength=.32+.39*light+.35*ease2(635,875,t)
        wet=self.mist.point(lambda v:min(255,int(v*strength)))
        # When the keyboard hands their phrase to draught, the print develops.
        stamp=Image.new("L",(W,H))
        for i,(a,d,v,k) in enumerate(n for n in E["draught"] if n[0]>=0 and n[0]<1536):
            if i==2:continue
            pat=self.paw if not i else self.small
            weight=ease2(a-15,a+87,t)*ease2(1700,1340,t)
            patch=np.array(pat,dtype="f")
            hi=np.arange(pat.height)[:,None]/pat.height
            # Each fingertip arrives ahead of its palm; on release the intact
            # edge is gradually eaten away by the cold window.
            pulse=np.clip((t-a+7-53*hi)/40,0,1)
            patch*=pulse*(.55+.35*weight)
            patch=Image.fromarray(np.uint8(np.clip(patch,0,255))).filter(F(.44))
            stamp.paste(patch,(510,51) if not i else (645,82))
        rim=ImageChops.subtract(stamp.filter(F(5.8)),stamp)
        wet=ImageChops.add(ImageChops.subtract(wet,stamp.point(lambda v:int(v*.86))),rim)
        ext=Image.composite(steam,ext,wet)
        g=Image.new("L",(W,H));r=ImageDraw.Draw(g)
        l=Image.new("L",(W,H));q=ImageDraw.Draw(l)
        shimmer=flash("fine",t)
        for x,y,radius,p in self.drops:
            slide=max(radius-1.8,0)*max(0,t-280*p)/64
            y+=slide; x+=sin(slide*.13)*.57
            if y<0 or y>279:continue
            length=radius*(1+.4*radius)
            edge=math.sin((x+walk)*.037+p)
            r.ellipse((x-radius,y-radius,x+radius,y+length),fill=119)
            h=round(min(255,104+edge*67+shimmer*83))
            q.ellipse((x-radius*.72,y+length*.45,x+radius*.78,y+length),fill=h)
            if radius>2.38:q.arc((x-radius,y-radius,x+radius,y+length),204,347,fill=199)
        ext=Image.composite(ext.point(lambda v:int(v*.22)),ext,g.filter(F(.57)))
        return ImageChops.screen(ext,ImageOps.colorize(l.filter(F(.45)),(0,0,0),(255,221,161)))

    def inside(self,t):
        # Across the empty beat the stool holds its shape; first the nap rises,
        # then the struck note briefly parts it and leaves a luminous seed.
        im=self.base.copy()
        tips=Image.new("L",(W,H))
        pix=ImageDraw.Draw(tips)
        ink=ImageDraw.Draw(im,"RGBA")
        wind=env("intake",t,.41,.78)
        air=env("air",t,.6,.73)
        hands=[(a,d,v,["E","C","D","A"].index(k[0])) for a,d,v,k in E["felt"] if 0<=a<1536]
        for x,y,h,p,w,j in self.fibres:
            if not 14<x<W-15:continue
            rise=.23+air*.41+wind*.63
            lit=0
            for a,d,v,i in hands:
                dt=(t-a-(x-278)*.19)/96
                if not -.76<dt<2.4 or i!=j:continue
                rise+=1.22*ease2(-.67,-.04,dt)*ease2(1.63,.06,dt)
                lit+=v*ease2(0,.065,dt)*ease2(1.54,.1,dt)
            lean=.25*math.sin(t/126+p*.19)+.22*math.cos(x*.044-t/81)+.22*wind
            length=rise*h
            a=x+lean*length;b=y-length
            c=(int(25+42*w+93*lit),int(61+72*w+57*lit),int(53+57*w),203)
            ink.line([(x,y),(x+length*(lean+.16)*.47,y-length*.47),(a,b)],fill=c)
            if w>.83 or lit>.33:
                h=round(min(255,(.28+.72*w)*(53+284*lit+54*air)))
                pix.ellipse((a-.5,b-.6,a+.6,b+.6),fill=h)
        for a,d,v,k in E["film"]:
            u=(t-a)/270
            if not 0<u<1:continue
            for j in range(13):
                x=299+math.sin(1.27*j)*36+86*u*u+15*math.sin(4*u+j)
                y=405-148*u*(.8+.22*math.sin(j*2))+.79*j
                pix.ellipse((x-.8,y-.9,x+.8,y+.9),fill=int(sin(pi*u)*196))
        lamp=Image.new("L",(W,H))
        d=ImageDraw.Draw(lamp)
        for a,dur,v,k in E["key"]:
            dt=(t-a)/96
            if 0<dt<1.24:
                xx=294+dt*112
                d.ellipse((xx-17,383,xx+17,420),fill=int(222*ease2(1.24,0,dt)))
        lamp=ImageChops.add(lamp.filter(F(9.6)),lamp.filter(F(19)))
        tips=ImageChops.add(tips,ImageChops.add(tips.filter(F(4)),tips.filter(F(10))),scale=.87)
        im=ImageChops.screen(im,ImageOps.colorize(tips,(0,0,0),(255,209,112)))
        im=ImageChops.screen(im,ImageOps.colorize(lamp,(0,0,0),(254,160,61)))
        im=Image.composite(self.base,im,self.arm)
        slat=Image.new("L",(W,H))
        line=ImageDraw.Draw(slat)
        for a,d,v,k in E["left"]:
            dt=(t-a)/96
            if not -1.5<dt<3.1: continue
            xx=176+366*dt
            line.polygon([(xx-219,H),(xx+60,0),(xx+214,0),(xx-103,H)],fill=int(v*255))
        slat=slat.filter(F(42))
        # Amber light slides off the bench like the back of a hand.
        warm=im.point([min(255,int(i*k+v)) for k,v in ((1.52,29),(1.16,9),(.78,0)) for i in range(256)])
        im=Image.composite(warm,im,slat)
        return im

    def frame(self,frame):
        t=frame*112*96/(60*24)
        im=Image.composite(self.outside(t),self.inside(t),self.glass)
        # The street sweeps back across the aisle in reflected light.
        mood=Image.new("L",(W,H))
        glow=ImageDraw.Draw(mood)
        for a,d,v,k in E["current"]:
            dt=(t-a)/96
            if not -.46<dt<8:continue
            cx=926-126*dt
            glow.ellipse((cx-168,-352,cx+181,510),fill=int(v*181*ease2(-.46,.9,dt)*ease2(8,5.6,dt)))
        mood=mood.filter(F(83))
        im=ImageChops.screen(im,ImageOps.colorize(mood,(0,0,0),(255,133,45)))
        bloom=im.point(lambda x:max(0,(x-186)*2.8)).filter(F(13))
        im=ImageChops.screen(im,bloom.point(lambda v:int(v*.67)))
        im=Image.composite(im.point(lambda v:round(v*.13)),im,self.shadow)
        # A barely perceptible sway of the chassis, not a pump on the kick.
        amount=ease2(398,1044,t)
        focal=1.202-.175*amount
        x=455+61*amount+3.6*sin(t/304)
        y=322-35*amount+2.1*sin(t/176)
        scale=1/focal
        bias=.006*sin(t/167)
        mat=(scale,bias,x-512*scale-288*bias,-bias,scale,y+512*bias-288*scale)
        return im.transform((W,H),Image.Transform.AFFINE,mat,resample=Image.Resampling.BICUBIC)

if __name__=="__main__":
    bus=Rain()
    for n in map(int,sys.argv[1:]):
        sys.stdout.buffer.write(bus.frame(n).tobytes())
