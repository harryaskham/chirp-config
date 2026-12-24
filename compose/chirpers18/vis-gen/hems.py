"""Last Light on the Estate, v10d1. Beats [192,352)."""
import sys
import json
from PIL import Image
q=json.load(open("pegs.json"))
parts="amber lastpane neon touch rim stay thumb window thread weight lift shoe zip sand".split()
T=100_000_000
exchanges=[
    [329000000,80298,["amber D4"],["thumb D4"]],
    [413500000,100922,["thumb D4"],["stay D4"]],
    [482000000,117640,["thread E4"],["thumb E4"]],
    [513500000,125329,["stay D4"],["rim D4"]],
    [531000000,129600,["thumb E4"],["amber E4"]],
    [555250000,135518,["rim D4"],["thumb D4"]],
    [930500000,227105,["thumb B3"],["amber B3"]],
    [1032000000,251878,["amber B3"],["thread B3"]],
    [4857000000,1185437,["amber G3"],["thread G3"]],
    [4956250000,1209661,["thread G3"],["thumb G3"]],
    [5063500000,1235837,["thread E4"],["stay E4"]],
    [5238500000,1278549,["stay E4"],["rim A3","thread E4"]],
    [5331000000,1301125,[],["touch E5"]],
    [6232000000,1521030,["amber B3"],["thread B3"]],
    [13730500000,3351173,["thread E4"],["amber E4"]],
    [13907000000,3394251,["amber E4"],["thread E4"]],
    [14131750000,3449105,["thread E4"],["neon E4"]],
    [14206750000,3467410,["neon E4"],["lastpane E4"]],
]
for tick,sample,off,on in exchanges:
    assert round((192*T+tick)*2880000/(118*T))-4686102==sample
    for key in off:
        k,pitch=key.split()
        assert any(t+h==tick and n==pitch for t,n,h,v in q[k])
    for key in on:
        k,pitch=key.split()
        assert any(t==tick and n==pitch for t,n,h,v in q[k])
assert sum(map(len,q.values()))==565

def stream(path,w,h,c=4):
    im=Image.open(path)
    assert im.size==(w,h)
    sys.stdout.buffer.write(im.convert('RGB' if c==3 else 'RGBA').tobytes())

stream('art/yards.png',1584,672,3)
stream('grimalkin.png',1536,864)
stream('boots.png',1536,864)
stream('fantails.png',1440,810)
stream('flats.png',1248,702)
stream('pulley.png',1376,774)
stream('draught.png',1376,774)
from PIL import ImageDraw
from math import sin,cos,pi
def embroider(i):
    im=Image.new('RGBA',(992,688),(0,0,0,0))
    pal=['#f7e7c3','#50838a','#cc5637','#fcdb91','#32506b','#ecbaa5']
    fabric=pal[i]
    thread=['#974a31','#ffcd96','#ffe08e','#37698b','#badae2','#993826'][i]
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((5,5,986,661),12,fabric)
    for k in range(4):
        for n in range(24):
            y=646+7*k
            x=34+n*40
            d.arc((x-24,y-20,x+24,y+12),0,180,thread,2)
    for n in range(24):
        x=34+n*40
        for k in range(9):
            u=x+15*cos(k*2*pi/9)
            v=665+15*sin(k*2*pi/9)
            d.ellipse((u-3,v-3,u+3,v+3),fabric)
        d.ellipse((x-6,659,x+6,671),thread)
    for j in [17,22,36,77,82,86]:
        d.rounded_rectangle((j,j,991-j,656-j),11,outline=thread,width=3)
    for k in range(4):
        for n in range(22 if k%2==0 else 13):
            a=54+n*(42 if k%2==0 else 45)
            x,y=[(a,54),(937,a),(a,601),(54,a)][k]
            for p in range(8):
                u=x+9*cos(p*pi/4)
                v=y+9*sin(p*pi/4)
                d.ellipse((u-5,v-5,u+5,v+5),thread)
            d.ellipse((x-5,y-5,x+5,y+5),fabric)
    for j in range(2):
        x=154+684*j
        for n in range(11):
            y=104+n*43
            d.arc((x-36,y-3,x+36,y+44),0 if n%2 else 180,180 if n%2 else 360,thread,4)
            d.line(((x,y+11),(x+11,y+21),(x,y+31),(x-11,y+21),(x,y+11)),thread,3)
    d.rounded_rectangle((213,99,779,555),38,thread)
    d.rounded_rectangle((218,104,774,550),33,fabric)
    d.rounded_rectangle((224,110,768,544),29,thread)
    d.rounded_rectangle((231,117,761,537),22,fabric)
    d.ellipse((399,229,593,423),outline=thread,width=6)
    # A small swift embroidered at the heart.
    d.polygon([(408,287),(471,298),(495,318),(523,298),(585,287),(509,338),(526,375),(495,356),(465,375),(480,338)],thread)
    for a in range(42):
        x=496+111*cos(a*pi/21)
        y=326+111*sin(a*pi/21)
        d.ellipse((x-3,y-3,x+3,y+3),thread)
    sys.stdout.buffer.write(im.tobytes())
for i in range(6):
    embroider(i)
stream('dresden3.png',1216,684)
for i,k in enumerate(parts):
    for tick,n,h,v in q[k]:
        for a in n.split(','):
            midi=0 if i>=11 else 12*(int(a[-1])+1)+['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'].index(a[:-1])
            print(i,tick/T,h/T,v,midi)
