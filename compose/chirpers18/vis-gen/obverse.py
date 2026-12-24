"""The Penny Moon. A letter box and the token that operates it.
Blender 5.2.2, background, factory startup, CPU. Metres.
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
scene.world.color=(.041,.084,.207)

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
# Motorway deck above the nave. Fan capitals cast in shuttering boards.
concrete=pigment("shuttered concrete",(.217,.251,.283),.64,.04,-3)
ash=pigment("fly ash",(.184,.212,.241),.754,.08,-4)
inset=pigment("lift joint",(.088,.115,.142),.6,.21,51)
silt=pigment("tide mark",(.072,.129,.131),.58,.093,42)
rib=pigment("aluminium oxide",(.251,.333,.392),.27,.732,19)
tin=pigment("reed metal",(.517,.442,.354),.249,.85,-7)
sodium=pigment("sodium",(.987,.294,.041),.35,.06,0,5.6)
dusk=pigment("distance",(.048,.161,.378),.75,0,0,.97)
far=pigment("rain light",(.513,.766,.991),.69,0,0,1.9)
emberglass=pigment("linen",(.962,.507,.112),.33,.06,0,4.5)
char=pigment("puddled iron",(.043,.061,.068),.348,.451,12)

def eddy(x,y,z,r,r1,m):
    rim((x,y,z),r,r1,m).rotation_euler.x=pi/2
def stud(x,y,z,r,material):
    lathe("pressed", (x,y,z),[(0,0),(r*.871,0),(r,.018),(r,.039),(r*.98,.051),(.966*r,.061),(0,.061)],material,88).rotation_euler.x=pi/2
def flower(x,y,z,r,k,m):
    for i in range(k):
        a=i*tau/k
        line("petal",[(x+r*d*cos(a+t),y,z+r*d*sin(a+t)) for d,t in [(.05,0),(.57,-.233),(.98,0),(.57,.233),(.05,0)]],r*.046,m)
    pearl((x,y-.025,z),r*.217,brass)
def star(x,y,z,r,m):
    points=[]
    for j in range(8):
        a=j*tau/8
        size=r*(.23 if j%2 else 1)
        points.append((x+size*cos(a),y,z+size*sin(a)))
    mesh("star",points+[(x,y-.026,z)],[(i,(i+1)%8,8) for i in range(8)],m)
def terrace(x,y,z,w,h,mat):
    block("brick",(x,y,z+h*.44),(w,.063,h*.88),mat,.011)
    points=[(x-w*.54,y-.044,z+h*.87),(x,y-.044,z+h*1.26),(x+w*.54,y-.044,z+h*.87)]
    mesh("pediment",points,[(0,1,2)],brass)
    line("slates",points,.008,copper,False)
    for side in [-1,1]:
        for j in [0,1]:
            block("sash",(x+side*w*.246,y-.039,z+h*(.243+j*.384)),(w*.18,.016,h*.233),ember if j and side==1 else night,.003)
            block("crossbar",(x+side*w*.246,y-.048,z+h*(.243+j*.384)),(w*.191,.008,.008),brass,.001)
    block("flue",(x+w*.34,y,z+h*1.088),(.167*w,.02,.232*h),brass,.004)
if not beat:
    # Waxed teal door with a sprung letter plate. The aperture lines up with a wire.
    block("enamel",(0,.211,0),(11.4,.74,7.1),paint,.031)
    for ix in [-1,1]:
        x=2.143*ix
        for j in range(4):
            width=3.77-.122*j
            for s in [-1,1]:
                block("glass bead",(x+s*width*.5,-.207-.018*j,2.417),(.06,.077,2.833),[iron,oak,brass,paint][j],.009)
                block("lower bead",(x+s*width*.5,-.207-.018*j,-2.417),(.06,.077,2.819),[iron,oak,brass,paint][j],.009)
                block("mitre",(x,-.207-.018*j,s*(1.014+.043*j)),(width,.077,.071),[iron,oak,brass,paint][j],.008)
        block("panel",(x,-.179,-2.41),(3.342,.031,2.471),paint,.047)
        block("glazing",(x,-.143,2.482),(3.332,.041,2.581),emberglass,.02)
        block("mullion",(x,-.244,2.411),(.121,.142,3.011),oak,.034)
        for i in range(19):
            px=x+rnd.uniform(-1.614,1.624)
            q=rnd.uniform(-2.947,1.391)
            pearl((px,-.231,q),rnd.uniform(.009,.027),rib)
    block("mortice",(0,-.211,0),(4.72,.167,1.685),iron,.082)
    block("cast brass",(0,-.303,0),(4.636,.101,1.616),brass,.048)
    block("verdigris",(0,-.366,0),(4.489,.031,1.477),silt,.027)
    block("inset",(0,-.381,0),(3.701,.027,1.261),brass,.033)
    block("slot",(0,-.406,.091),(3.48,.073,.881),ebony,.033)
    for ix in [-1,1]:
        for j in range(67):
            pearl(((j-33)*.065,-.394,.679*ix),.018,copper if j%2 else brass)
        for j in range(16):
            pearl((ix*2.178,-.394,(j-7.5)*.077),.017,brass)
        for iz in [-1,1]:
            x=ix*2.001
            z=iz*.501
            eddy(x,-.411,z,.093,.013,brass)
            stud(x,-.378,z,.062,copper)
            line("slot",[(x-.041,-.443,z-.027),(x+.041,-.443,z+.027)],.008,iron)
        flower(ix*2.012,-.411,0,.178,8,brass)
        for j in range(9):
            xx=(.994+.072*j)*ix
            o=lathe("knuckle",(xx,-.473,.414),[(.03,0),(.067,.01),(.067,.064),(.049,.072)],brass if j%3 else copper,24)
            o.rotation_euler.y=ix*pi/2
        for j in range(6):
            star((.271+j*.231)*ix,-.42,-.482,.063,iron)
        for x in [.526,.821,1.683]:
            star(x*ix,-.47,.061,.064,seam)
    eddy(0,-.482,.028,.488,.047,copper)
    eddy(0,-.516,.028,.469,.021,brass)
    stud(0,-.437,.028,.459,iron)
    side=5.441
    target=(0,-.518,.028)
    light((-2,-2,3),(0,0,0),(1,.642,.311),143,2.3,.841)
    light((.1,-3,-1),(.21,-.3,0),(.271,.594,.968),63,1.141,.371)
    light((3,-1.6,1.3),(1.67,0,0),(1,.693,.364),71,1.08,.23)
else:
    # A token struck in two colours of metal. The swift has carried
    # a street full of lit rooms all the way to the surface of the moon.
    scene.render.film_transparent=True
    scene.render.image_settings.color_mode="RGBA"
    scene.render.resolution_y=width
    pale=pigment("old silver",(.811,.791,.672),.23,.73,41)
    gilt=pigment("worn vermeil",(.987,.624,.226),.394,.71,67)
    bronze=pigment("antique bronze",(.261,.119,.035),.372,.727,76)
    stud(0,0,0,1,gilt)
    stud(0,-.013,0,.91,bronze)
    stud(0,-.019,0,.812,pale)
    for r,q,m in [(.983,.014,brass),(.963,.009,bronze),(.922,.007,copper),(.909,.014,gilt),(.832,.014,gilt),(.812,.009,iron),(.787,.008,gilt)]:
        eddy(0,-.088,0,r,q,m)
    for j in range(120):
        a=tau*j/120
        pearl((.943*cos(a),-.079,.943*sin(a)),.014,brass)
        r=.869
        x,z=r*cos(a),r*sin(a)
        if j%5==0:
            star(x,-.079,z,.044,gilt)
        else:
            line("engraving",[(x-.021*sin(a),-.083,z+.021*cos(a)),(x+.021*sin(a),-.083,z-.021*cos(a))],.007,gilt)
    for j in range(-4,5):
        x=.141*j
        z=-.357+.211*x*x
        terrace(x,-.129,z,.134,.19+.11*cos(j*1.73)**2,gilt if j%2 else bronze)
    for i in range(12):
        h=.374+.031*i
        w=(.74**2-h*h)**.5
        line("water",[(w*(j/15-1),-.117,-h+.01*sin(j+i)) for j in range(31)],.009,gilt if i%2 else bronze)
    for i in [-1,1]:
        for j in range(12):
            v=j/12
            line("sickle",[(0,-.147,.213),(.186*i,-.142,.34-v*.121),(.356*i,-.134,.601-v*.293),(.664*i,-.131,.327-v*.048)],.022,bronze if j%3 else brass)
        line("fork",[(0,-.153,.213),(.067*i,-.164,.122),(.167*i,-.138,.101)],.026,bronze)
    pearl((0,-.171,.312),.072,bronze)
    pearl((.019,-.237,.339),.011,ember)
    for x,z,r in [(.114,.613,.061),(-.197,.576,.046),(.291,.12,.041),(-.542,.141,.046),(.501,.149,.06),(-.057,.712,.031)]:
        star(x,-.115,z,r,bronze)
    side=2.042
    target=(0,-.1,0)
    light((-1.2,-1.47,1.313),target,(1,.814,.576),46,.26,1.904)
    light((2.24,-2.5,-.14),target,(.681,.779,.998),52,1.423,1.143)
    light((-.17,-2,-1.403),target,(1,.596,.211),21,.436,1.842)
cam=put("die",bpy.data.cameras.new("die"))
cam.data.type="ORTHO";cam.data.ortho_scale=side
cam.location=(0,-12,target[2])
cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
