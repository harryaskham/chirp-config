"""The Long Way Round. Tide watch and cloisonne fish."""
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
if beat:
    # The hands of a watch, one of them made of fire.
    size=10.4
    red=beat==1
    back,main,shine,ridge,vein=(claret,scarlet,amber,brass,seam) if red else (lapis,aqua,pearlwhite,pewter,glacier)
    def cross(x):
        f=(x+2.03)/6.09
        return .174+1.119*max(0,4*f*(1-f))**.597*(.356+f)
    def axis(x):return .071+.153*cos(.761*x)
    def depth(x,z):return -.682*sqrt(max(.002,cross(x)**2-(z-axis(x))**2))
    v=[];faces=[]
    for i in range(81):
        x=-2.03+i*6.09/80
        for j in range(64):
            a=tau*j/64
            v.append((x,.669*cross(x)*cos(a),axis(x)+cross(x)*sin(a)))
            if i:
                k=i*64+j;l=i*64+(j+1)%64
                faces.append((k,k-64,l-64,l))
    mesh("baked enamel",v,faces,main if red else pearlwhite)
    # Each domed scale overlaps its neighbour. Edge is a separate gold wire.
    for i in range(19):
        x=2.126-i*.217
        for j in range(-5,6):
            t=(j+.5*(i%2))*.171
            r=cross(x);z=axis(x)+r*t
            y=depth(x,z)
            a=.234+.06*sin(i*.24)
            b=.137*r
            pat=cos(x*2.06+3.11*t)+.418*sin(7*t-x*2.524)
            color=shine if pat>.34 else back if pat<-.722 else main
            if red and t<-.57:color=pearlwhite
            if not red and t>.61:color=lapis
            el=oval(x,y-.041,z,a,.071,b,color)
            el.rotation_euler.x=-.54*t
            pts=[]
            for m in range(-4,5):
                h=m*.313
                u=x-a*.94*cos(h);w=z+b*.989*sin(h)
                pts.append((u,y-.088+.47*t*(w-z),w))
            line("filigree",pts,.012,ridge)
    for x in [2.103,2.348]:
        line("operculum",[(x-.391*cos(j*.189),depth(x-.391*cos(j*.189),axis(x)+1.098*sin(j*.189))-.144,axis(x)+1.098*sin(j*.189)) for j in range(-7,8)],.071 if x<2.2 else .027,ridge)
    x=3.108;z=.337;y=depth(x,z)
    oval(x,y+.013,z,.504,.211,.509,back)
    ring(x,y-.204,z,.412,.071,ridge)
    oval(x,y-.187,z,.38,.233,.38,jewel if red else aqua)
    oval(x,y-.311,z,.292,.181,.308,ink)
    for dx,dz,r in [(.054,.181,.072),(-.047,.141,.044),(-.121,-.171,.029)]:
        oval(x+dx,y-.486,z+dz,r,.031,r,alabaster if red else glacier)
    for j in range(19):
        a=j*tau/19
        pearl((x+.404*cos(a),y-.267,z+.404*sin(a)),.021,cream)
    for side in [-1,1]:
        oval(4,0,-.069+side*.092,.143,.174,.092,ridge)
        line("whisker",[(4.031,-.137,-.148),(4.17,-.303,-.414),(4.086,-.394,-.716),(3.68,-.462,-.831),(3.477,-.522,-.819)],.014 if side==1 else .019,brass)
    for j in range(7):
        x=2.743+j*.111;z=-.226-.128*cos(j*.72)
        pearl((x,depth(x,z)-.029,z),.044 if j%3 else .068,ridge)
    def fan(p,n):
        v=[];faces=[]
        for j in range(n+1):
            row=[p(j/n,i/12) for i in range(13)]
            line("rib",row,.016 if j%3 else .028,ridge if j%3 else vein)
            for i,q in enumerate(row):
                v.append(q)
                k=len(v)-1
                if i>0 and j>0:faces.append((k,k-1,k-14,k-13))
        mesh("veil",v,faces,shine if not red else scarlet)
        for f in [.81,.983]:line("hem",[p(j/n,f) for j in range(n+1)],.017,ridge)
    for d in [-1,1]:
        def tail(q,u):
            tip=2.079+q*.741+.16*cos(19*q)
            return (-1.87-tip*u,-.03+.13*sin(u*5+q*3),axis(-1.87)+d*(q*.209+(.231+1.413*q)*u+.521*sin(3.5*u)*u))
        fan(tail,17)
    fan(lambda q,u:(1.996-3.01*q-u*(.569+.97*q),.011+.07*sin(q*9),axis(1.996-3.01*q)+cross(1.996-3.01*q)-.143+(.31+.591*sin(q*3.86))*u),21)
    fan(lambda q,u:(1.73-.337*q-1.371*u-.721*u*q,-1.017-.41*u,-.32-.191*q-(.201+1.063*q)*u+.143*sin(u*5)),11)
    fan(lambda q,u:(-.061-.661*q-u*1.144,-.13-.248*u,-.611+.226*q-(1-.544*q)*u),8)
    light((.48,-4.281,4.661),(1,0,0),(1,.79,.511),358,4.663,.96)
    light((4.087,-4.617,.202),(1,0,0),(.616,.867,1),274,1.44,3.122)
    light((-4.726,-3.127,-2.743),(-1,0,0),(1,.378,.233) if red else (.239,.589,1),271,.981,3.66)
    light((-.313,1.301,3.814),(0,0,0),(.369,.832,1),581,4.71,1.073)

