"""A toy bus with warm saloons, running along a gold rim.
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

post=pigment("post",(.562,.012,.011),.319,.391,19)
ox=pigment("ox",(.172,.009,.008),.29,.299,12)
skyglass=pigment("glass",(.039,.085,.165),.172,.523,0,.18)
lamp=pigment("light",(.878,.469,.135),.278,.217,0,1.3)
roof=pigment("roof",(.714,.517,.317),.489,.138,81)
def panel(p,d,m,r=0):
    return block("coach",p,d,m,r)
panel((0,0,.434),(3.821,1.152,.581),post,.132)
panel((.012,0,.739),(3.642,1.136,.621),ox,.119)
panel((-.014,0,1.451),(3.822,1.197,.91),post,.144)
panel((0,0,1.878),(3.827,1.19,.146),roof,.072)
panel((0,0,1.771),(3.844,1.206,.058),ox,.024)
panel((0,0,.153),(3.877,1.198,.088),iron,.014)
for side in [-1,1]:
    for x in [-1.139,1.196]:
        for r,w,m in [(.297,.587,iron),(.216,.642,post),(.171,.681,ox),(.126,.693,brass),(.091,.708,post)]:
            o=lathe("wheel",(x,side*w,.273),[(0,-.103),(r,-.096),(r,-.019),(.91*r,0),(0,0)],m,32)
            o.rotation_euler.x=-side*pi/2
        for i in range(7):
            a=i*tau/7
            pearl((x+.123*cos(a),side*.714,.273+.123*sin(a)),.014,brass)
        line("guard",[(x+.336*cos(t*pi/19),side*.639,.231+.346*sin(t*pi/19)) for t in range(20)],.034,ox)
    for i in range(7):
        for j,z in enumerate([.818,1.496]):
            x=-1.512+i*.501
            y=side*(.581 if j==0 else .608)
            panel((x,y,z),(.481,.039,.431),iron,.019)
            panel((x,y+side*.014,z),(.438,.033,.39),lamp if (i+j*2)%3!=0 else skyglass,.016)
            if i%3!=2:
                pearl((x+.041,side*.646,z-.012),.074,ebony)
                panel((x+.051,side*.64,z-.131),(.21,.038,.118),iron,.017)
            panel((x,side*.67,z+.108),(.436,.012,.019),oak)
    for z in [.568,1.066,1.207,1.754]:
        panel((0,side*.61,z),(3.698,.031,.023),sugar)
    for i in range(31):
        pearl((i*.118-1.748,side*.62,1.151),.008,brass)
    for i in [-1,1]:
        panel((side*1.912,i*.273,1.495),(.022,.485,.446),iron,.009)
        panel((side*1.93,i*.273,1.495),(.021,.444,.394),lamp,.009)
    panel((side*1.941,0,1.137),(.026,.868,.136),iron,.01)
    for i in range(5):
        panel((side*1.929,-.38+i*.126,.379),(.029,.041,.227),iron,.008)
    panel((side*1.834,.211,.823),(.02,.576,.382),skyglass,.009)
    panel((side*1.834,-.291,.823),(.02,.349,.382),skyglass,.009)
    pearl((1.927,side*.426,.349),.078,sugar)
    pearl((1.975,side*.426,.349),.06,ember)
    line("mirror",[(1.794,side*.571,1.043),(1.816,side*.76,1.006),(1.79,side*.763,.944)],.014,iron)
    panel((1.789,side*.769,.917),(.054,.101,.155),iron,.024)
light((3.361,-3.491,4.321),(0,0,1),(1,.681,.316),149,1.312,1.067)
light((-.512,1.21,3.349),(0,0,1),(1,.477,.182),156,2.616,.747)
light((-1.431,-2.313,1.582),(-1,0,1),(.281,.567,1),24,.488,2)
cam=put("toy",bpy.data.cameras.new("side"))
cam.data.type="ORTHO";cam.data.ortho_scale=5.178
cam.location=(3.326,-9.25,3.482)
cam.rotation_euler=(Vector((0,0,.976))-cam.location).to_track_quat("-Z","Y").to_euler()
scene.camera=cam
bpy.context.view_layer.update()
print(len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
