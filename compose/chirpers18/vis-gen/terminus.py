"""Night Bus Window. The bathyscaphe railway. Side / windscreen / station."""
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
if not beat:
    size=12.25;target=(0,0,.471)
    for z,h,w,m in [(-1.02,.306,8.927,iron),(-.846,.13,9.134,brass),(-.704,.179,8.913,claret),(-.217,.771,8.667,verdigris),(.184,.06,8.741,brass),(.753,1.123,8.417,walnut),(1.338,.163,8.683,verdigris),(1.445,.051,8.747,brass)]:
        block("coach",(0,0,z),(w,1.467,h),m,min(.067,h*.27))
    for i in range(8):
        x=-3.617+i*1.027
        block("glow",(x,-.783,.773),(.912,.103,.964),alabaster,.079)
        block("top-light",(x,-.851,1.108),(.902,.031,.063),brass,.011)
        for side in [-1,1]:block("lead",(x+side*.213,-.849,1.196),(.027,.032,.153),oak)
        block("upright",(x-.487,-.776,.756),(.094,.161,1.153),verdigris,.013)
        for h in [.313,1.203]:block("foot",(x-.491,-.843,h),(.118,.132,.101),brass,.009)
        if i not in [2,6]:
            u=x+rnd.uniform(-.22,.22);h=rnd.uniform(.554,.772)
            oval(u,-.873,h,.096,.113,.113,walnut)
            oval(u,-.879,h-.235,.184,.094,.182,walnut)
            if i%2:oval(u,-.884,h+.072,.163,.127,.022,iron)
        block("beading",(x,-.748,-.215),(.943,.052,.49),brass,.03)
        block("panel",(x,-.78,-.215),(.898,.054,.448),verdigris,.024)
        for k in [-1,1]:
            line("inlay",[(x,-.823,-.218),(x+.127*k,-.823,-.123),(x+.357*k,-.823,-.236),(x+.277*k,-.823,-.262),(x+.239*k,-.823,-.229)],.012,seam)
        pearl((x,-.824,-.219),.065,brass)
    for n in (-1,1):
        x=n*4.124
        oval(x,0,.237,1.069,.703,1.198,verdigris)
        hatch(x+.37*n,-.631,.457,.392)
        for j in range(7):
            a=(-.656+j*.194)
            line("cap",[(x+n*1.036*cos(a),-.218,.21+1.177*sin(a)),(x+n*.857*cos(a),-.506,.211+1.176*sin(a)),(x+n*.693*cos(a),-.606,.213+1.177*sin(a))],.022,brass)
        for h in [-.269,.347]:
            oval(x+n*1.046,0,h,.141,.151,.154,brass)
            oval(x+n*1.174,0,h,.104,.093,.118,ember if n==1 else rose)
        block("step",(x,-.701,-1.127),(1.34,.513,.074),walnut,.015)
        for k in range(6):block("slat",(x-.511+.21*k,-.958,-1.119),(.136,.071,.061),brass)
        for dx in [-1,1]:
            u=n*2.864+dx*.654
            wheel(u,-.396,-1.233,.578,.237,iron)
            wheel(u,-.614,-1.233,.526,.184,claret)
            ring(u,-.834,-1.233,.491,.036,pewter)
            for i in range(14):
                a=i*tau/14
                o=block("spoke",(u+.299*cos(a),-.824,-1.233+.299*sin(a)),(.371,.043,.036),brass,.008)
                o.rotation_euler.y=-a
            pivot(u,-.857,-1.233,.171)
        block("rod",(n*2.864,-1.012,-1.233),(1.427,.062,.081),pewter,.013)
        for h in [1.501,1.804]:block("railing",(n*2.672,-.341,h),(3.269,.048,.036),brass)
        for j in range(11):block("rail",(n*(1.142+j*.312),-.341,1.659),(.034,.041,.329),brass)
        spire(n*4.238,1.421,.42,-.271,brass)
    block("canopy",(0,0,1.617),(7.211,1.031,.28),walnut,.136)
    block("vents",(0,-.563,1.623),(6.994,.063,.147),glacier,.021)
    for k in range(26):block("rib",(-3.372+k*.269,-.61,1.618),(.054,.066,.204),brass)
    lathe("tower",(0,0,1.64),[(.724,0),(.601,.277),(.53,.312),(.528,.742),(.661,.774),(.59,.819),(.442,.918),(.316,.991),(.102,1.048),(0,1.05)],copper)
    for r,h in [(.681,1.744),(.566,1.986),(.59,2.392)]:rim((0,0,h),r,.041,brass)
    for j in range(13):
        a=tau*j/13
        oval(.537*cos(a),.537*sin(a),2.191,.111,.112,.143,alabaster)
    line("periscope",[(0,0,2.57),(0,0,2.933),(.031,0,3.001),(.357,0,3.024)],.067,brass)
    oval(.382,0,3.024,.063,.129,.131,glacier)
    light((1.1,-4.8,5.73),(0,-.06,0),(.671,.828,1),376,4.227,1.327)
    light((-5.26,-3.53,.642),(0,0,0),(1,.541,.217),297,1.761,4.227)
    light((4.827,-2.513,-3.172),(1,0,0),(.339,.641,1),233,4.21,.73)
    light((2.827,1.814,3.142),(0,0,0),(1,.496,.228),511,5.61,1.831)

