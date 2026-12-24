"""Top Deck. Same bus underwater with lookout gallery and ballast tanks.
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

post=pigment("post",(.648,.022,.017),.319,.391,19)
ox=pigment("ox",(.172,.009,.008),.29,.299,12)
skyglass=pigment("glass",(.039,.085,.165),.172,.523,0,.18)
lamp=pigment("light",(.997,.498,.117),.278,.217,0,2.914)
roof=pigment("roof",(.061,.139,.164),.489,.138,81)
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
            if i%3!=2 and j!=1:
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

teal=pigment("verdigris",(.064,.243,.198),.327,.57,38)
rust=pigment("iron oxide",(.293,.082,.021),.394,.73,41)
peach=pigment("peach coral",(.874,.142,.067),.416,.132,19,.268)
ice=pigment("harbour",(.136,.634,.961),.257,.174,0,2.145)
def ring_y(x,y,z,r,w,m):
    rim((x,y,z),r,w,m).rotation_euler.x=pi/2
def drum(x,y,z,r,h,m):
    lathe("air cylinder",(x,y,z),[(0,0),(r*.86,0),(r,.031),(r,h-.031),(.81*r,h),(0,h)],m,32)
# A working deck with low double rail, ventilators and small diving bells.
panel((0,0,1.961),(3.712,1.127,.062),teal,.019)
for k in range(30):
    panel((k*.121-1.753,0,2.005),(.115,1.074,.029),oak,.006)
for side in [-1,1]:
    for x in [-1.784,-1.352,-1.038,-.61,-.233,.214,.701,1.109,1.547,1.8]:
        drum(x,.522*side,2.004,.021,.24,brass)
        pearl((x,.522*side,2.25),.026,sun)
    for z in [2.112,2.249]:
        line("rail",[(-1.81,.518*side,z),(1.827,.518*side,z)],.013,brass)
        line("rail",[(1.803*side,-.518,z),(1.803*side,.518,z)],.013,brass)
for x,y,r,h in [(-1.278,-.162,.151,.314),(-1.17,.211,.158,.426),(.887,.209,.208,.173)]:
    drum(x,y,2.02,r,h,copper)
    for z in [.012,h-.094,h-.033]:
        rim((x,y,2.02+z),r,.019,brass)
    drum(x,y,2.024+h,.061,.074,iron)
    rim((x,y,2.098+h),.064,.011,sun)
    for j in range(8):
        a=tau*j/8
        pearl((x+cos(a)*r*.691,y+sin(a)*r*.691,2.019+h),.011,stone)
for x in [.251,1.513]:
    line("swan",[(x,0,2.013),(x,0,2.394),(x+.053,0,2.479),(x+.204,0,2.487)],.046,copper)
    lathe("eye",(x+.161,0,2.491),[(.047,0),(.076,.119),(.117,.134),(.118,.156),(.086,.159)],brass).rotation_euler.y=pi/2
    pearl((x+.32,0,2.491),.082,ice)
for j in range(7):
    x=-1.512+j*.501
    # The upper saloon keeps the original windows, behind a diving mask.
    panel((x,-.65,1.49),(.487,.038,.464),post,.018)
    for radius,w,m in [(.203,.018,age),(.191,.019,brass),(.174,.011,sun),(.152,.014,bottle)]:
        ring_y(x,-.69,1.499,radius,w,m)
    o=pearl((x,-.686,1.499),.145,lamp if j not in [0,4] else skyglass)
    o.scale.y=.193
    for i in range(8):
        a=i*tau/8+.149
        pearl((x+.202*cos(a),-.71,1.499+.202*sin(a)),.009,stone)
    if j in [1,3,5,6]:
        o=pearl((x+.037,-.714,1.475),.049,ebony)
        o.scale.y=.27
        panel((x+.04,-.718,1.409),(.129,.011,.051),iron,.007)
    # lower saloon: glints, catches, blind & handle
    for dx in (-.221,.221):
        panel((x+dx,-.657,.809),(.017,.027,.416),brass,.005)
    panel((x,-.681,.921),(.449,.017,.016),brass,.004)
    panel((x,-.688,.909),(.065,.023,.027),iron,.004)
    line("blind",[(x-.217,-.684,.991),(x,-.684,.96),(x+.217,-.684,.991)],.01,bisque)
    for k in (-1,1):
        pearl((x+k*.139,-.682,.577),.013,stone)
# Pressure door on the flank and rubber fender, a ladder to the deck.
for x in (-1.899,-1.721):
    line("ladder",[(x,-.701,.092),(x,-.702,2.041),(x+.013,-.626,2.216),(x,-.507,2.239)],.016,brass)
for j in range(14):
    z=.191+j*.136
    line("rung",[(-1.901,-.706,z),(-1.72,-.706,z)],.014,teal)
for j in range(3):
    x=-.531+j*.571
    ring_y(x,-.636,.384,.137,.037,iron)
    ring_y(x,-.647,.384,.138,.022,teal)
    for side in (-1,1):
        line("tie",[(x+side*.102,-.69,.511),(x+side*.141,-.628,.601)],.009,copper)
for k in range(7):
    y=k*.136-.411
    panel((1.938,y,.371),(.042,.021,.297),age,.009)
for k in (-1,1):
    line("bumper",[(2.01,.537*k,.137),(2.033,.509*k,.099),(2.033,0,.093)],.035,stone)
    line("wiper",[(1.867,k*.236,.668),(1.876,k*.338,.871)],.013,iron)
    pearl((1.932,.434*k,1.81),.043,ember)
# Staghorn garden and cuttlefish eggs, growing behind the forward rail.
def frond(x,y,z,h,turn,n):
    pts=[(x,y,z),(x+.41*turn,y+.021,z+.57*h),(x+turn,y,z+h)]
    line("coral",pts,.0061*(n+1),peach)
    if n==0:
        pearl(pts[-1],.01,bisque)
    else:
        for k in [-1,1]:
            frond(*pts[-1],h*rnd.uniform(.39,.84),k*rnd.uniform(.025,.103),n-1)
for k in range(9):
    frond(rnd.uniform(-.874,-.195),rnd.uniform(-.316,.253),2.034,rnd.uniform(.096,.287),rnd.uniform(-.117,.071),3)
light((3.361,-3.491,4.321),(0,0,1),(.627,.934,1),198,1.312,1.067)
light((-.512,1.21,3.349),(0,0,1),(.219,.802,1),243,2.616,.747)
light((-1.431,-2.313,1.582),(-1,0,1),(1,.44,.158),36,.488,2)
cam=put("saloon",bpy.data.cameras.new("side"))
cam.data.type="ORTHO";cam.data.ortho_scale=5.639
cam.location=(5.643,-9.25,2.633)
cam.rotation_euler=(Vector((0,0,1.253))-cam.location).to_track_quat("-Z","Y").to_euler()
scene.camera=cam
bpy.context.view_layer.update()
def pin(v):
    q=world_to_camera_view(scene,cam,Vector(v))
    return [round(q.x*width,4),round((1-q.y)*scene.render.resolution_y,4)]
out={"n":len(scene.objects),"glass":[pin((-1.512+j*.501,-.704,1.499)) for j in range(7)],"funnel":pin((-1.278,-.162,2.431)),"lamps":[pin((1.974,.426*s,.346)) for s in [-1,1]],"axles":[pin((x,-.71,.273)) for x in [-1.139,1.196]],"swan":pin((1.832,0,2.491))}
print(out,flush=True)
bpy.ops.render.render(write_still=True)
with dest.with_suffix(".json").open("x") as f:json.dump(out,f)
