"""The Locksmith. Two separate layers of a hinged kingfisher.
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
def barb(x,y,z,a,length,w,mat,filigree):
    def p(t,v):
        u=length*t
        h=w*v*(sin(pi*t)**.76)+.038*sin(pi*t)
        return x-u*cos(a)+h*sin(a),y-.059*sin(pi*t)*(1-v*v),z+u*sin(a)+h*cos(a)
    vs=[p(i/20,j/3) for i in range(21) for j in range(-3,4)]
    fs=[(k,k+1,k+8,k+7) for k in range(140) if k%7<6]
    mesh("cell",vs,fs,mat)
    line("wire",[p(i/16,1) for i in range(17)]+[p(i/16,-1) for i in reversed(range(16))],.008,brass,False)
    line("spine",[p(i/16,0) for i in range(3,16)],.005,seam,False)
    if filigree:
        for j in range(10):
            t=.28+.049*j
            line("veins",[p(t,0),p(t+.03,.42),p(t+.094,.837)],.0041,sun,False)
            line("veins",[p(t,0),p(t+.08,-.801)],.0047,brass,False)
        u,v,h=p(.76,.123)
        oval((u,v-.013,h),.078,.022,.031,turquoise,a)
if not beat:
    for k in range(6):
        barb(-.39,.065-.031*k,-.142,-.08-.043*k,1.439+.183*cos(k*.461),.119,lagoon if k%2 else navy,True)
    oval((0,0,0),1.13,.491,.617,tangerine,.226)
    oval((-.178,-.009,.203),1.041,.512,.49,lagoon,.219)
    oval((.67,0,.461),.612,.501,.539,navy)
    oval((.689,-.101,.261),.511,.465,.363,carmine)
    oval((.777,-.09,.087),.347,.401,.242,cream,.469)
    oval((.819,-.12,.661),.451,.394,.336,lagoon,-.23)
    # A black lance with a warm lower jaw.
    for k in range(2):
        vs=[]
        for j in range(24):
            t=j/23
            for i in range(32):
                a=tau*i/32
                vs.append((1.03+1.404*t,.15*(1-t)**.722*sin(a),.427-.121*t+(1-t)*((.08 if not k else -.056)+(.082 if not k else .058)*cos(a))))
        fs=[(k*32+i,k*32+(i+1)%32,(k+1)*32+(i+1)%32,(k+1)*32+i) for k in range(23) for i in range(32)]
        mesh("beak",vs,fs,jet if not k else copper)
    line("bill seam",[(1.083,-.137,.427),(1.697,-.089,.373),(2.441,-.001,.307)],.011,seam)
    for k in range(7):
        barb(.862,-.337-.011*k,.728-.049*k,.27-.039*k,.813+.039*k,.083,(turquoise,navy,lagoon)[k%3],False)
    for k in range(6):
        x=.25+.166*k
        for j in range(3):
            z=1-.43*(x-.738)**2-j*.06
            oval((x,-.225-j*.066,z-.039),.067,.032,.018,sun if (k+j)%3==2 else turquoise,-.11)
    # Enamel cheek, cabochon eye and the kitchen window caught in its pupil.
    oval((.572,-.526,.224),.271,.031,.119,cream,.28)
    oval((.623,-.546,.258),.183,.026,.083,tangerine,.31)
    for j,(r,m) in enumerate([(.235,brass),(.213,ebony),(.17,sun),(.156,plum),(.132,jet)]):
        oval((.914,-.489-.043*j,.543),r,.052,r,m)
    for j in range(22):
        a=tau*j/22
        bead(.914+.193*cos(a),-.568,.543+.193*sin(a),.011,age)
    for i in range(2):
        for j in range(2):
            block("pane",(.938+i*.032,-.717,.569+j*.034),(.026,.008,.028),cyan,.002)
    bead(.826,-.708,.517,.013,ember)
    for j in range(4):
        for k in range(9-j):
            x=-.29+.121*k+j*.059
            z=-.136-.107*j+.157*x
            y=-.52+.71*z*z+.15*x*x
            oval((x,y,z),.079,.034,.076,tangerine if k%3 else copper,.14)
            line("gorget",[(x+.073*cos(a),y-.026,z+.074*sin(a)) for a in [pi*(1+i/12) for i in range(13)]],.005,brass,False)
    for j in range(2):
        y=.164-.288*j
        x=-.24+.396*j
        line("ankle",[(x+.133,y,-.331),(x-.067,y,-.722),(x+.111,y,-.846)],.033,copper)
        bead(x-.063,y,-.702,.066,brass)
        for i in range(3):
            line("talon",[(x+.084,y,-.813),(x+.205,y+i*.062,-.838),(x+.302,y+i*.08,-.903)],.024,age)
else:
    # Long flight feathers, then two shorter overlapping ranks of coverts.
    for i in range(11):
        barb(.133,-.05-i*.021,.07,.243-.063*i,1.166+.701*cos(i*.163),.127,(navy,paint,lapis,lagoon)[i%4],True)
    for i in range(8):
        barb(.206,-.314-i*.024,.105,.363-.096*i,.799+.423*cos(i*.193),.111,(turquoise,lagoon,lapis)[i%3],True)
    for j in range(4):
        for k in range(5):
            a=.179-.105*k
            barb(.284-.094*j,-.542+.022*j-.012*k,.123-.041*k+.064*j,a,.476+.028*k,.087,(lagoon,turquoise,lapis)[(k+j)%3],False)
    for r,m,y in [(.252,brass,-.589),(.223,lapis,-.617),(.184,copper,-.667),(.149,ebony,-.681)]:
        oval((.172,y,.063),r,.034,r,m)
    for j in range(18):
        a=tau*j/18
        o=block("wheel tooth",(.172+.176*cos(a),-.715,.063+.176*sin(a)),(.061,.035,.035),brass,.004)
        o.rotation_euler.y=-a
        bead(.172+.216*cos(a),-.689,.063+.216*sin(a),.011,cyan)
    coil(.172,-.727,.063,.148,brass,.021)
    for i in range(6):
        a=tau*i/6
        line("spoke",[(.172,-.742,.063),(.172+.147*cos(a),-.742,.063+.147*sin(a))],.012,brass)
    bead(.172,-.735,.063,.059,sun)
light((1,-4,4),(0,0,0),(1,.734,.446),256,3.267,.859)
light((-3,-2,2),(0,0,0),(.341,.706,1),168,2.932,.883)
light((1,1,3),(0,0,0),(1,.481,.218),213,3.441,1.541)
light((2,-3,-2),(0,0,0),(.283,.519,.955),91,2.1,.673)
cam=put("side",bpy.data.cameras.new("hinge"))
cam.data.type="ORTHO";cam.data.ortho_scale=4.976
cam.location=(.172,-13,.063)
cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
