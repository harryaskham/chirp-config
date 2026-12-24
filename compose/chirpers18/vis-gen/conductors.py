"""One Stop Short. The Conductors. 0 carriage, 1 cast, 2 winding gear.
Blender 5.2.2, 1 thread, transparent orthographic plates.
"""
import json
from math import cos, pi, sin, tau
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
def leg(x,y,top,r=.046,m=oak):
    lathe("lathe",(x,y,0),[(r,0),(r,.062),(.61*r,.093),(.89*r,top-.158),(r*1.21,top-.062),(r,top)],m,14)
def table(x,y,z,w,d):
    for i in (-1,1):
        for j in (-1,1):
            leg(x+i*(w*.5-.11),y+j*(d*.5-.124),z,.058)
    block("apron",(x,y,z-.133),(w-.172,d-.178,.185),oak,.02)
    block("top",(x,y,z),(w,d,.086),oak,.017)
    block("inset",(x,y-d*.5,z),(w-.07,.012,.014),brass,.005)
def bulb(x,y,z,power,c):
    d=bpy.data.lights.new("pool","POINT")
    d.energy=power;d.color=c;d.shadow_soft_size=.247
    o=put("pool",d);o.location=(x,y,z)
def shade_at(x,y,z,tablelamp=False):
    if tablelamp:base=.067;length=z
    else:base=z+.258;length=2.987
    lathe("cord",(x,y,base),[(.022,0),(.022,length-base)],brass if tablelamp else ebony,12)
    lathe("lamp",(x,y,z),[(.313,0),(.222,.289),(.041,.312),(.043,.362),(0,.367)],shade,36)
    for h,r in [(0,.313),(.268,.224)]:rim((x,y,z+h),r,.013,brass)
    pearl((x,y,z-.054),.072,ember)
    if tablelamp:lathe("foot",(x,y,0),[(0,.01),(.174,.01),(.177,.069),(.046,.094)],iron,24)
    bulb(x,y,z-.162,39,(1,.453,.134))
def flower(x,y,z,r,h,m=lapis,n=17):
    lathe("ceramic",(x,y,z),[(.72*r,0),(r,r*1.53),(r*1.08,1.57*r),(1.07*r,1.73*r),(0,1.73*r)],m,24)
    for j in range(n):
        a=j*2.397
        start=Vector((x,y,z+1.53*r))
        d=h*rnd.uniform(.37,.63)
        v=Vector((d*cos(a),d*sin(a),h*rnd.uniform(.39,1.05)))
        mid=start+.62*v+Vector((0,0,h*.117))
        cross=.089*h*Vector((sin(a),-cos(a),.43))
        line("rib",[start,mid,start+v],.005,leaf2)
        mesh("blade",[start+v*.21,mid+cross,mid-cross,start+v,mid+Vector((0,0,.04))],[(0,1,4),(0,4,2),(1,3,4),(2,4,3)],leaf if j%2 else moss)
        if j%4==0:pearl(start+v,.043,rose)
