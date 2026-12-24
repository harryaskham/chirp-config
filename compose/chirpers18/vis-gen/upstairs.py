"""The missing upstairs. A physical miniature for the bare thumb in Inside Lane.
Blender 5.2.2, background, factory startup, CPU. Units relative to the kettle.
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
scene.cycles.use_denoising=False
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
scene.world.color=(.095,.132,.245)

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

# Copper. The spout is a swept, tapered hollow tube, open even in reflection.
X=.72
base=(X,0,0)
lathe("hot foot",base,[(0,.016),(.54,.016),(.64,.05),(.65,.122),(.62,.15)],iron)
lathe("kettle",base,[(.58,.072),(.667,.105),(.69,.15),(.712,.24),(.72,.42),(.702,.56),(.652,.68),(.57,.782),(.43,.857),(.348,.88),(.342,.93),(.29,.93),(.29,.81),(0,.81)],copper,128)
for z,r,w in [(.09,.647,.014),(.147,.69,.012),(.172,.696,.004),(.689,.647,.007),(.71,.633,.004),(.899,.35,.018)]:
    rim((X,0,z),r,w,brass)
lathe("lid",base,[(0,.925),(.369,.916),(.385,.938),(.357,.952),(.325,.965),(.257,1.02),(.14,1.052),(0,1.052)],copper)
rim((X,0,.943),.376,.012,brass)
lathe("knop",base,[(.09,1.04),(.086,1.09),(.135,1.125),(.135,1.145),(.117,1.161),(0,1.169)],ebony)
rim((X,0,1.062),.085,.009,brass)
# Two small chased branches of gold birds, rather than a logo.
for j in range(13):
    a=-pi/2+(j-6)*.174
    points=[]
    for k in range(-9,10):
        u=k/9;t=a+u*.072
        points.append((X+.723*cos(t),.723*sin(t),.362+.026*sin(j*1.3)+.035*sin(abs(u)*pi)))
    line("chasing",points,.0045,brass,False)
for side in [-1,1]:
    for z in [.61,.699]:
        pearl((X+side*.613,-.197,z),.038,brass)
    pts=[(X+side*x,-.126,z) for x,z in [(.617,.61),(.61,.809),(.555,1.314),(.4,1.633),(.265,1.664)]]
    line("bail",pts,.033,brass)
    line("bail shadow",[(x,.05,z) for x,_,z in pts],.018,iron)
    block("tab",(X+side*.605,-.126,.668),(.111,.15,.184),copper,.028)
    pearl((X+side*.605,-.207,.681),.035,brass)
grip=lathe("hand turned", (X,-.124,1.664),[(0,-.337),(.079,-.337),(.09,-.291),(.073,-.24),(.081,-.05),(.081,.05),(.073,.24),(.09,.291),(.079,.337),(0,.337)],ebony)
grip.rotation_euler.y=pi/2
for t in [-.31,-.28,.28,.31]:
    rim((X+t,-.124,1.664),.087,.009,brass).rotation_euler.y=pi/2

def throat(t):
    return Vector((X-.49-.53*t+.17*sin(t*pi*1.3),-.09-.16*t,.289+.754*t))
def swept(path,mat):
    verts=[];faces=[]
    for j,(t,r) in enumerate(path):
        p=throat(t)
        direction=(throat(t+.001)-throat(t-.001)).normalized()
        normal=direction.cross(Vector((0,1,0))).normalized()
        other=direction.cross(normal)
        for i in range(48):
            a=i*tau/48
            verts.append(p+(normal*cos(a)+other*sin(a))*r)
            if j:
                k=(j-1)*48+i;l=(j-1)*48+(i+1)%48
                faces.append((k,l,l+48,k+48))
    mesh("spout",verts,faces,mat)
swept([(i/32,.091+.137*(1-i/32)**2) for i in range(33)]+[(1,.074),(.61,.072)],copper)
swept([(.92,.095),(.982,.109),(1,.111),(1.018,.094),(1.005,.073),(.963,.073)],brass)
swept([(.94,.074),(.63,.064),(.59,0)],iron)
# Tea service, handle, glazed rings, stains, spoon, crumbs.
U=-.943;V=-.61
for z,r in [(.005,.441),(.007,.47)]:
    rim((U+.04,V+.09,z),r,.009,iron)
lathe("saucer",(U,V,0),[(0,.01),(.217,.011),(.302,.026),(.461,.074),(.48,.095),(.47,.11),(.41,.089),(.21,.05),(0,.056)],cream)
rim((U,V,.104),.474,.007,brass)
rim((U,V,.086),.405,.006,lapis)
lathe("tea cup",(U,V,0),[(0,.056),(.166,.056),(.167,.1),(.222,.14),(.279,.235),(.293,.36),(.289,.4),(.274,.411),(.262,.395),(.257,.31),(.202,.17),(0,.12)],lapis)
rim((U,V,.405),.279,.009,brass)
rim((U,V,.36),.294,.005,cream)
lathe("surface",(U,V,.35),[(.27,0),(0,0)],tea)
line("ear",[(U+x,V,z) for x,z in [(-.28,.34),(-.401,.385),(-.476,.307),(-.424,.197),(-.216,.158)]],.029,cream)
for n in range(19):
    a=tau*n/19
    pearl((U+.291*cos(a),V+.291*sin(a),.318),.012,seam)
line("silver spoon",[(-.53,-.933,.117),(-.274,-1.025,.034),(.082,-1.204,.023)],.019,brass)
o=pearl((-.576,-.887,.122),.102,brass)
o.scale=(1.42,.75,.18);o.rotation_euler.z=-.42
for i in range(2):
    block("sugar",(-.405+i*.174,-.68+.07*i,.066),(.134,.134,.133),sugar,.011).rotation_euler.z=i*.49-.21
for i in range(23):
    pearl((rnd.uniform(-.56,.01),rnd.uniform(-.816,-.504),.012),rnd.uniform(.004,.012),sugar)
# The joinery, six spindle Windsor, cloth with woven checks.
for i in range(9):
    block("oak plank",(0,(i-4)*.442,-.093),(5.78,.439,.185),oak,.008)
block("edge",(0,-2.005,-.21),(5.84,.045,.22),paint)
for j in range(2):
    block("woven end",(1.89+j*.36,-.51,.014),(.362,2.92,.026),cloth,.006)
for j in range(11):
    block("warp",(1.752+j*.061,-.51,.028),(.005 if j%5 else .021,2.9,.002),seam,.0005)
for j in range(12):
    block("weft",(2.07,-1.78+j*.045,.029),(.713,.009,.002),cream,.0005)
for j in range(36):
    x=1.73+.02*j
    line("fringe",[(x,-1.958,.021),(x,-2.006,.005),(x+.008,-2.038,-.086-rnd.random()*.071)],.005,cloth)
# Behind the table, not perched on its edge.
for i in range(7):
    u=(i-3)*.204
    lathe("spindle",(-2.1+u,2.21,-.49),[(.047,0),(.039,.86),(.057,.91),(.051,1.04),(.032,1.1),(.029,1.84-.55*u*u)],paint,16)
line("chair bow",[(-2.1+x,2.21,z) for x,z in [(-.721,-.45),(-.699,1.025),(-.482,1.28),(0,1.387),(.482,1.28),(.699,1.025),(.721,-.45)]],.082,paint)
block("chair seat",(-2.1,2.13,-.475),(1.54,.65,.128),paint,.049)
# A sill just outside, the original street through the glass. Light crosses from
# behind left. Bright card outside is camera and glossy only, not a second sun.
block("dado rail",(0,2.79,-.42),(15,.22,1.83),paint)
block("sill",(0,2.614,.517),(15,.48,.136),oak)
for x in [-4.43,3.59]:
    block("wall",(x,2.91,1.9),(2.42,.24,5),plaster)
for x in [-3.29,-1.81,-.04,1.85,2.39]:
    block("window",(x,2.708,2.58),(.102,.18,4.24),night)
    block("old gilt",(x-.058,2.627,2.58),(.014,.018,4.24),brass,.005)
for z in [1.989,3.73]:
    block("transom",(-.486,2.72,z),(5.615,.173,.074),night)
m=pigment("cloud sea",(.98,.65,.29))
nt=m.node_tree
pic=nt.nodes.new("ShaderNodeTexImage")
pic.image=bpy.data.images.load(str(Path(__file__).parent/"art"/"lights.jpg"))
em=nt.nodes.new("ShaderNodeEmission")
em.inputs["Strength"].default_value=3.7
nt.links.new(pic.outputs["Color"],em.inputs[0])
nt.links.new(em.outputs[0],nt.nodes["Material Output"].inputs[0])
back=mesh("outside",[(-7,4,-2.91),(7,4,-2.91),(7,4,4.96),(-7,4,4.96)],[(0,1,2,3)],m,False)
uv=back.data.uv_layers.new()
for k,co in enumerate([(.051,.051),(.949,.051),(.949,.949),(.051,.949)]):
    uv.data[k].uv=co
back.visible_shadow=False
back.visible_diffuse=False
# Fern: each rachis carries paired, pointed and ribbed leaves.
Y=1.302;F=2.11
lathe("enamel pot",(F,Y,0),[(0,.013),(.254,.01),(.368,.67),(.394,.715),(.394,.787),(.322,.787),(.309,.622),(0,.622)],paint)
rim((F,Y,.785),.365,.03,brass)
for branch in range(11):
    angle=2.4*branch
    direction=Vector((cos(angle),sin(angle),0))
    side=Vector((-sin(angle),cos(angle),0))
    extent=.54+.68*rnd.random()
    height=1.15+1.19*rnd.random()
    def stem(u,ext=extent,h=height,d=direction):
        return Vector((F,Y,.64+h*u-1.083*u*u))+d*ext*u**1.47
    line("rachis",[stem(k/10) for k in range(11)],.008,leaf)
    for j in range(2,18):
        u=j/18
        root=stem(u)
        for sign in [-1,1]:
            end=side*(.199*sign*sin(pi*u)**.62)+direction*.091+Vector((0,0,.081-u*.09))
            mid=root+end*.5+Vector((0,0,.028))
            a=direction*.048
            mesh("pinna",[root,mid-a,mid,mid+a,root+end],[(0,1,2),(0,2,3),(1,4,2),(2,4,3)],leaf if (branch+j)%3 else leaf2)
# A floating gold filament approaches from the missing room.
line("unspooled",[(-3,1.217,1.503),(-2.1,1.25,1.42),(-1.398,1.15,1.615),(-1,1.154,1.53),(-.78,1.07,1.41),(-.651,1.071,1.467),(-.73,1.089,1.548),(-.926,1.047,1.364),(-1.286,.874,.934),(-2.43,.783,.715),(-3.14,.73,.818)],.0065,seam)
for i in range(63):
    pearl((rnd.uniform(-2.9,2.4),rnd.uniform(.6,2.5),rnd.uniform(.371,2.421)),rnd.uniform(.002,.009),ember)
light((-1.82,2.5,2.71),(.11,0,.45),(1,.54,.243),342,1.8,1.921)
light((2.189,.76,3.55),(.65,-.28,.6),(1,.69,.41),163,1.2,1.76)
light((-2.19,-2,1.9),(.627,0,.45),(.312,.582,1),108,1.41,2.04)
light((2.92,-1.24,1.74),(.61,0,.72),(1,.432,.157),74,.39,2.385)

cam=put("tea at dusk",bpy.data.cameras.new("bay"))
cam.data.lens=53
cam.location=(-.16+beat*.022,-6.41,2.03)
focus=Vector((0,0,.784))
cam.rotation_euler=(focus-cam.location).to_track_quat("-Z","Y").to_euler()
cam.data.dof.use_dof=True
cam.data.dof.focus_distance=(cam.location-focus).length-.152
cam.data.dof.aperture_fstop=1.55
cam.data.dof.aperture_blades=7
scene.camera=cam
bpy.context.view_layer.update()

def anchor(v):
    p=world_to_camera_view(scene,cam,Vector(v))
    return [round(p.x,7),round(1-p.y,7),round(p.z,6)]

pins={"spout":throat(1.018),"lid":(X,0,1.16),"tea":(U,V,.35),
      "lip":(U+.26,V,.35),"sugar":(-.406,-.68,.134),"handle":(X,-.124,1.67)}
receipt={k:anchor(v) for k,v in pins.items()}
assert all(0<x<1 and 0<y<1 and z>0 for x,y,z in receipt.values())
receipt.update(objects=len(scene.objects),samples=samples,version=bpy.app.version_string,beat=beat)
print("aperture",receipt,flush=True)
bpy.ops.render.render(write_still=True)
with dest.with_suffix(".json").open("x") as out:
    json.dump(receipt,out,indent=1)
