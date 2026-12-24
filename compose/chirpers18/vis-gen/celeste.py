"""Loose Change. An upright with a rainwater escapement.
Blender 5.2.2, background, factory startup, CPU. Units relative to the felt crown.
Run with -- OUTPUT.png [samples [width [beat]]]. Never save a .blend in production.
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
scene.world.color=(.041,.062,.14)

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

from math import sqrt
from mathutils import Quaternion
flame=pigment("poppy felt",(.344,.008,.012),.876,0,157)
ivory=pigment("wool felt",(.773,.636,.424),.874,0,217)
frame=pigment("cast",(.463,.239,.061),.361,.754,14)
burnish=pigment("bronze",(.446,.142,.033),.262,.861,97)
wound=pigment("wrapped wire",(.618,.231,.042),.29,.85,142)
maple=pigment("maple",(.694,.318,.107),.57,0,-17)
steel=pigment("bridge pin",(.431,.519,.612),.238,.919,59)
garnet=pigment("garnet",(.531,.018,.003),.178,.416,27)
navy=pigment("dulcimer",(.011,.021,.049),.43,.071,63)
def post(a,b,r,m,n=16):
    delta=Vector(b)-Vector(a)
    o=lathe("post",a,[(0,0),(r,0),(r,delta.length),(0,delta.length)],m,n)
    o.rotation_mode="QUATERNION";o.rotation_quaternion=delta.to_track_quat("Z","Y")
    return o
def boss(x,y,z,r):
    m=lathe("stud",(x,y,z),[(0,0),(r,0),(r,.019),(r*.81,.036),(0,.038)],brass,36)
    m.rotation_euler.x=pi/2
    block("slot",(x,y-.038,z),(r*1.42,.019,r*.116),iron,.004).rotation_euler.y=rnd.uniform(-1.9,1.9)
def wall():
    block("soundboard",(0,4.181,1.365),(23,.62,14.2),navy,.13)
    for j in range(19):
        x=j-9
        block("rib",(x,3.74,1.528),(.77,.367,11),oak if j%2 else ebony,.12)
        for i in (-1,1):
            block("hairline",(x+i*.28,3.545,1.38),(.026,.056,11.5),brass,.01)
    for side in (-1,1):
        x=side*3.637
        for k,m in [(.742,oak),(.526,frame),(.427,iron),(.353,frame)]:
            block("brace",(x,2.3+k,2.01),(k,.639,10.66),m,.064).rotation_euler.y=side*.229
        for j in range(9):
            boss(x+side*.227*(j-4),2.309,j-2,.091)
    for z in (-.93,3.61,4.694):
        block("hitch",(0,1.87,z),(19,.61,.564),frame,.093)
        for i in (-1,1):
            block("gilt",(0,1.552,z+.189*i),(19,.044,.033),brass,.009)
        for j in range(-14,15):
            x=j*.469
            post((x,1.561,z),(x,1.174,z+.046),.092,iron)
            for i in range(4):
                line("tuning coil",[(x+.108*cos(tau*k/20),1.505-.053*i-.0026*k,z+.033+.108*sin(tau*k/20)) for k in range(21)],.023,copper,False)
            boss(x,1.165,z+.046,.083)
    # Different speaking lengths across the bridge.
    for j in range(-25,26):
        x=j*.237
        for k in [-1,1]:
            a=Vector((x+.039*k,1.198,-1.92))
            b=Vector((x*1.19+.041*k-.225,1.259,6.147))
            radius=.012 if j>0 else .021
            post(a,b,radius,steel if j>0 else wound,12)
            if j<-6 and k>0:
                pts=[]
                for i in range(713):
                    p=a.lerp(b,.173+i/1212)
                    pts.append(p+Vector((.023*cos(.934*i),.023*sin(.934*i),0)))
                line("bass wrap",pts,.01,brass,False)
    for side in (-1,1):
        x=side*3.42
        for j in range(6):
            ang=j*pi/3
            p=block("pearl cut",(x+.439*cos(ang),.961,2.52+.439*sin(ang)),(.336,.081,.058),brass,.016)
            p.rotation_euler.y=-ang-.911
        for r,m in [(.368,iron),(.351,frame),(.297,lapis),(.241,brass),(.189,ebony)]:
            post((x,1.171,2.52),(x,.724+r,2.52),r,m,48)
        boss(x,.886,2.52,.136)
    for x in [-3.46,3.46]:
        post((x,-.101,-1.206),(x,-.101,4.27),.107,frame)
        for j in range(15):
            z=-.382+j*.316
            rim((x,-.101,z),.119+.02*cos(j*pi/4),.018,brass)
        for j in range(3):
            y=.071*j
            line("strut",[(x,.016,-1.16),(x*.84,.012,.215),(x*.953,.015,1.53),(x*1.334,.014,2.916)],.051+(.02*j),[iron,copper,brass][j])
    # Damper rail, underfelt and hammer shanks.
    for j in range(-7,8):
        x=j*.744
        block("check",(x,.734,.043),(.558,.274,.466),ebony,.061)
        block("back felt",(x,.848,.31),(.511,.189,.112),flame,.028)
        post((x,.661,-.061),(x,.519,1.121),.031,brass)
        block("cloth",(x,.583,.76),(.119,.124,.491),garnet,.021)
    # Crown moulding. Beading and an inlaid leaf above each note.
    for j in range(-32,33):
        x=j*.198
        pearl((x,1.542,3.865),.039,brass)
    for j in range(-4,5):
        x=j*.746
        line("brindle",[(x-.315,.271,-.236),(x,.171,-.427),(x+.315,.271,-.236)],.03,brass)
    block("fallboard",(0,-.761,-1.016),(14,.672,1.24),oak,.133)
    block("strip",(0,-.767,-.352),(13.61,.731,.099),iron,.029)
    block("baize",(0,-.689,-.263),(13.76,.747,.147),flame,.037)
    for i in (1,2):
        block("gold",(0,-1.109,-.46-i*.074),(12.94,.027,.024),brass,.009)
def key(x):
    block("action",(x,-.218,-.097),(.639,.644,1.519),maple,.064)
    for j in (-1,1):
        block("edge",(x+j*.225,-.555,-.059),(.034,.03,1.206),oak,.014)
    for j in range(3):
        block("stripe",(x,-.551,.154+j*.064),(.456,.021,.021),brass,.004)
    boss(x,-.559,.004,.117)
    for w,d,h,z,m,r in [(.716,.701,.636,.657,oak,.145),(.721,.712,.575,.73,flame,.157),(.711,.704,.547,.865,ivory,.155)]:
        block("crown",(x,-.247,z),(w,d,h),m,r)
    # Nested arches on the overfelt, parallel to the hammer's grain.
    for a,w,z,mat in [(.251,.053,.839,flame),(.194,.051,.834,oak),(.14,.042,.825,maple)]:
        line("loop",[(x+a*cos(i*pi/18),-.596,z+.144*sin(i*pi/18)) for i in range(19)],w,mat,False)
    post((x,-.584,.81),(x,-.642,.81),.129,maple,32)
    boss(x,-.651,.81,.061)
    for j in range(53):
        px=x+rnd.uniform(-.289,.289)
        y=rnd.uniform(-.515,.039)
        z=1.121+rnd.uniform(-.004,.013)
        line("wisp",[(px,y,z),(px+rnd.uniform(-.019,.019),y-.014,z+.034)],.0026,ivory,False)
if beat==0:wall()
else:
    scene.render.film_transparent=True
    scene.render.image_settings.color_mode="RGBA"
    for j in range(-6,7):key(j*.746)
cam=put("ivories",bpy.data.cameras.new("glass"))
cam.data.type="ORTHO";cam.data.ortho_scale=7.82
cam.location=(.74,-14,4.815)
centre=Vector((0,0,1.778))
cam.rotation_euler=(centre-cam.location).to_track_quat("-Z","Y").to_euler()
scene.camera=cam
light((-4.786,-1.397,3.54),(-2,.6,.971),(1,.464,.125),221,2.561,1.358)
light((2.157,-1.966,4.83),(2,.72,1.533),(.284,.507,1),243,1.532,2.621)
light((-.88,-3.058,2.27),(0,0,.675),(.35,.617,1),43,.727,4.113)
light((.16,1.091,1.937),(.164,-.962,.867),(1,.739,.311),187,2.581,.416)
bpy.context.view_layer.update()
def pin(v):
    p=world_to_camera_view(scene,cam,Vector(v))
    return [round(width*p.x,4),round((1-p.y)*scene.render.resolution_y,4)]
out={"version":bpy.app.version_string,"objects":len(scene.objects),"crowns":[pin((j*.746,-.247,1.141)) for j in range(-6,7)],"keys":[pin((j*.746,-.646,.81)) for j in range(-6,7)]}
print(out,flush=True)
bpy.ops.render.render(write_still=True)
with dest.with_suffix(".json").open("x") as f:json.dump(out,f)