def picture(x,z,w,h,col):
    block("frame",(x,1.022,z),(w,.087,h),oak,.02)
    block("mount",(x,.964,z),(w-.087,.039,h-.091),linen,.007)
    block("print",(x,.938,z),(w-.157,.023,h-.169),col,.003)
    a=pearl((x+w*.143,.914,z+h*.129),.093,sugar);a.scale.y=.15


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
def dress(x,z,m,g,cold):
    # registration: hips at z-.46, collar at z+.423
    lathe("tunic",(x,0,z),[(0,-.542),(.343,-.542),(.346,-.486),(.289,-.176),(.361,.061),(.398,.214),(.338,.319),(.201,.396),(.131,.413),(.123,.542),(0,.545)],m)
    for r,h in [(.346,-.508),(.325,-.399),(.298,-.219),(.151,.42)]:
        rim((x,0,z+h),r,.016,brass)
    lathe("belt",(x,0,z),[(.318,-.321),(.311,-.187)],ink)
    block("buckle",(x,-.32,z-.25),(.154,.041,.127),brass,.019)
    block("hole",(x,-.345,z-.25),(.091,.023,.066),night,.013)
    block("pin",(x-.017,-.357,z-.25),(.083,.02,.015),seam)
    for i in [-1,1]:
        oval(x+i*.348,-.027,z+.231,.144,.298,.073,brass)
        for j in range(5):
            a=pi*(.16+j*.18)
            line("epaulette",[(x+i*(.348+.123*cos(a)),-.261*sin(a),z+.21),(x+i*(.348+.142*cos(a)),-.274*sin(a),z+.103)],.011,seam)
        for j in range(4):
            oval(x+i*.093,-.384+j*.027,z+.231-j*.111,.034,.029,.034,brass)
        line("lapel",[(x+i*.166,-.133,z+.377),(x+i*.131,-.381,z+.218),(x,-.394,z+.13)],.014,cream)
    # leather shoulder strap, enamel punch and nickel coin cylinders
    line("belt",[(x-.3,-.138,z+.339),(x,-.423,z+.082),(x+.251,-.362,z-.204)],.032,walnut)
    x+=.274
    block("machine",(x,-.323,z-.237),(.291,.227,.214),iron,.024)
    for j in range(4):
        a=x-.099+j*.067
        lathe("coin tube",(a,-.456,z-.243),[(.028,-.064),(.031,.063),(.021,.091),(0,.095)],pewter)
        for h in [-.067,.047]:
            rim((a,-.457,z-.243+h),.029,.006,brass)
    block("ticket",(x,-.433,z-.386),(.12,.024,.112),cream,.004)
    block("stripe",(x,-.451,z-.397),(.104,.005,.021),g,.002)
    wheel(x-.511,-.339,z+.081,.067,.028,brass)
    oval(x-.511,-.383,z+.081,.039,.017,.039,glacier if cold else ember)
def crown(x,z,m,g,cold):
    # Slightly turned towards stage right, with a keyhole nose and visor.
    lathe("chin",(x,0,z),[(0,-.381),(.106,-.377),(.26,-.312),(.334,-.176),(.354,.046),(.344,.209),(.26,.304),(0,.356)],copper if not cold else pewter)
    oval(x+.048,-.227,z-.036,.301,.181,.234,ink)
    for i in [-1,1]:
        y=-.392 if i==-1 else -.364
        u=x+.074+i*.121
        ring(u,y,z,.081,.019,brass)
        wheel(u,y,z,.069,.021,night)
        oval(u+.016,y-.026,z+.011,.039,.013,.044,glacier if cold else ember)
        oval(u+.018,y-.043,z+.029,.011,.01,.011,cream)
        if i==-1:
            pivot(x-.33,-.01,z-.041,.088)
            for h in [.068,.111,.148]:
                ring(x-.33,-.06,z-.04,h,.008,brass)
        line("cheek",[(x+.071+i*.031,-.418,z-.093),(x+.071+i*.089,-.392,z-.133),(x+.071+i*.123,-.369,z-.111)],.012,seam)
    oval(x+.092,-.421,z-.062,.032,.057,.021,brass)
    if cold:
        for k in range(6):oval(x-.285+.069*k,.043,z-.189,.127,.185,.098,ink)
    lathe("band",(x,0,z),[(.357,.121),(.356,.235),(.431,.289),(.458,.363),(.421,.387),(.284,.439),(0,.461)],m)
    for r,h,w,ma in [(.358,.143,.028,ink),(.432,.292,.018,brass),(.353,.221,.022,g),(.449,.371,.011,seam)]:
        rim((x,0,z+h),r,w,ma)
    visor=oval(x+.049,-.293,z+.129,.374,.249,.041,ink)
    visor.rotation_euler.y=.042
    line("braid",[(x-.298,-.206,z+.203),(x+.03,-.394,z+.174),(x+.331,-.163,z+.211)],.019,seam)
    wheel(x+.06,-.402,z+.314,.092,.057,brass)
    for i in [-1,1]:
        for j in range(3):
            o=oval(x+.06+i*(.134-.014*j),-.391,z+.337-.026*j,.09-.013*j,.021,.013,brass)
            o.rotation_euler.y=-i*.219
    wheel(x+.06,-.461,z+.314,.052,.017,g)
    oval(x+.058,-.49,z+.314,.026,.012,.026,cream)
