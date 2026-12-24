"""Double Yellow. The treadle that made the street.
Blender 5.2.2, background, factory startup, CPU. World Y follows the length of the road.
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
scene.world.color=(.028,.066,.141)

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
chrome=pigment("cold rolled",(.43,.531,.652),.213,.94,146)
nickel=pigment("worn nickel",(.75,.737,.624),.178,.92,115)
red=pigment("stove enamel",(.291,.019,.025),.274,.437,46)
shell=pigment("japan black",(.014,.021,.031),.228,.377,41)
glaze=pigment("beetle blue",(.011,.102,.164),.231,.201,47)
amber=pigment("eye light",(.924,.436,.028),.31,.47,0,1.13)
oat=pigment("linen",(.771,.526,.21),.78,0,174)
def align(obj,axis):
    obj.rotation_mode="QUATERNION"
    obj.rotation_quaternion=Vector(axis).to_track_quat("Z","Y")
    return obj
def rod(a,b,r,mat,n=28):
    u=Vector(b)-Vector(a)
    return align(lathe("post",a,[(0,0),(r,0),(r,u.length),(0,u.length)],mat,n),u)
def screw(x,y,z,r,mat=brass):
    g=lathe("slot",(x,y,z),[(0,0),(r,0),(r,.032),(r*.76,.042),(0,.048)],mat,32)
    g.rotation_euler.x=pi/2
    block("cut",(x,y-.05,z),(r*1.48,.009,.014),iron,.002).rotation_euler.y=rnd.uniform(-1.1,.62)
# The split toe. A rounded ski bending up where the asphalt enters.
def shoe(x,w,ytoe):
    profile=[(.626,.148),(.139,.119),(-.263,.122),(ytoe+.156,.143),(ytoe+.068,.174),(ytoe,.236),(ytoe-.062,.233),(ytoe-.062,.172),(ytoe+.021,.083),(ytoe+.129,.027),(-.142,.016),(.62,.016)]
    pts=[(x+j*w*.5,y,z) for j in [-1,1] for y,z in profile]
    n=len(profile)
    fs=[tuple(range(n-1,-1,-1)),tuple(range(n,n+n))]
    for i in range(n):
        j=(i+1)%n
        fs.append((i,j,j+n,i+n))
    o=mesh("presser",pts,fs,nickel,False)
    be=o.modifiers.new("polished lip","BEVEL");be.width=.021;be.segments=4
    for k in [-1,1]:
        line("channel",[(x+k*w*.296,y,z+.003) for y,z in profile[:6]],.005,iron)
    screw(x,ytoe-.063,.211,.033)
for side in [-1,1]:
    shoe(side*.829,.179,-.561)
    shoe(side*.323,.184,-.74)
    block("bridge",(side*.571,.515,.135),(.689,.256,.2),chrome,.047)
    block("lug",(side*.823,.478,.289),(.152,.261,.419),nickel,.044)
    screw(side*.825,.351,.334,.06,iron)
rod((-1.028,.494,.433),(1.028,.494,.433),.086,chrome)
for side in [-1,1]:
    x=side*.783
    for off in [.016,.156,.213]:
        align(rim((x*1.0+side*off,.494,.433),.097,.014,brass),(1,0,0))
    rod((side*1.006,.494,.433),(side*1.073,.494,.433),.135,brass)
    ring=align(rim((side*1.073,.494,.433),.091,.019,iron),(1,0,0))
    block("bar",(side*.838,.479,.868),(.155,.184,.871),shell,.044)
    lathe("bracket",(x,.479,.762),[(.017,0),(.107,.096),(.118,.38),(.115,2.04),(.08,2.23)],chrome)
    for j in range(3):
        rim((x,.479,.832+.131*j),.117,.014,brass)
    line("oil pipe",[(x,.43,1.44),(x+.241*side,.341,1.18),(x+.257*side,.106,.827),(x+.144*side,.005,.799)],.033,brass)
    pearl((x+.152*side,.005,.806),.049,amber)
block("head",(0,.559,2.374),(2.13,.625,2.166),shell,.19)
for x in [-.911,.911]:
    block("fluting",(x,.232,2.278),(.041,.031,1.447),brass)
block("lower rim",(0,.226,1.51),(1.815,.033,.019),brass,.007)
for j in range(17):
    x=(j-8)*.103
    line("trailing leaves",[(x-.043,.213,1.59),(x-.023,.211,1.634),(x+.032,.213,1.679)],.006,brass)
    pearl((x+.032,.213,1.679),.009,cream)
stationary=set(scene.objects)
# The twin plunger. Open eyes are literal gaps, not painted spots.
for side in [-1,1]:
    x=side*.563
    lathe("sharp",(x,0,0),[(0,-.016),(.012,.023),(.019,.057),(.021,.091),(0,.091)],nickel)
    for u in [-1,1]:
        line("eye",[(x,0,.088),(x+u*.021,0,.119),(x+u*.022,0,.178),(x,0,.208)],.009,chrome)
    lathe("shaft",(x,0,0),[(0,.202),(.026,.203),(.032,.31),(.034,.795),(.06,.838),(.053,.912),(.096,.969),(.093,1.286),(.058,1.338),(.063,3.27)],nickel)
    for z,r in [(.82,.05),(.941,.077),(1.008,.102),(1.191,.108),(1.249,.103),(1.323,.078)]:
        rim((x,0,z),r,.011,brass)
    block("clamp",(x,-.043,1.13),(.27,.203,.211),glaze,.026)
    screw(x,-.151,1.13,.081)
    # Brass thread guide and a narrow shank of gold through the eye.
    for z in [.334,.749,.973]:
        align(rim((x,-.056,z),.046,.009,brass),(0,-1,0))
    line("thread",[(x,-.231,2.711),(x-.161*side,-.163,1.267),(x,-.067,.972),(x,-.057,.31),(x,-.014,.143),(x,.059,.143)],.013,amber)
block("crosshead",(0,.002,1.118),(1.134,.164,.158),chrome,.034)
block("shuttle",(0,-.067,1.33),(.626,.218,.629),shell,.093)
for r,mat,y in [(.268,brass,-.165),(.23,glaze,-.201),(.18,iron,-.239),(.14,brass,-.274)]:
    rod((0,y,1.337),(0,y-.05,1.337),r,mat,48)
for j in range(24):
    a=tau*j/24
    pearl((.207*cos(a),-.249,1.337+.207*sin(a)),.012,cream)
screw(0,-.338,1.337,.105,nickel)
for side in [-1,1]:
    for x in [.23,.45]:
        line("lead",[(x*side,-.127,1.33),(x*side,-.204,1.409),(x*side*1.011,-.171,1.55)],.016,brass)
lathe("plunger",(0,.001,1.512),[(.17,0),(.17,.34),(.125,.38),(.126,2.53)],chrome)
for j in range(29):
    rim((0,0,1.96+.032*j),.121,.015,iron)
moving=set(scene.objects)-stationary
light((2.64,-1.39,1.31),(0,0,.61),(.296,.57,1),147,1.4,2.729)
light((-.986,1.937,1.09),(0,0,.547),(1,.624,.27),184,.41,2.87)
light((-1.75,-2.227,1.93),(0,0,.344),(1,.527,.273),126,.88,1.624)
light((.27,-3.016,2.086),(0,0,.914),(.657,.799,.973),47,.431,3.33)
cam=put("kerb",bpy.data.cameras.new("brass"))
cam.data.type="ORTHO";cam.data.ortho_scale=3.861
cam.location=(3.115,-14,5.606)
centre=Vector((0,0,.78))
cam.rotation_euler=(centre-cam.location).to_track_quat("-Z","Y").to_euler()
scene.camera=cam
pins={}
bpy.context.view_layer.update()
for key,v in {"left":(-.563,0,0),"right":(.563,0,0),"plate":(0,0,0),"sky":(0,0,1),"road":(0,-1,0),"toe":(0,-.8,0)}.items():
    q=world_to_camera_view(scene,cam,Vector(v))
    pins[key]=[round(q.x*width,4),round((1-q.y)*scene.render.resolution_y,4)]
pins.update(objects=len(scene.objects),version=bpy.app.version_string)
print(pins,flush=True)
for name,hide in [("presser",moving),("twin",stationary)]:
    for obj in stationary|moving:
        obj.hide_render=obj in hide
    p=dest.with_name(dest.stem+"-"+name+".png")
    if p.exists():raise RuntimeError(p)
    scene.render.filepath=str(p)
    bpy.ops.render.render(write_still=True)
with dest.with_suffix(".json").open("x") as out:
    json.dump(pins,out)
