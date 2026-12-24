"""Towpath. A jumping spider, her harp and the fritillaries."""
import json
from math import sqrt, exp, cos, pi, sin, tau
from pathlib import Path
import random
import sys

import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

args = sys.argv[sys.argv.index("--")+1:]
dest=Path(args[0]).resolve()
if dest.exists() or dest.with_suffix(".json").exists():
    raise FileExistsError(dest)
samples=int(args[1]) if len(args)>1 else 6
width=int(args[2]) if len(args)>2 else 960
beat=float(args[3]) if len(args)>3 else 0.0
rnd=random.Random(1837)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.engine="CYCLES"
scene.cycles.device="CPU"
scene.cycles.samples=samples
scene.cycles.seed=18
scene.cycles.max_bounces=3
scene.cycles.diffuse_bounces=1
scene.cycles.glossy_bounces=2
scene.cycles.use_denoising=True
scene.cycles.denoiser="OPENIMAGEDENOISE"
scene.cycles.denoising_use_gpu=False
scene.cycles.use_adaptive_sampling=False
scene.render.resolution_x=width
scene.render.resolution_y=width*9//16
scene.render.resolution_percentage=100
scene.render.threads_mode="FIXED"
scene.render.threads=1
scene.render.image_settings.file_format="PNG"
scene.render.image_settings.color_mode="RGB"
scene.render.filepath=str(dest)
scene.render.use_overwrite=False
scene.view_settings.view_transform="AgX"
scene.view_settings.look="AgX - Medium High Contrast"
scene.world=bpy.data.worlds.new("blue hour")
scene.world.color=(.034,.061,.134)

def pigment(name,c,rough=.45,metal=0,grain=0,glow=0):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    tree=m.node_tree
    p=tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value=(*c,1)
    p.inputs["Roughness"].default_value=rough
    p.inputs["Metallic"].default_value=metal
    if glow:
        p.inputs["Emission Color"].default_value=(*c,1)
        p.inputs["Emission Strength"].default_value=glow
    if grain:
        noise=tree.nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value=abs(grain)
        noise.inputs["Detail"].default_value=3
        noise.inputs["Roughness"].default_value=.63
        if grain<0:
            coords=tree.nodes.new("ShaderNodeTexCoord")
            stretch=tree.nodes.new("ShaderNodeVectorMath")
            stretch.operation="MULTIPLY"
            stretch.inputs[1].default_value=(.24,3,1)
            tree.links.new(coords.outputs["Object"],stretch.inputs[0])
            tree.links.new(stretch.outputs[0],noise.inputs["Vector"])
        bump=tree.nodes.new("ShaderNodeBump")
        bump.inputs["Distance"].default_value=.019 if grain>0 else .036
        bump.inputs["Strength"].default_value=.23
        tree.links.new(noise.outputs["Fac"],bump.inputs["Height"])
        tree.links.new(bump.outputs[0],p.inputs["Normal"])
        wash=tree.nodes.new("ShaderNodeValToRGB")
        wash.color_ramp.elements[0].position=.24
        wash.color_ramp.elements[1].position=.73
        for e,mul in zip(wash.color_ramp.elements,(.46,1.2),strict=True):
            e.color=(*(v*mul for v in c),1)
        tree.links.new(noise.outputs["Fac"],wash.inputs[0])
        tree.links.new(wash.outputs[0],p.inputs["Base Color"])
    return m