elif beat==1:
    target=(0,0,0);size=16
    # Inside the observation car. Oblong glass in a riveted brass rim.
    for side in [1,-1]:
        x=7.944*side
        block("pilaster",(x,0,0),(.944,.931,9.625),verdigris,.081)
        for i in range(16):
            h=-4.11+i*.557
            pivot(7.702*side,-.484,h,.093)
            line("cove",[(7.941*side,-.484,h),(7.83*side,-.486,h+.104),(7.839*side,-.493,h+.253),(7.991*side,-.491,h+.404)],.024,brass)
        for i in [0,1]:
            z=1 if i else -1
            for k in range(4):
                r=1.823+.169*k
                line("quarter",[(side*(5.42+r*cos(j*pi/44)),-.269-.028*k,z*(1.861+r*sin(j*pi/44))) for j in range(23)],.129,[brass,iron,copper,walnut][k])
        for r,m in [(1.812,brass),(1.995,walnut),(2.192,iron)]:
            block("rubber",(side*(5.42+r),-.221,0),(.193,.236,3.782),m,.02)
        for j in range(12):pearl((side*7.273,-.388,-1.884+j*.336),.037,cream)
        for k in range(2):
            z=3.731 if k else -3.239
            block("plate",(side*6.981,.106,z),(2.091,.242,2.242),iron,.431)
        block("bench",(side*5.891,-.463,-3.933),(4.037,1.196,1.523),walnut,.117)
        x=side*5.27
        z=-3.218
        wheel(x,-.776,z,.881,.457,iron)
        ring(x,-1.231,z,.811,.091,brass)
        wheel(x,-1.204,z,.732,.06,cream)
        for k in range(41):
            a=(k-20)*.116
            r=.586 if k%5 else .526
            o=block("division",(x+r*sin(a),-1.277,z+r*cos(a)),(.022 if k%5 else .041,.03,.083 if k%5 else .212),claret if k>=34 else ink,.004)
            o.rotation_euler.y=a
        pivot(x,-1.279,z,.123)
        for j in range(3):
            u=side*(6.517+.389*j)
            wheel(u,-1.036,-3.429,.17,.097,brass)
            oval(u,-1.151,-3.429,.113,.09,.117,[ember,rose,glacier][j])
        for j in range(6):
            block("vent",(side*5.707,-1.066,-4.094+j*.061),(.654,.067,.036),brass,.008)
        for h,r in [(3.767,.116),(3.949,.053),(4.267,.047)]:
            block("awning",(side*3.653,-.34,h),(7.417,.21,r*2),brass,.018)
        for k in range(17):pivot(side*(.333+k*.385),-.326,4.132,.047)
        for k in range(2):
            u=side*(7.081-.247*k)
            line("hydraulics",[(u,-.64,-3.094),(u,-.63,-2.32),(u+.22*side,-.592,-1.717),(u+.223*side,-.55,1.868),(u-.347*side,-.313,3.627)],.069,copper if not k else brass)
            for h in [-1.372,.734,1.562]:
                lathe("band",(u+.22*side,-.593,h),[(.093,-.136),(.092,-.1),(.08,-.064),(.08,.074),(.091,.102),(.093,.121)],iron if not k else brass)
    block("top",(0,0,4.319),(16.15,.669,1.113),walnut,.119)
    block("lip",(0,-.192,-3.968),(16.121,1.211,1.122),verdigris,.068)
    block("sill",(0,-.824,-3.581),(8.439,.153,.137),brass,.028)
    # Motor mount at (512,38).
    pivot(0,-.621,3.908,.341)
    for i in range(3):
        x=1.13+.831*i
        block("toggle",(x,-1,-4.127),(.641,.203,.583),iron,.031)
        wheel(x,-1.138,-4.127,.174,.284,brass)
        oval(x,-1.436,-3.971,.135,.098,.173,claret if i else verdigris)
    hatch(-2.833,-.914,-4.227,.518)
    light((-6.152,-3.31,1.528),(-4.624,0,-2.53),(1,.571,.241),196,.696,4.21)
    light((3.017,-3.431,2.731),(5,0,-1.001),(.341,.61,1),261,3.001,1.344)
    light((.193,-4.12,-2.14),(0,0,-3.412),(1,.527,.155),131,3.836,1.17)
