"""Spare key. The brass bow is the same diameter as a diving bell window at the join.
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


a=.289
def p(x,y,z):
    return (x*cos(a)-y*sin(a)-1.172,x*sin(a)+y*cos(a)-.199,z)
def pipe(name,base,path,m,axis=False):
    o=lathe(name,p(*base),path,m,68)
    if axis:
        o.rotation_euler=(0,pi/2,a)
    return o
worn=pigment("lapped brass",(.658,.365,.073),.274,.865,57)
fleck=pigment("low pile",(.008,.067,.069),.947,0,241)
moq=pigment("cut pile",(.098,.112,.159),.918,0,219)
wine=pigment("selvedge",(.423,.027,.009),.611,0,161)
block("seat",(0,0,-.1),(10,6,.184),fleck,.041)
for j in range(-7,8):
    for i in range(-9,10):
        x=i*.473+j*.183
        y=j*.326-i*.137
        if abs(x)>3.49 or abs(y)>2.081:continue
        for k in range(3):
            line("shuttle",[(x-.166,y+.041+k*.03,-.006),(x-.043,y+.023+k*.031,.002),(x+.063,y+.084+k*.027,-.001)],.017,(wine,stitch,moq)[k])
for j in range(2):
    pts=[p((.662+j*.18)*cos(t*tau/88),(.662+j*.18)*sin(t*tau/88),.101) for t in range(89)]
    line("bow",pts,.082,worn,False)
for j in range(44):
    t=j*tau/44
    line("reed",[p(r*cos(t),r*sin(t),.106) for r in [.647,.793,.871]],.034,brass)
    pearl(p(.756*cos(t),.756*sin(t),.141),.029,age if j%2 else sun)
for r,z,m in [(.62,.17,sun),(.80,.17,brass),(.721,.135,age),(.884,.161,sun)]:
    rim(p(0,0,z),r,.012,m)
pipe("shaft",(.726,0,.115),[(.111,0),(.138,.182),(.154,.243),(.154,.369),(.108,.401),(.101,2.083),(.146,2.148),(.146,2.192),(.126,2.25),(.123,3.19),(.104,3.244),(0,3.261)],worn,True)
for x,r in [(1.19,.143),(1.244,.131),(1.341,.113),(2.674,.126),(2.718,.129),(2.769,.126),(3.083,.138),(3.896,.144)]:
    pipe("reed",(x,0,.115),[(.099,0),(r,.012),(r,.028),(.096,.039)],brass,True)
for i,h in enumerate([.589,.474,.269,.563]):
    x=3.09+.232*i
    o=block("bit",p(x,-h*.5,.122),(.205,h,.149),worn,.018);o.rotation_euler.z=a
    line("groove",[p(x+.074,-.12,.203),p(x+.074,-h+.03,.203),p(x-.067,-h+.03,.203)],.005,age,False)
    if i!=2:
        line("chase",[p(x-.067,-.124,.203),p(x-.067,-h+.083,.203),p(x+.043,-h+.083,.203)],.009,sun,False)
for j in range(5):
    t=j*tau/5
    pts=[]
    for i in range(113):
        u=i*tau/112
        dx=.099*cos(t+u*17)
        pts.append(p(-1.356+.788*cos(u)+dx*.23,.121+.818*sin(u)+dx*.24,.126+.071*cos(u)+.036*sin(t+u*17)))
    line("twine",pts,.022,wine if j!=2 else stitch,False)
# Deliberately unlit section of the cushion, out of focus toward the window.
light((.921,2.612,1.96),(-1,0,.151),(1,.597,.274),125,2.361,.386)
light((-3.418,-1.196,1.34),(-1,0,.141),(.317,.678,1),68,.662,1.124)
light((1.164,-2.318,1.16),(1,0,.141),(1,.41,.122),47,.691,.524)
cam=put("bow",bpy.data.cameras.new("through"))
cam.data.type="ORTHO";cam.data.ortho_scale=6.177
cam.location=(0,-5.58,9.67)
cam.rotation_euler=(Vector((0,0,.082))-cam.location).to_track_quat("-Z","Y").to_euler()
scene.camera=cam
bpy.context.view_layer.update()
def pin(v):
    q=world_to_camera_view(scene,cam,Vector(v))
    return [round(q.x*width,4),round((1-q.y)*scene.render.resolution_y,4)]
out={"n":len(scene.objects),"centre":pin(p(0,0,.114)),"radius":pin(p(.623,0,.114)),"teeth":[pin(p(3.09+i*.232,-.279,.196)) for i in range(4)]}
print(out,flush=True)
bpy.ops.render.render(write_still=True)
with dest.with_suffix(".json").open("x") as f:json.dump(out,f)
