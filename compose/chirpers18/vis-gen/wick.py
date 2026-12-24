"""The winter garden. A working English narrowboat, Towpath.
Blender 5.2.2, background, factory startup, CPU. Waterline along X.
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
scene.world.color=(.041,.072,.163)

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
scene.render.film_transparent=True
scene.render.image_settings.color_mode="RGBA"
scene.render.resolution_y=width*3//8
lacquer=pigment("petrol",(.016,.104,.134),.294,.29,63)
wine=pigment("rose red",(.403,.033,.037),.293,.147,35)
pitch=pigment("painted pitch",(.009,.018,.044),.437,.26,64)
chalk=pigment("buff",(.792,.542,.218),.432,.135,53)
jasmine=pigment("wild blossom",(.923,.433,.223),.427,.107,0,.237)
wax=pigment("oiled parchment",(.987,.528,.143),.374,0,0,1.63)
tarnish=pigment("verdigris",(.049,.215,.202),.398,.587,27)
vine=pigment("ivy",(.048,.189,.107),.619,0,42)
bud=pigment("bud",(.561,.068,.051),.548,0,0,.27)
fog=pigment("dark pane",(.053,.15,.219),.154,.296,0,.184)
def h(x):
    return .483+.196*(abs(x)/4.75)**5+.142*max(0,x-3.68)**2
def breadth(x):
    k=max(0,(abs(x)-3.1)/1.68)
    return .617*sqrt(max(0,1-k**2))*(1-.61*k**3)
def hull(top,bottom,mat,name="planking"):
    pts=[];faces=[]
    for i in range(145):
        x=-4.744+9.499*i/144
        y=breadth(x)
        for z in [top,bottom]:
            w=y*(.84+.17*z)
            pts.extend([(x,-w,h(x)*z),(x,w,h(x)*z)])
        if i:
            m=i*4
            for a,b in [(0,1),(1,3),(3,2),(2,0)]:
                faces.append((m+a-4,m+a,m+b,m+b-4))
    mesh(name,pts,faces,mat)
hull(1,.025,pitch)
hull(.947,.652,wine)
hull(.753,.688,chalk)
for side in [-1,1]:
    for k,r,mat in [(1,.032,pitch),(.946,.016,brass),(.638,.033,pitch),(.701,.011,cream),(.181,.014,iron)]:
        points=[]
        for j in range(145):
            x=-4.744+9.499*j/144
            points.append((x,side*breadth(x)*(.843+.17*k),k*h(x)))
        line("rubbing strake",points,r,mat,False)
block("sole",(0,0,.517),(7.63,1.137,.098),oak,.025)
# The stern, a chequer of roses painted on the doors and a split slide.
block("cabin",(-1.076,0,.962),(4.572,1.005,.817),lacquer,.057)
for i in range(8):
    block("cladding",(-1.13,-.503,.642+.084*i),(4.441,.007,.009),paint,.002)
block("roof",(-1.076,0,1.388),(4.649,1.063,.108),wine,.037)
for z in [.59,.648,1.306,1.366]:
    block("lining",(-1.09,-.523,z),(4.556,.022,.018 if z<1 else .027),chalk,.006)
def roundel(x,y,z,r,m,depth=.019):
    returner=lathe("roundel",(x,y,z),[(0,0),(r,0),(r,depth),(0,depth)],m,44)
    returner.rotation_euler.x=pi/2
    return returner
def trim(x,y,z,r,w,m):
    o=rim((x,y,z),r,w,m)
    o.rotation_euler.x=pi/2
for i,x in enumerate([-2.36,-1.61,-.833,-.074,.721]):
    roundel(x,-.515,.981,.235,wine)
    trim(x,-.542,.981,.2,.026,brass)
    roundel(x,-.543,.981,.18,wax if i!=3 else ember)
    for j in range(10):
        angle=j*tau/10
        pearl((x+.206*cos(angle),-.564,.981+.206*sin(angle)),.012,brass)
    for j in [-1,1]:
        block("casement",(x+j*.054,-.572,.981),(.011,.012,.323),oak,.003)
    block("hopper",(x,-.576,1.068),(.317,.013,.013),oak,.002)
    line("brow",[(x+.249*cos(pi*j/16),-.559,.986+.244*sin(pi*j/16)) for j in range(17)],.009,brass)
# The engine-room door, a different panel at each end.
for x in [-3.082,1.086]:
    block("panel",(x,-.527,.979),(.418 if x<0 else .186,.039,.638),wine,.015)
    for j in [-1,1]:
        block("inlay",(x+j*(.167 if x<0 else .068),-.554,.981),(.012,.012,.57),cream,.002)
    if x<0:
        for i in range(3):
            z=.798+i*.157
            for j in range(6):
                a=tau*j/6
                o=pearl((x+.059*cos(a),-.569,z+.041*sin(a)),.033,jasmine)
                o.scale=(1,.32,.83)
            pearl((x,-.571,z),.033,brass)
    else:pearl((x,-.574,1.066),.039,brass)
# Rope fenders, gunwale stanchions, brass tiller and mooring rings.
for x in [-4.093,-3.704,-2.082,.321,2.918,3.343]:
    y=-breadth(x)-.006
    line("line",[(x,0,.71),(x,y*.9,h(x)+.074),(x,y-.044,h(x)-.147)],.015,cream)
    for i in range(8):
        rim((x,y-.05,h(x)-.214+i*.028),.043+.018*sin(i*pi/8),.019,iron)
for x in [-4.287,-3.572,3.771,4.323]:
    z=h(x)
    lathe("bollard",(x,0,z),[(.092,0),(.095,.023),(.044,.033),(.047,.146),(.082,.157),(.081,.181),(0,.183)],brass)
for j in range(4):
    rim((3.772,0,.679+.026*j),.182-.018*j,.015,chalk)
line("tiller",[(-4.346,.036,.55),(-4.25,0,.97),(-4.401,0,1.15),(-4.14,-.05,1.273),(-3.68,-.092,1.273)],.029,brass)
for s in [-1,1]:
    line("rail",[(-4.492,.082*s,.717),(-4.452,.132*s,.958),(-4.299,.311*s,1.044),(-3.873,.47*s,1.051),(-3.716,.495*s,.566)],.019,paint)
    for x in [-2.74,-1.427,.71]:
        block("pad",(x,.434*s,1.471),(.095,.07,.103),brass,.015)
    line("storm rail",[(-3.212,.434*s,1.434),(-3.118,.434*s,1.515),(.929,.434*s,1.515),(1.01,.434*s,1.442)],.021,cream)
for x in [-1.83,-.612,.471]:
    lathe("mushroom",(x,.112,1.436),[(.114,0),(.117,.047),(.051,.05),(.065,.113),(.144,.137),(.14,.151),(.094,.177),(0,.184)],brass)
lathe("flue",(-2.672,.09,1.44),[(.153,0),(.158,.073),(.118,.103),(.095,.719),(0,.719)],pitch)
for z in [1.52,1.633,1.98,2.132]:
    rim((-2.672,.09,z),.131-(z-1.5)*.044,.017,brass)
line("chimney chain",[(-2.68,-.021,2.012),(-2.58,-.295,1.654),(-2.126,-.421,1.493)],.009,brass)
# Lantern conservatory. The front face is open; all the plants are real mesh.
block("ballast",(2.292,0,.666),(2.098,1.001,.237),paint,.029)
for j in range(7):
    x=1.269+.334*j
    block("upright",(x,-.493,1.171),(.026,.041,.885),tarnish,.005)
    for s in [-1,1]:
        line("roof rib",[(x,.493*s,1.532),(x,.456*s,1.677),(x,.29*s,1.818),(x,0,1.906)],.018,brass)
    line("ridge",[(x,.493,.761),(x,.493,1.614),(x,-.493,1.614)],.014,brass)
    if j<6:
        block("sunroom",(x+.167,.49,1.21),(.315,.025,.88),wax if j%3!=2 else ember,.006)
        o=block("skylight",(x+.167,.242,1.765),(.318,.55,.013),wax,.004);o.rotation_euler.x=-.49
    if j%2==0:pearl((x,0,1.963),.041,brass)
for z in [.786,.86,1.4,1.563,1.612]:
    block("gilt",(2.269,-.514,z),(2.086,.025,.023),brass,.005)
for y,z in [(-.477,1.646),(-.282,1.815),(0,1.899),(.283,1.821)]:
    block("crown",(2.269,y,z),(2.073,.028,.032),brass,.005)
for j in range(42):
    x=1.253+.049*j
    block("tooth",(x,-.52,1.54),(.018,.022,.061),brass,.004)
for i in range(11):
    x=1.375+.173*i;y=rnd.uniform(-.28,.284)
    lathe("pot",(x,y,.748),[(.067,0),(.094,.18),(.103,.182),(.103,.207),(0,.207)],oak if i%3 else lapis,18)
    for j in range(4):
        a=j*2.4+i
        end=Vector((x+.15*cos(a),y+.152*sin(a),rnd.uniform(1.069,1.841)))
        base=Vector((x,y,.932))
        line("stem",[base,(end+base)*.5+Vector((.048,0,.049)),end],.005,vine)
        for m in range(2,10):
            root=base.lerp(end,m/10)
            vec=Vector((.118*cos(m*pi+a),.139*sin(m*pi+a),.047))
            v=Vector((.035*sin(a),-.035*cos(a),.022))
            mid=root+vec*.52+Vector((0,0,.026))
            mesh("foliage",[root,mid+v,mid-v,root+vec],[(0,1,2),(2,1,3)],leaf if m%3 else vine)
        if (i+j)%3:
            for m in range(5):
                a=m*tau/5
                p=pearl(end+Vector((.022*cos(a),0,.022*sin(a))),.021,jasmine if i%3 else bud)
                p.scale.y=.57
# The headlamp, with rolled beading, and a gilded bird for a wind vane.
block("cradle",(3.208,-.13,1.956),(.111,.092,.194),paint,.016)
line("spindle",[(3.203,-.13,1.87),(3.203,-.13,2.433)],.012,brass)
pearl((3.203,-.13,2.374),.027,brass)
for side in [-1,1]:
    mesh("vane",[(3.205,-.14,2.364),(3.048,-.14,2.336),(3.145,-.14+side*.132,2.469),(2.976,-.14+side*.118,2.487),(3.17,-.14,2.324),(3.301,-.14,2.348)],[(0,2,3,1),(0,1,4,5)],brass,False)
line("stempost",[(4.436,0,.826),(4.434,0,1.083)],.031,brass)
pearl((4.43,0,1.119),.113,brass);pearl((4.496,-.069,1.114),.075,ember)
# Garland across the top rail, suspended with enough slack to catch moonlight.
for i in range(3):
    x=-2.589+i*1.281
    line("flex",[(x+1.281*j/18,-.139,1.913-.266*sin(j*pi/18)) for j in range(19)],.007,iron)
    for j in [2,5,8,11,14,17]:
        u=x+1.281*j/18
        z=1.913-.266*sin(j*pi/18)
        line("holder",[(u,-.139,z),(u,-.139,z-.046)],.012,brass)
        pearl((u,-.139,z-.069),.028,ember if j%2 else wax)
    line("pole",[(x+1.281,-.139,1.415),(x+1.281,-.139,1.947)],.012,brass)
light((-1.87,-3.76,4.76),(0,0,.8),(.326,.549,1),291,4.49,2.484)
light((2.47,2.125,3.685),(.016,-.372,.673),(1,.566,.248),364,1.842,1.219)
light((4.326,-2.183,2.02),(2.09,-.266,1.139),(1,.567,.344),62,.811,1.246)
light((-3.93,-1.85,1.556),(-2.878,0,1.088),(.988,.478,.226),45,.816,1.216)
cam=put("wharf",bpy.data.cameras.new("slow"))
cam.data.type="ORTHO";cam.data.ortho_scale=10.21
cam.location=(1.22,-16,2.415)
focus=Vector((0,0,1.269))
cam.rotation_euler=(focus-cam.location).to_track_quat("-Z","Y").to_euler()
scene.camera=cam;bpy.context.view_layer.update()
def anchor(v):
    p=world_to_camera_view(scene,cam,Vector(v))
    return [round(p.x,7),round(1-p.y,7)]
pins={"flue":(-2.672,.09,2.159),"bow":(4.496,-.069,1.114),"vane":(3.201,-.139,2.32),
      "water":(0,0,.027),"aft":(-4.736,0,.027),"nose":(4.743,0,.027),
      **{f"eye{i}":(x,-.54,.981) for i,x in enumerate([-2.36,-1.61,-.833,-.074,.721])}}
receipt={k:anchor(v) for k,v in pins.items()}
receipt.update(objects=len(scene.objects),samples=samples,version=bpy.app.version_string)
print(receipt,flush=True)
bpy.ops.render.render(write_still=True)
with dest.with_suffix(".json").open("x") as out:
    json.dump(receipt,out)
