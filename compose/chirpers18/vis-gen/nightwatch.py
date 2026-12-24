"""Night Watch. Modular brick parapet with snow lip, stack pipes and aerials.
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


snow=pigment("rime",(.627,.789,.86),.76,.016,79)
slate=pigment("slate",(.119,.195,.252),.446,.164,22)
clay=pigment("pots",(.31,.083,.041),.57,.064,12)
tile=[pigment("brick",tuple(q*g for q in (.276,.077,.041)),.58,.048,49) for g in [.64,.89,.97,1.22]]
scene.render.film_transparent=True
scene.render.image_settings.color_mode="RGBA"
if not beat:
    # The cap has an uninterrupted path across the whole building. Film
    # orthographic so that any two plates meet at a mortar joint.
    block("course",(0,0,.98),(12.2,2,1.931),ash)
    for j in range(7):
        for i in range(-1,17):
            x=-5.625+i*.75+.375*(j%2)
            block("header",(x,-1.033,.07+j*.297),(.739,.171,.289),rnd.choice(tile),.016)
    for i in range(-1,13):
        x=-5.5+i
        block("dentil",(x,-1.103,1.92),(.77,.44,.317),slate,.037)
        block("snow",(x,-1.231,2.059),(.811,.321,.066),snow,.032)
        for j in range(rnd.randint(3,7)):
            u=x+rnd.uniform(-.35,.35)
            h=rnd.uniform(.087,.48)
            lathe("drip",(u,-1.368,1.962-h),[(.003,0),(.019,h*.62),(.036,h),(.024,h*1.12)],rib,9)
    block("cap",(0,0,2.131),(13,2.934,.191),inset,.019)
    block("slip",(0,0,2.269),(13,2.991,.086),copper,.016)
    block("snowbank",(0,0,2.388),(13,3.026,.182),snow,.056)
    for i in range(236):
        r=rnd.uniform(.021,.078)
        p=pearl((rnd.uniform(-6,6),-1.45-rnd.random()*.046,2.427+rnd.uniform(-.06,.044)),r,snow)
    line("downpipe",[(-6.127,-1.364,1.344),(6.127,-1.364,1.344)],.076,copper)
    for x in range(-5,6,2):
        block("strap",(x,-1.339,1.347),(.132,.312,.189),brass,.016)
        pearl((x,-1.5,1.347),.046,tin)
    target=(0,0,3.5)
else:
    for j in range(12):
        for i in range(6):
            x=-1.79+i*.716+.254*(j%2)
            block("brick",(x,0,.122+j*.282),(.716,1.26,.279),rnd.choice(tile),.012)
    for z in [2.89,3.28,3.462]:
        block("corbel",(.123,0,z),(4.961,1.796,.177),slate,.034)
        block("hoarfrost",(.123,-.774,z+.091),(4.843,.262,.046),snow,.018)
    for i in range(4):
        x=-1.48+i*1.09
        h=(.857,.97,1.374,1.062)[i]
        lathe("pot",(x,0,3.518),[(.413,0),(.413,.226),(.353,.311),(.322,h),(.354,h+.053),(.354,h+.131),(.314,h+.131),(.296,h),(.287,.206),(0,.171)],clay,48)
        for z in [.141,.284,h-.064,h+.068]:
            rim((x,0,3.512+z),.363 if z<.5 else .331,.026,copper if z<.5 else clay)
        rim((x,0,3.648+h),.331,.031,snow)
        for j in range(16):
            a=j*tau/16
            line("flute",[(x+r*cos(a),r*sin(a),3.518+z) for r,z in [(.358,.317),(.328,h-.132)]],.018,clay)
    for x in [-2.113,2.411]:
        line("mast",[(x,-1,1.02),(x,-1,6.451)],.026,rib)
        for j in range(7):
            z=5.516+.139*j
            w=.711-.073*j
            line("aerial",[(x-w,-1,z-.064),(x+w,-1,z+.064)],.017,rib)
        for z in [1.46,2.47]:
            block("tie",(x,-.76,z),(.153,.576,.162),tin,.03)
    for i in range(3):
        z=1.874+i*.251
        line("wires",[(-2.1,-1,z),(0,-.903,z-.182),(2.379,-1,z)],.021,char)
    target=(0,0,3.5)
light((1,-3.981,6.728),(0,0,2.311),(.311,.529,1),546,5.2,1.916)
light((-5,-2.1,1.264),(0,0,3.21),(1,.371,.083),176,1.042,2.632)
light((2,2,8),(0,0,3),(.583,.744,1),618,4.2,3.241)
cam=put("cats eyes",bpy.data.cameras.new("shelf"))
cam.data.type="ORTHO";cam.data.ortho_scale=12
cam.location=(0,-38,6.616)
cam.rotation_euler=(Vector(target)-cam.location).to_track_quat("-Z","Y").to_euler()
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