copper=pigment("planished copper",(.84,.233,.063),.226,.85,55)
brass=pigment("edge worn bright",(.93,.554,.163),.198,.84)
iron=pigment("blackened underside",(.044,.023,.019),.32,.62)
ebony=pigment("turned ebonite",(.018,.013,.026),.31,.03,32)
oak=pigment("cut oak",(.315,.104,.043),.39,0,-5)
paint=pigment("teal enamel",(.012,.118,.126),.33,.12,18)
cream=pigment("bone china",(.93,.74,.47),.21,.04,48)
lapis=pigment("oxford glaze",(.014,.087,.21),.2,.12,26)
tea=pigment("tea",(.079,.016,.005),.089,.16)
leaf=pigment("fern",(.047,.207,.098),.43,0,8)
leaf2=pigment("fern under",(.012,.108,.118),.5)
seam=pigment("gold silk",(.97,.513,.119),.33,.45,0,.42)
night=pigment("midnight",(.008,.028,.055),.63,0,12)
plaster=pigment("hearth",(.58,.232,.108),.81,0,18)
ember=pigment("firefly",(.99,.427,.119),.34,0,0,3.7)
cloth=pigment("cloth",(.078,.137,.194),.85,0,93)
sugar=pigment("demerara",(.825,.523,.183),.75,0,15)
def put(name,data,mat=None):
    o=bpy.data.objects.new(name,data)
    scene.collection.objects.link(o)
    if mat:data.materials.append(mat)
    return o

def mesh(name,verts,faces,mat,smooth=True):
    data=bpy.data.meshes.new(name)
    data.from_pydata(verts,[],faces)
    if smooth:
        for p in data.polygons:p.use_smooth=True
    data.update()
    return put(name,data,mat)

def block(name,at,size,mat,r=.012):
    x,y,z=(n/2 for n in size)
    verts=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
    faces=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    o=mesh(name,verts,faces,mat,False)
    o.location=at
    if r:
        b=o.modifiers.new("worn edges","BEVEL")
        b.width=r;b.segments=3
    return o

def lathe(name,at,profile,mat,count=72):
    verts=[];faces=[]
    for j,(r,z) in enumerate(profile):
        for i in range(count):
            a=i*tau/count
            verts.append((r*cos(a),r*sin(a),z))
            if j:
                k=(j-1)*count+i
                l=(j-1)*count+(i+1)%count
                faces.append((k,l,l+count,k+count))
    o=mesh(name,verts,faces,mat)
    o.location=at
    return o

def line(name,points,r,mat,smooth=True):
    data=bpy.data.curves.new(name,"CURVE")
    data.dimensions="3D";data.resolution_u=5
    data.bevel_depth=r;data.bevel_resolution=2
    path=data.splines.new("BEZIER" if smooth else "POLY")
    if smooth:
        path.bezier_points.add(len(points)-1)
        for p,co in zip(path.bezier_points,points,strict=True):
            p.co=co;p.handle_left_type=p.handle_right_type="AUTO"
    else:
        path.points.add(len(points)-1)
        for p,co in zip(path.points,points,strict=True):p.co=(*co,1)
    return put(name,data,mat)

def rim(at,r,w,mat):
    return lathe("rolled edge",at,[(r+w*cos(i*tau/10),w*sin(i*tau/10)) for i in range(11)],mat)

def pearl(at,r,mat):
    return lathe("stud",at,[(r*cos(i*pi/8),r*sin(i*pi/8)) for i in range(-4,5)],mat,14)

def light(pos,aim,c,power,w,h):
    d=bpy.data.lights.new("bounce","AREA")
    d.energy=power;d.shape="RECTANGLE";d.size=w;d.size_y=h;d.color=c
    o=put("bounce",d)
    o.location=pos
    o.rotation_euler=(Vector(aim)-Vector(pos)).to_track_quat("-Z","Y").to_euler()


scene.render.film_transparent=True
scene.render.image_settings.color_mode="RGBA"
slate=pigment("trough",(.117,.143,.182),.484,.57,19)
brick=pigment("clinker",(.333,.073,.031),.641,.031,19)
buff=pigment("nap",(.641,.371,.09),.84,0,113)
moss=pigment("moss wool",(.131,.231,.084),.84,0,89)
rose=pigment("carnation",(.631,.042,.035),.473,.07,16)
blue=pigment("nightlight",(.133,.382,.771),.32,.06,0,2.3)
shade=pigment("paper",(.938,.581,.171),.286,.176,0,2.381)
linen=pigment("bed linen",(.734,.693,.628),.781,0,43)
sea=pigment("water colour",(.066,.253,.287),.706,0,73)
black=pigment("square",(.024,.029,.038),.372,.18,0)
vermilion=pigment("lacquer",(.562,.022,.018),.245,.18,34)
marine=pigment("railway blue",(.041,.168,.334),.241,.29,39)
ink=pigment("midnight enamel",(.014,.015,.033),.174,.43)
pewter=pigment("nickel",(.484,.581,.643),.193,.74)
garnet=pigment("red wool",(.373,.016,.009),.61,.09,71)
glacier=pigment("ice blue",(.206,.681,.97),.224,.21,0,4.13)
def oval(x,y,z,w,d,h,m):
    o=pearl((x,y,z),1,m);o.scale=(w,d,h);return o