def hinge(x,z,m,g,n):
    # Local upper bearing to lower bearing is exactly .64 world units.
    radius=[.123,.095,.143,.102][n]
    lathe("turned sleeve",(x,0,z),[(0,-.37),(.073,-.37),(radius,-.263),(radius*.86,-.162),(radius*1.13,.164),(radius,.278),(.07,.333),(0,.356)],m if n<2 else ink)
    for h in [-.244,-.204,.198]:
        rim((x,0,z+h),radius*(1.06 if h>0 else .971),.014,brass)
    if n in (0,2):
        line("stripe",[(x+.033,-radius*.962,z-.201),(x+.033,-radius*1.091,z+.164)],.012,g)
    pivot(x,-radius*.76,z+.32,.104 if n<2 else .123)
    if n==1:
        oval(x,.013,z-.341,.113,.071,.116,cream)
        oval(x+.092,-.022,z-.332,.061,.056,.066,cream)
        for i in range(4):
            o=oval(x-.087+i*.052,-.023,z-.427+.006*i,.029,.031,.076-.009*i,linen)
            o.rotation_euler.y=.121
    if n==3:
        oval(x+.067,-.061,z-.318,.197,.142,.098,ink)
        oval(x+.094,-.061,z-.389,.211,.144,.041,walnut)
        oval(x+.188,-.062,z-.311,.11,.138,.064,night)
        for k in range(3):line("lace",[(x+.033+.021*k,-.187,z-.266-.021*k),(x+.056+.021*k,-.181,z-.244-.021*k)],.009,brass)
def bow(x,z,g):
    wheel(x,0,z,.083,.128,brass)
    for i in (-1,1):
        ring(x+i*.143,-.101,z,.127,.033,brass)
        ring(x+i*.143,-.105,z,.096,.011,g)
    wheel(x,-.125,z,.051,.036,iron)
walnut=pigment("calfskin",(.181,.038,.018),.375,.11,31)
if beat==1:
    # Four by four tiles. 1.28 per tile, 288 texels. Row pair per cast.
    size=5.12;target=(0,0,0)
    for n,(m,g) in enumerate([(vermilion,marine),(marine,vermilion)]):
        z=1.92-2.56*n
        dress(-1.92,z,m,g,n)
        crown(-.64,z,m,g,n)
        bow(.64,z,g)
        for i in range(4):hinge(-1.92+1.28*i,z-1.28,m,g,i)
        light((-1.61,-3,z+.872),(0,0,z-.387),(1,.681,.437),137,2.31,.683)
        light((2.46,-2.617,z+.35),(-.643,0,z),(.437,.657,1),97,.691,1.65)
        light((0,1.72,z-.384),(0,0,z),(1,.414,.11),86,1.717,.831)
    scene.render.resolution_y=width
