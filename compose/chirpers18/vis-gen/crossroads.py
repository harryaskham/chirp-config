"""Green Again. The last signal on the road into town.
Blender 5.2.2, background, factory startup, CPU. World Z is up.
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
scene.world.color=(.121,.181,.317)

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
scene.render.resolution_y=int(width*1.82)
jet=pigment("black lacquer",(.023,.038,.054),.241,.512,83)
zinc=pigment("hot zinc",(.328,.374,.417),.29,.814,-21)
salt=pigment("chalk",(.648,.619,.521),.413,.267,76)
rimlight=pigment("glass edge",(.148,.214,.261),.143,.631,119)
rubber=pigment("rubber",(.013,.019,.025),.557,.213,29)
bulbs=[pigment(n,c,.137,.49,106) for n,c in [
    ("stop",(.147,.012,.007)),("wait",(.118,.047,.005)),("go",(.003,.058,.043))]]
wet=pigment("raindrop",(.212,.273,.374),.068,.911)
def dial(x,y,z,path,m,n=68):
    obj=lathe("carrier",(x,y,z),path,m,n)
    obj.rotation_euler.x=pi/2
    return obj
def roll(x,y,z,r,w,m):
    o=rim((x,y,z),r,w,m)
    o.rotation_euler.x=pi/2
def bolt(x,y,z,r):
    dial(x,y,z,[(0,0),(r,0),(r,.019),(.74*r,.026),(0,.026)],zinc,6)
    block("slot",(x,y-.027,z),(1.24*r,.007,.009),iron,.003).rotation_euler.y=rnd.uniform(-.4,1.26)
# Three modular housings, backing board, captive hinge bolts.
block("case",(0,.193,0),(1.323,.864,3.102),jet,.146)
block("surround",(0,-.207,0),(1.551,.114,3.344),salt,.046)
block("mask",(0,-.269,0),(1.421,.053,3.181),rubber,.022)
block("pole",(0,.182,-2.341),(.321,.362,1.764),jet,.11)
for s in [-1,1]:
    line("bead",[(s*.721,-.276,-1.578),(s*.721,-.276,1.582)],.014,zinc)
    for j in [-1,1]:
        bolt(.68*s,-.301,1.534*j,.031)
        block("clasp",(.744*s,-.095,1.033*j),(.074,.237,.289),zinc,.026)
        for i in [-1,1]:
            block("washer",(.742*s,-.106,j*1.031+.076*i),(.082,.253,.023),rubber)
for j,m in enumerate(bulbs):
    z=1.024*(1-j)
    block("access",(0,-.341,z),(1.162,.181,.992),jet,.077)
    for s in [-1,1]:
        for k in [-1,1]:
            bolt(.501*s,-.446,z+.412*k,.033)
        block("latch",(s*.614,-.378,z),(.11,.072,.164),zinc,.021)
    dial(0,-.434,z,[(.372,.053),(.397,.102),(.447,.119),(.481,.063),(.473,.007),(.457,-.021),(.367,-.027)],rubber)
    roll(0,-.536,z,.419,.021,zinc)
    dial(0,-.47,z,[(0,.161),(.13,.155),(.219,.14),(.294,.117),(.346,.093),(.382,.063),(.391,.021)],m,96)
    for i in range(18):
        u=.025+i*.0196
        roll(0,-.631+.095*(u/.384)**2,z,u,.0036,m)
    # Rolled visor tapering back around each lens, reflector behind the lip.
    vs=[];fs=[];arc=[]
    for i in range(77):
        a=pi*(i/76*1.171-.0855)
        x=.487*cos(a);h=z+.487*sin(a);y=-.485-.425*max(0,(sin(a)+.265)/1.265)**1.47
        arc.append((x,y,h))
        vs.extend([(x,-.443,h),(x,y,h)])
        if i:fs.append((2*i-2,2*i,2*i+1,2*i-1))
    visor=mesh("cowl",vs,fs,jet)
    solid=visor.modifiers.new("rolled","SOLIDIFY");solid.thickness=.017
    line("lip",arc,.012,jet,False)
    # Rain clings under the brow, not a uniform layer over the glass.
    for i in range(61):
        a=rnd.uniform(.18,pi-.18)
        x=.488*cos(a);y=-.485-.425*max(0,(sin(a)+.265)/1.265)**1.47
        o=pearl((x,y-.01,z+.483*sin(a)),rnd.uniform(.003,.018),wet)
        o.scale.z=rnd.uniform(1.1,2.79)
    for i in range(55):
        x=rnd.choice([-1,1])*rnd.uniform(.563,.731)
        pearl((x,-.309,z+rnd.uniform(-.469,.469)),rnd.uniform(.002,.013),wet)
line("cord",[(.454,.318,-1.338),(.43,.309,-1.82),(.146,.231,-1.997),(.146,.25,-2.943)],.056,iron)
light((-3.442,-1.118,3.561),(0,0,1.318),(1,.621,.283),235,2.177,1.396)
light((1.116,2.31,1.683),(0,0,.241),(1,.413,.139),208,1.742,1.138)
light((2.91,-1.866,3.115),(0,-.581,0),(.293,.511,.978),189,3.143,.481)
light((.472,-3.239,-.683),(0,0,0),(.342,.614,1),34,.137,2.786)
cam=put("crossing",bpy.data.cameras.new("turn"))
cam.data.type="ORTHO";cam.data.ortho_scale=3.784
cam.location=(1.491,-12,-1.039)
cam.rotation_euler=(-cam.location).to_track_quat("-Z","Y").to_euler()
scene.camera=cam
bpy.context.view_layer.update()
def pin(v):
    p=world_to_camera_view(scene,cam,Vector(v))
    return [round(p.x*width,5),round((1-p.y)*scene.render.resolution_y,5)]
out={"bulbs":[pin((0,-.613,(1-j)*1.024)) for j in range(3)],"edge":pin((.382,-.536,0)),"objects":len(scene.objects),"version":bpy.app.version_string}
print(out,flush=True)
bpy.ops.render.render(write_still=True)
with dest.with_suffix(".json").open("x") as f:json.dump(out,f)