else:
    target=(0,0,0);size=18
    # The station has no lettering, only the clock above the arch.
    for i,r in enumerate([3.015,3.162,3.392,3.586,3.832,4.043]):
        m=[brass,verdigris,copper,ink,verdigris,brass][i]
        line("arch",[(r*cos(pi*j/64),i*.121,r*sin(pi*j/64)-.424) for j in range(65)],.084 if not i else .147,m)
        for side in [-1,1]:
            block("post",(side*r,i*.121,-2.631),(.216,.278,4.496),m,.033)
    for j in range(39):
        a=(j+.5)*pi/39
        o=block("bracket",(3.636*cos(a),-.02,3.636*sin(a)-.424),(.966,.079,.048),brass)
        o.rotation_euler.y=-a
        pearl((3.24*cos(a),-.093,3.24*sin(a)-.424),.057,alabaster)
    for side in [-1,1]:
        x=side*3.86
        for z,r,h in [(-4.466,.761,.467),(-2.767,.46,.101),(-1.309,.424,.081),(-.513,.577,.214)]:
            block("cornice",(x,-.121,z),(r*2,.84,h),brass,.031)
        for i in range(4):
            u=side*(4.889+1.039*i)
            block("parapet",(u,0,-3.141),(1.041,.911,2.712),walnut,.13)
            for k in range(3):
                block("blown glass",(u,.151,-1.109+1.277*k),(.968,.123,1.192),alabaster,.094)
                block("sash",(u,.033,-1.109+1.277*k),(.039,.076,1.212),iron,.013)
                block("sash",(u,.033,-1.159+1.277*k),(.97,.076,.052),iron,.014)
            oval(u,.233,2.12,.562,.51,.781,verdigris)
            spire(u,2.72,.484,.233,brass)
            for k in range(6):pearl((u-.38+.151*k,-.321,2.078),.056,cream)
            block("pier",(u-.502,0,-1.232),(.148,.721,6.07),ink,.031)
            hatch(u,-.639,-2.841,.388)
        spire(x,1.331,1.624,.13,copper)
        for k in range(4):
            z=-2.553+k*.861
            oval(x,-.671,z,.126,.117,.273,ember)
        for z in [-3.78,1.871]:block("flashing",(6.03*side,-.271,z),(4.756,.759,.138),brass,.036)
    z=3.72
    wheel(0,-.252,z,.978,.251,iron)
    wheel(0,-.543,z,.82,.054,alabaster)
    ring(0,-.528,z,.892,.071,brass)
    for i in range(12):
        a=tau*i/12
        o=block("hours",(.67*sin(a),-.638,z+.67*cos(a)),(.053,.106,.173),iron)
        o.rotation_euler.y=a
    for i in [-.54,1.761]:
        o=block("hand",(.291*sin(i),-.686,z+.291*cos(i)),(.069,.081,.661),ink)
        o.rotation_euler.y=i
    pivot(0,-.691,z,.101)
    light((4,-6,4.3),(0,0,0),(.43,.62,1),531,3.17,4.79)
    light((-7,-4,.713),(-1,0,-.842),(1,.61,.243),374,2.01,4.224)
    light((-.031,-2.721,-3.12),(0,0,.1),(.296,.691,1),214,3.611,.693)
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