def wheel(x,y,z,r,d,m,t=40):
    o=lathe("turn",(x,y,z),[(0,0),(r*.92,0),(r,.009),(r,d-.008),(r*.93,d),(0,d)],m,t)
    o.rotation_euler.x=pi/2
    return o
def ring(x,y,z,r,d,m):
    o=rim((x,y,z),r,d,m);o.rotation_euler.x=pi/2;return o
def pivot(x,y,z,r):
    wheel(x,y,z,r,.087,iron)
    wheel(x,y-.071,z,r*.881,.048,brass)
    wheel(x,y-.118,z,r*.561,.016,copper)
    o=block("slot",(x,y-.136,z),(r*.757,.014,.012),ebony,.003)
    o.rotation_euler.y=.59

verdigris=pigment("enamel",(.023,.178,.172),.24,.361,31)
claret=pigment("lining",(.238,.014,.019),.25,.21,19)
alabaster=pigment("blown glass",(.947,.523,.181),.201,.171,0,2.23)
walnut=pigment("cabin wood",(.208,.047,.013),.263,.041,-7)
def spire(x,z,w,d,m):
    lathe("finial",(x,d,z),[(0,0),(.216*w,0),(.246*w,.121*w),(.118*w,.268*w),(.106*w,.481*w),(.151*w,.526*w),(.081*w,.568*w),(.049*w,.821*w),(0,1.349*w)],m,28)
def hatch(x,y,z,r):
    wheel(x,y,z,r,.129,iron)
    ring(x,y-.121,z,r*.893,.046,brass)
    wheel(x,y-.139,z,r*.728,.061,alabaster)
    for k in range(10):
        a=tau*k/10
        pearl((x+r*.892*cos(a),y-.158,z+r*.892*sin(a)),.023,cream)
    for k in [-1,1]:block("grille",(x+r*.264*k,y-.236,z),(.017,.022,r*1.36),walnut)
    block("bar",(x,y-.217,z),(r*1.377,.028,.019),brass)

pearlwhite=pigment("opal",(.953,.941,.828),.179,.156,33)
scarlet=pigment("dragon",(.812,.033,.012),.237,.294,28)
amber=pigment("saffron",(.987,.217,.019),.223,.283,21)
aqua=pigment("turquoise",(.026,.424,.527),.192,.338,39)
mauve=pigment("wisteria",(.364,.332,.649),.257,.243,23)
jewel=pigment("citrine",(.997,.441,.044),.146,.443,0,.236)
target=(0,0,0)

coal=pigment("chenille",(.042,.024,.042),.84,0,123)
pelt=pigment("mink",(.186,.067,.036),.873,0,114)
yellow=pigment("marigold",(.993,.456,.048),.731,0,118)
floss=pigment("floss",(.817,.541,.321),.731,0,171)
cadet=pigment("eyes",(.006,.012,.019),.074,.173)
green=pigment("rush",(.051,.181,.081),.34,.07,19)
filament=pigment("spring",(.261,.426,.076),.39,.061,51)
pollen=pigment("pollen",(.997,.463,.191),.31,0,37,.67)
lilac=pigment("lilac",(.763,.629,.819),.441,0,16,.36)
dew=pigment("moon milk",(.387,.651,.688),.12,.036)
def nap(x,y,z,w,d,h,n,m,scale):
    # Fine tapered wedges give a velvet silhouette, no particle system.
    v=[];f=[]
    for i in range(n):
        a=rnd.random()*tau;r=rnd.uniform(-1,1);q=sqrt(1-r*r)
        axis=Vector((q*cos(a),q*sin(a),r))
        p=Vector((x+w*axis.x,y+d*axis.y,z+h*r))
        fuzz=scale*rnd.uniform(.51,1.33)
        tip=p+axis*fuzz+Vector((.038*rnd.random(),0,.044*rnd.uniform(-1,1)))
        cross=Vector((-.012*sin(a),.014*cos(a),.014))
        v.extend([p-cross,p+cross,tip,p+Vector((.013,-.016,-.006))])
        j=i*4;f.extend([(j,j+1,j+2),(j+1,j+3,j+2),(j+3,j,j+2)])
    mesh("pile",v,f,m)
