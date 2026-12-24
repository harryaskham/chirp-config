"""After the rain. Crown of a sycamore leaf, stalk, veins and pearls.
Blender 5.2.2, background, factory startup, CPU. Atlas arranged like a dollhouse.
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

from math import sqrt
bottle=pigment("coachwork",(.026,.098,.079),.259,.486,17)
navy=pigment("blue enamel",(.011,.041,.117),.184,.319,0)
crown=pigment("rung",(.798,.421,.107),.203,.969,-38)
sun=pigment("ridge",(.981,.673,.243),.109,.92,-32)
felt=pigment("damper",(.212,.021,.013),.89,0,131)
leather=pigment("oxblood",(.174,.028,.021),.332,.183,93)
stitch=pigment("hemp",(.733,.441,.221),.892)
age=pigment("bruised",(.218,.098,.034),.336,.918)
stone=pigment("steel",(.318,.376,.451),.185,.819,18)
bisque=pigment("roll",(.816,.624,.352),.691,0,128)
def screw(x,y,z,r,mat=brass):
    lathe("screw",(x,y,z),[(r*.652,-.087),(r,.003),(.766*r,.012),(0,.017)],mat,24)
    block("cut",(x,y,z+.017),(1.32*r,.011,.006),iron,.003).rotation_euler.z=rnd.random()*pi

carmine=pigment("lake",(.394,.012,.014),.343,.28,38)
plum=pigment("velvet",(.193,.009,.021),.712,.17,59)
cyan=pigment("gas",(.37,.841,1),.226,.197,0,1.56)
mirror=pigment("old silver",(.411,.576,.604),.201,.873,18)
lagoon=pigment("Egyptian blue",(.011,.282,.459),.181,.382,38)
tangerine=pigment("mandarin",(.814,.159,.015),.239,.33,24)
turquoise=pigment("copper carbonate",(.011,.589,.76),.194,.472,19)
jet=pigment("obsidian",(.004,.0015,.006),.096,.19)
def oval(at,rx,ry,rz,m,rot=0):
    o=lathe("enamel",at,[(cos(i*pi/32),sin(i*pi/32)) for i in range(-16,17)],m,48)
    o.scale=(rx,ry,rz)
    o.rotation_euler.y=-rot
    return o
def bead(x,y,z,r,m):
    o=pearl((x,y,z),r,m)
    o.scale.y=.75
def coil(x,y,z,r,mat,d=.011):
    o=rim((x,y,z),r,d,mat)
    o.rotation_euler.x=pi/2
umber=pigment("ochre",(.698,.233,.024),.31,.069,55)
rust=pigment("sienna",(.573,.093,.026),.302,.04,66)
tip=pigment("russet",(.349,.051,.009),.328,.046,175)
gold=pigment("rib",(.981,.557,.173),.31,0,77)
water=pigment("dew",(.631,.815,.947),.069,0)
bs=water.node_tree.nodes.get("Principled BSDF")
bs.inputs["Transmission Weight"].default_value=.922
bs.inputs["IOR"].default_value=1.333
# Alternate points and bays around a palm. Subdivide towards the five ribs.
outline=[(-.1,-.193),(-.786,-.442),(-.862,-.242),(-1.518,-.194),(-1.331,.063),(-1.917,.497),(-1.371,.595),(-1.424,.871),(-.791,.662),(-1.061,1.17),(-.767,1.103),(-.716,1.647),(-.346,1.423),(-.239,1.997),(.016,1.798),(.274,2.567),(.413,1.714),(.643,1.972),(.659,1.376),(1.095,1.672),(.991,.931),(1.294,1.067),(1.112,.719),(1.703,.892),(1.617,.561),(1.936,.23),(1.253,.148),(1.372,-.013),(.931,-.201),(.792,-.472),(.413,-.289),(.34,-.623),(0,-.18)]
def blade(k,t,offset=0):
    u=int(k)
    d=k-u
    a,b=outline[u];c,e=outline[min(u+1,32)]
    x=t*(a+(c-a)*d);y=t*((b+(e-b)*d)+.17)-.17
    dep=-.042*sin(9*t+.82*k)*t+.033*sin(8*x+14*y)*t
    return (x,y-.694,.147*t*t+.057*x*x+.171*t*cos(4*y+x)+.147*sin(x*2.641)+dep+offset)
for j in range(32):
    vs=[blade(j+i/6,k/23) for k in range(24) for i in range(7)]
    fs=[(k,k+1,k+8,k+7) for k in range(23*7) if k%7<6]
    mesh("wet blade",vs,fs,(rust if j in [3,5,7,16,21,22,28] else umber))
    if j%2==1:
        line("vein",[blade(j,i/24,.006) for i in range(25)],.012 if j in [5,11,15,19,25] else .006,gold)
        for d in [-1,1]:
            for i in range(7):
                a=(i+2)/11
                line("veinlet",[blade(j+d*k/6,a+.093*k/6,.006) for k in range(7)],.003,gold)
    line("border",[blade(j+k/6,1,.005) for k in range(7)],.008,tip)
    for i in range(rnd.randint(3,7)):
        x,y,z=blade(j+rnd.random(),rnd.uniform(.36,.947),.013)
        r=rnd.uniform(.014,.058)**1.13
        if i%2==0:oval((x,y,z),r*1.34,r,r*.921,water)
        else:oval((x,y,z),r*1.27,r,.004,tip)
line("stalk",[blade(0,0),(.065,-1.083,.071),(-.328,-1.551,.292),(-.775,-1.844,.234)],.037,rust)
line("pith",[blade(0,0,.032),(.065,-1.083,.103),(-.328,-1.551,.322),(-.775,-1.844,.264)],.013,gold)
light((-3.937,2.176,4.229),(0,0,0),(1,.574,.256),249,2.91,.93)
light((1,2,2),(0,0,0),(.457,.643,1),114,2.618,.37)
light((1,-3,2),(0,0,0),(1,.686,.331),93,4,2)
cam=put("gutter",bpy.data.cameras.new("kerb"))
cam.data.type="ORTHO";cam.data.ortho_scale=4.725
cam.location=(0,-10.4,5.101)
cam.rotation_euler=(Vector((0,0,.21))-cam.location).to_track_quat("-Z","Y").to_euler()
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