else:
    target=(0,0,0);size=16
    # The upper-deck window is left genuinely open to passing scenery.
    for u in [-1,1]:
        x=u*6.791
        block("flank",(x,1.136,0),(2.113,.536,9.171),paint,.113)
        block("lacquer",(x,.853,0),(1.541,.124,8.741),marine,.071)
        for h,w in [(5.839,.068),(5.923,.054),(6.147,.044),(7.612,.043)]:
            block("brass",(u*h,.76,0),(w,.103,9.111),brass,.012)
        for j in range(19):pivot(u*6.114,.717,4.39-j*.499,.051)
        block("rail",(u*5.707,.973,.23),(.131,.25,6.614),oak,.049)
        for j in range(8):
            h=j*.777-2.261
            line("vent",[(u*6.392,.726,h),(u*6.982,.726,h),(u*7.194,.785,h+.05)],.036,iron)
            line("trim",[(u*6.39,.708,h-.056),(u*7.183,.708,h-.056)],.017,brass)
        for h in [-2.172,2.592]:
            wheel(u*5.969,.524,h,.288,.12,iron)
            wheel(u*5.969,.366,h,.232,.12,brass)
            wheel(u*5.969,.218,h,.173,.21,vermilion)
            oval(u*5.969,-.027,h,.132,.041,.119,rose)
        for z in [-2.676,3.328]:
            block("corner",(u*5.627,.984,z),(.421,.183,.323),walnut,.108)
            pivot(u*5.641,.78,z,.082)
    for z in [-2.936,3.511]:
        block("frame",(0,1.091,z),(11.72,.371,.268),walnut,.041)
        block("lip",(0,.877,z+.139),(11.73,.093,.063),brass,.022)
    block("roof",(0,1.43,4.183),(16.21,.576,1.171),paint,.181)
    line("signal cord",[(-7.905,.613,3.276),(-2.4,.61,3.059),(2.93,.61,3.133),(7.9,.613,3.272)],.029,garnet)
    line("pole",[(-7.987,.22,3.866),(7.987,.22,3.866)],.111,brass)
    for x in [-5.461,-3.763,3.763,5.461]:
        for z in [3.926,3.747,3.488]:
            block("loop",(x,.191,z),(.241,.33,.083),iron,.022)
        block("strap",(x,.226,3.462),(.157,.063,.751),walnut,.014)
        pivot(x,.155,3.213,.066)
        line("grip",[(x,.134,3.176),(x-.31,.129,2.521),(x-.227,.125,2.421),(x+.227,.125,2.421),(x+.31,.129,2.521),(x,.134,3.176)],.061,cream)
        line("handle",[(x-.221,.126,2.421),(x+.221,.126,2.421)],.079,vermilion)
    for x in [-2.313,2.313]:
        block("lamp",(x,.713,4.384),(2.496,.472,.236),walnut,.079)
        oval(x,.629,4.264,1.081,.303,.238,shade)
        for i in range(7):
            a=(i-3)*.28
            line("cage",[(x+a,.319,4.337),(x+a,.31,4.133),(x+a,.473,4.081)],.021,brass)
        bulb(x,.21,3.81,117,(1,.487,.163))
    # Winding drums with toothed wheels either side of the ticket tape.
    block("plinth",(0,.477,-3.942),(16.312,1.981,2.11),walnut,.161)
    block("felt",(0,-.611,-3.681),(16.312,.346,1.482),garnet,.04)
    for h in [-3.12,-3.418,-3.632,-4.409]:
        block("gilt",(0,-.879,h),(16.141,.145,.061),brass,.016)
    for k in range(27):
        pivot((k-13)*.619,-.913,-3.514,.057)
    for u in [-1,1]:
        for i in range(3):
            x=u*(5.269+i*.993)
            z=-3.681+.293*sin(1.7*i)
            r=[.866,.478,.656][i]
            for rad,d,m in [(r,-.97,ink),(r*.93,-1.071,copper),(r*.79,-1.222,iron)]:
                wheel(x,d,z,rad,.163,m)
            for j in range(20):
                a=tau*j/20
                o=block("cog",(x+r*.981*cos(a),-1.202,z+r*.981*sin(a)),(.21*r,.174,.143*r),brass,.012)
                o.rotation_euler.y=-a
                if not j%2:
                    o=block("spoke",(x+r*.486*cos(a),-1.397,z+r*.486*sin(a)),(.711*r,.141,.081*r),copper,.014)
                    o.rotation_euler.y=-a
            pivot(x,-1.493,z,r*.309)
        # fore-edge of a red moquette seat, with braid
        x=u*7.864
        block("seat",(x,-1.62,-.806),(1.129,.776,6.966),garnet,.24)
        line("piping",[(x-u*.568,-1.866,-4.481),(x-u*.56,-1.868,2.161),(x-u*.436,-1.855,2.579),(x,-1.843,2.69)],.048,brass)
    light((-.25,-4.47,2.331),(0,0,0),(.38,.527,1),249,5.447,1.641)
    light((-5.138,-3.421,-.734),(-5.193,.447,0),(1,.451,.172),143,1.123,4.225)
    light((5.313,-2.967,-1.26),(5.183,0,0),(1,.518,.16),127,1.13,4.266)
    light((0,-2.421,-2.424),(0,0,-3.2),(1,.441,.147),183,7.23,.572)
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