if not beat:
    size=9.32
    # A honey-coloured abdomen with fine velvet pile. Small glass beads
    # in two rows, silk bobbin, little pearls on the hem of her scarf.
    oval(-1.393,.367,.558,1.548,1.267,1.221,coal)
    nap(-1.393,.367,.558,1.548,1.267,1.221,6200,pelt,.119)
    for k in range(5):
        x=-2.511+.387*k
        r=sqrt(1-((x+1.393)/1.548)**2)
        pts=[(x-.092*sin(j*.61),.367-r*1.331*cos(j*.137),.558+r*1.276*sin(j*.137)) for j in range(-11,13)]
        line("stripes",pts,.094,yellow if k%2==0 else pelt)
    oval(.736,-.535,-.127,1.926,1.061,1.483,coal)
    nap(.736,-.535,-.127,1.926,1.061,1.483,10731,pelt,.121)
    oval(.894,-1.281,-.466,1.566,.701,1.041,pelt)
    nap(.894,-1.281,-.466,1.566,.701,1.041,3914,floss,.064)
    for x,y,z,r in [(-.826,-1.286,.291,.314),(.307,-1.854,.274,.716),(1.747,-1.752,.221,.659),(2.446,-1.169,.316,.216)]:
        oval(x,y,z,r*1.103,.74*r,r*1.143,iron)
        ring(x,y-.22*r,z,r*1.042,.047,brass)
        oval(x,y-.281*r,z,r,.912*r,r,cadet)
        oval(x+.099*r,y-.636*r,z-.05*r,r*.741,.571*r,.741*r,ink)
        for j in range(31):
            a=pi+pi*j/30
            oval(x+.811*r*cos(a),y-.887*r,z+.817*r*sin(a),.032*r,.02*r,.083*r,brass if j%2 else aqua)
        for u,v,w in [(-.261,.372,.168),(.113,.493,.068),(.441,-.27,.059)]:
            oval(x+u*r,y-r*1.18,z+v*r,w*r,.061*r,w*r,alabaster if u<0 else glacier)
        line("brow",[(x+.947*r*cos(j*.187),y-.347*r,z+1.23*r*sin(j*.187)) for j in range(3,15)],.069,floss)
    for i in [-1,1]:
        x=1.012+i*.461
        oval(x,-1.927,-.932,.396,.332,.36,floss)
        nap(x,-1.927,-.932,.396,.332,.36,751,cream,.057)
        for k in range(3):pearl((x+.243*i,-2.161,-.961+.071*k),.041,pearlwhite)
    for j in range(7):
        a=(j-3)*.392
        line("silk",[(.626+.317*j,-.796,.641),(.731+.274*j,-.751,1.207-.068*j),(.774+.312*j,-.714,1.333+.111*sin(a*5)-.077*j)],.023,yellow)
    for k in [-1,1]:
        oval(-.811+k*.382,-1.189,1.352+.123*k,.413,.237,.351,scarlet)
        for j in range(5):
            a=tau*j/5
            pearl((-.791+k*.519+.126*cos(a),-1.417,1.391+.125*k+.181*sin(a)),.033,cream)
    oval(-.799,-1.514,1.379,.268,.151,.207,claret)
    pearl((-.779,-1.681,1.422),.086,alabaster)
    # Loose scarf, visible behind the walking legs.
    for k in [0,1]:
        line("wool",[(-.472,-.304,-1.219),(-1.6,.016,-1.286-.131*k),(-2.44,.037,-1.157-.172*k),(-3.22,.027,-1.538-.141*k)],.142,scarlet if k else claret)
        for j in range(8):
            line("fringe",[(-3.177,.02,-1.538-.141*k-.026*j),(-3.53,.023,-1.646-.141*k-.037*j)],.012,brass)
    light((-3.311,-5.513,4.283),(0,0,0),(1,.689,.38),423,3.1,1.541)
    light((4.7,-5.367,.713),(.418,0,0),(.639,.819,1),351,2.615,4.32)
    light((-.421,1.677,3.517),(0,0,0),(1,.523,.163),721,3.916,.933)
    light((1.164,-3.867,-3.313),(0,0,0),(1,.312,.171),107,2.712,1.11)