else:
    size=11.5;scene.render.resolution_y=width
    # Open-centre pocket watch. One firelit bay behind each hour.
    def annulus(r,h,q,d,m):
        o=lathe("bezel",(0,0,0),[(r,h),(q,h),(q,d),(r,d),(r,h)],m,192)
        o.rotation_euler.x=pi/2
    annulus(3.571,-.3,4.523,.241,walnut)
    annulus(3.72,.18,4.29,.274,lapis)
    for r,y,d,m in [(4.528,-.031,.217,copper),(4.557,-.172,.136,brass),(4.476,-.315,.098,ink),(4.352,-.261,.087,brass),(4.263,-.287,.034,cream),(3.73,-.331,.076,brass),(3.641,-.361,.056,copper),(3.583,-.32,.042,brass)]:
        ring(0,y,0,r,d,m)
    for i in range(120):
        a=tau*i/120
        x=sin(a);z=cos(a)
        pearl((4.463*x,-.411,4.463*z),.061 if i%5 else .084,brass if i%5 else pewter)
        if i%2:continue
        if i%10:
            o=block("minute",(3.892*x,-.287,3.892*z),(.037,.053,.181),seam,.009)
            o.rotation_euler.y=a
            u=oval(4.134*x,-.321,4.134*z,.056,.053,.096,brass)
            u.rotation_euler.y=a
        else:
            # Tiny four-pane houses, pointing inwards.
            def place(dx,dy,dz):return ((4+dz)*x+dx*z,dy,(4+dz)*z-dx*x)
            def radial(w,h,dx,dz,m,depth=-.321,tilt=0):
                o=block("hour",place(dx,depth,dz),(w,.069,h),m)
                o.rotation_euler.y=a+tilt
            radial(.408,.431,0,.007,brass)
            radial(.343,.349,0,.017,walnut,-.362)
            for j in [-1,1]:
                for k in [-1,1]:
                    radial(.129,.134,j*.077,.014+k*.081,alabaster,-.413)
                radial(.349,.082,j*.117,-.238,copper,-.381,-j*.49)
                line("arabesque",[place(j*u,-.324,v) for u,v in [(.224,.211),(.377,.12),(.458,-.104),(.527,-.126),(.577,-.067),(.541,-.038)]],.026,brass)
            radial(.074,.176,.162,-.267,brass,-.341)
            pearl(place(0,-.458,-.292),.059,ember)
    for i in range(24):
        a=tau*(i+.5)/24
        pivot(4.316*cos(a),-.294,4.316*sin(a),.078)
    lathe("winder",(0,0,4.597),[(.168,0),(.194,.031),(.194,.131),(.136,.141),(.133,.211),(.239,.236),(.244,.443),(.134,.503),(0,.511)],brass)
    for i in range(24):
        a=tau*i/24
        oval(.237*cos(a),.237*sin(a),4.964,.027,.027,.121,copper)
    ring(0,.033,5.017,.547,.076,brass)
    for j in [-1,1]:
        for i in range(4):
            o=oval(j*(.437+i*.137),-.189,4.636-i*.071,.239,.113,.071,brass if i%2 else copper)
            o.rotation_euler.y=-j*.563
    light((-3.74,-4.31,4.68),(0,0,0),(1,.725,.457),467,1.8,4.71)
    light((4.461,-3.012,-1.375),(0,0,0),(.336,.621,1),471,2.361,3.411)
    light((.626,-4.128,-5.703),(0,0,0),(1,.423,.16),267,3.161,.937)
    light((.101,1.812,4.461),(0,0,0),(.671,.847,1),687,4.223,1.147)
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