else:
    # Layout coords are 1:1 at 1024. Centres of all pins used by the silk rig.
    size=16
    def xyz(x,y,d=0):return ((x-512)/64,d,(288-y)/64)
    def vine(ps,d,r,m):
        line("stem",[xyz(x,y,d) for x,y in ps],r/64,m)
    def rosette(x,y,r,d,m):
        for j in range(5):
            a=tau*j/5
            o=oval(*xyz(x+r*.623*sin(a),y+r*.623*cos(a),d),r*.26/64,r*.23/64,r*.57/64,m)
            o.rotation_euler.y=-a
        pearl(xyz(x,y,d-.052),r*.33/64,pollen)
    def leafblade(x,y,w,h,bow,d,mat):
        pts=[];v=[];f=[]
        for k in range(26):
            q=k/25;u=x+q*w;z=y+q*h-bow*sin(q*pi)
            width=.131*h*sin(q*pi)**.84
            pts.append((u,z))
            for j in range(-2,3):
                v.append(xyz(u+width*j*.72,z-width*.17*j,d+.081*abs(j)+.037*sin(17*q+j)))
                if k and j>-2:
                    i=len(v)-1;f.append((i-6,i-5,i,i-1))
        mesh("leaf",v,f,mat)
        vine(pts,d-.034,1.03,filament)
    def bell(x,y,d,r,m):
        # A ribbed flower cup, turned-up scallops, translucent throat.
        o=lathe("bell",xyz(x,y,d),[(0,.171*r),(.191*r,.148*r),(.251*r,.038*r),(.327*r,-.293*r),(.434*r,-.391*r),(.443*r,-.439*r),(.346*r,-.392*r),(.271*r,-.319*r),(.193*r,.013*r),(0,.041*r)],m,48)
        for i in range(9):
            a=tau*i/9
            z=xyz(x,y,d)
            line("petal",[(z[0]+h*r*cos(a),z[1]+h*r*sin(a),z[2]+q*r) for h,q in [(.118,.161),(.249,.076),(.31,-.194),(.437,-.409)]],.013,pearlwhite)
            oval(z[0]+.411*r*cos(a),d+.411*r*sin(a),z[2]-.413*r,.088*r,.089*r,.056*r,pearlwhite)
        for i in range(3):
            u=(i-1)*r*.181
            line("style",[(z[0],d,z[2]),(z[0]+u,d-.034,z[2]-.518*r)],.011,pollen)
            pearl((z[0]+u,d-.034,z[2]-.518*r),.051*r,ember)
        oval(*xyz(x,y-9*r,d),.143*r,.151*r,.101*r,green)
    if beat==1:
        # Recurve plucks, golden lacing, reeds and an oval sound hole.
        rail=[]
        for j in range(11):
            x=442+32*j
            y=125+62*sin(.421*j)-3*j
            rail.append((x,y))
        vine([(353,158),(363,116),(391,103)]+rail+[(814,86),(837,126),(811,151),(791,131),(806,119)],0,20,walnut)
        for m,dy,r in [(brass,-18,3.4),(brass,17,2.1),(claret,0,7),(seam,9,1.31)]:
            vine([(366,140+dy),(391,107+dy)]+[(x,y+dy) for x,y in rail]+[(809,86+dy),(833,113+dy)],-.267,r,m)
        for j,(x,y) in enumerate(rail):
            pivot(*xyz(x,y,-.341),.116)
            pearl(xyz(x,y+2,-.508),.044,cream)
            line("shaft",[xyz(x,y+12,.089),xyz(x,y-29,.086)],.036,pewter)
            oval(*xyz(x,y-34,.06),.111,.141,.071,cream)
            if j:rosette(x-16,y-4-.19*(y-rail[j-1][1]),4.1,-.393,cream)
        for dx,d,r,m in [(0,0,14,green),(-7,-.166,4.7,filament),(12,-.116,3.7,brass),(-14,-.106,3.1,brass)]:
            vine([(396+dx,128),(411+dx,229),(396+dx,341),(406+dx,412),(450+dx,444)],d,r,m)
        for k in range(11):
            x=401+7*cos(.561*k)
            vine([(x-16,144+k*24),(x,153+k*24),(x+9,159+k*24)],-.261,1.7,brass)
        vine([(785,89),(814,182),(832,253),(812,327),(785,416),(713,465)],0,22,walnut)
        for i,m in enumerate([brass,claret,copper,oak,brass]):
            dx=(i-2)*8
            vine([(785+dx,89),(814+dx,182),(832+dx,253),(812+dx,327),(785+dx,416),(713+dx,465)],-.316,3.4,m)
        for i in range(19):
            y=135+14*i
            x=829-.00226*(y-251)**2
            if i%3==1:rosette(x,y,9,-.421,mauve)
            else:pearl(xyz(x,y,-.401),.046,brass)
        for h,r,m in [(14,26,walnut),(38,8,copper),(49,4,brass),(-9,6,brass),(-2,4,ebony)]:
            vine([(411,428+h),(488,439+h),(658,439+h),(783,421+h)],-.061,r,m)
        for j in range(11):
            x=442+32*j
            y=439-13*((x-581)/164)**2
            pivot(*xyz(x,y,-.443),.092)
            if j%2:rosette(x+3,y+19,10,-.47,cream)
        for j in range(4):
            x=461+j*83
            oval(*xyz(x,455,-.479),.206,.064,.124,ebony)
            oval(*xyz(x,455,-.534),.139,.05,.081,brass)
            oval(*xyz(x,455,-.573),.107,.042,.056,ebony)
        for i in range(2):
            vine([(51,521+6*i),(189,446+4*i),(306,406+3*i),(417,421+3*i),(623,477+i*6),(898,458),(1051,533)],.172,11-6*i,green if i==0 else filament)
        for k in range(4):
            leafblade(176+41*k,479-13*k,-141+71*k,-71-37*k,31,.24,green if k%2 else leaf)
            leafblade(831+k*31,484,(-1)**k*97,-131-47*k,31,.59,leaf2 if k%2 else green)
        for side in [-1,1]:
            for k in range(9):
                rosette(88+(side+1)*407+19*cos(k*2.57),422+k*14,10+k*.73,-.41,cream if k%2 else lilac)
    else:
        for x,side in [(40,1),(999,-1)]:
            vine([(x,593),(x-21*side,352),(x+31*side,127),(x+70*side,62),(x+149*side,40),(x+201*side,78)],0,5,green)
            for j in range(7):
                x1=x+(11+j*j*5)*side
                y=47+4.74*(j-4)**2
                vine([(x1,y),(x1+21*side,y+3),(x1+28*side,y+25+j*3)],.02,1.41,filament)
                bell(x1+28*side,y+33+j*3,0,.641+.211*sin(j*1.341),cream if j%2 else lilac)
            for j in range(5):leafblade(x,586,side*(17+47*j),-439+j*65,84,-.193*j,green if j%2 else leaf2)
            for i in range(63):
                r=rnd.uniform(.027,.077)
                pearl(xyz(x+side*rnd.uniform(-21,134),rnd.uniform(381,584),-.64),r,dew)
    light((-4.871,-5.421,3.619),(-2,0,0),(1,.691,.324),416,4.31,2.311)
    light((4.576,-4.111,-1.683),(1,0,0),(.364,.547,1),381,2.114,4.117)
    light((3.139,2.871,4.037),(1,0,0),(.713,.931,1),761,6.401,3.311)
    light((2.017,-2.181,3.793),(2,0,1),(1,.649,.32),173,3.119,1.19)
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
