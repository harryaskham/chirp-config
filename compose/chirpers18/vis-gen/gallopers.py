"""The Borrowed Fair. Enamel horses replaced by the passengers of this film.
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
def polar(r,a,z):
    return (r*sin(a),-r*cos(a),z)
def panel(r,a,z,w,d,h,mat,bevel=.014):
    o=block("carving",polar(r,a,z),(w,d,h),mat,bevel)
    o.rotation_euler.z=a
def mould(r,h,d,m):
    ring=[polar(r,tau*j/144,h) for j in range(145)]
    line("moulding",ring,d,m,False)
def medal(r,a,z,w,h,mat):
    o=pearl(polar(r,a,z),w,mat)
    o.scale.y=.132
    o.scale.z=h/w
    o.rotation_euler.z=a
def disc(r,z,h,m):
    lathe("turntable",(0,0,z),[(0,0),(r-.08,0),(r,.03),(r,h-.023),(r-.026,h),(0,h)],m,128)
def star(r,a,z,size,m):
    verts=[polar(r+.058,a,z)]
    for k in range(10):
        u=size*(1 if k%2==0 else .471)
        verts.append(polar(r,a+sin(k*tau/10)*u/r,z+cos(k*tau/10)*u))
    mesh("polaris",verts,[(0,k+1,1+(k+1)%10) for k in range(10)],m,False)

disc(3.884,.001,.194,navy)
disc(3.928,.191,.217,carmine)
disc(3.857,.403,.068,oak)
for z,r,w,m in [(.051,3.896,.017,age),(.141,3.91,.022,brass),(.212,3.95,.029,sun),(.385,3.932,.023,brass),(.438,3.857,.017,brass)]:
    mould(r,z,w,m)
for j in range(68):
    a=tau*j/68
    line("floor",[polar(1.12,a,.472),polar(3.854,a,.472)],.007,brass,False)
    if cos(a)>-.2:
        pearl(polar(3.926,a,.305),.051,ember)
        star(3.943,a+.046,.315,.067,sun)
# The organ barrel is a twelve-sided cabinet with oval mirrors. It
# occludes riders at the far side; the near side moves across its face.
disc(1.129,.43,.269,navy)
disc(.974,.46,2.664,bottle)
disc(1.198,2.941,.112,brass)
for j in range(12):
    a=tau*j/12
    panel(.976,a,1.81,.49,.078,2.316,carmine)
    panel(1.018,a,1.866,.41,.041,1.943,age)
    panel(1.042,a,1.817,.36,.046,1.571,paint)
    p=polar(1.023,a+.261,.638)
    lathe("column",p,[(.079,0),(.093,.143),(.078,.206),(.049,.296),(.046,1.843),(.086,2.038),(.088,2.301)],brass,18)
    for z in [.81,.883,2.706,2.831]:
        pearl(polar(1.023,a+.261,z),.088,sun)
    for w,h,r,m in [(.201,.634,1.071,brass),(.167,.602,1.096,mirror),(.143,.553,1.104,navy)]:
        medal(r,a,1.782,w,h,m)
    for k in range(5):
        panel(1.127,a+(k-2)*.041,1.839,.024,.027,.772-.156*abs(k-2),sun,.005)
    star(1.091,a,2.584,.131,seam)
    pearl(polar(1.095,a,.891),.051,ember)
# Scalloped scallion frieze and paired lace arcs.
disc(4.017,2.986,.205,navy)
disc(4.012,3.166,.349,carmine)
for j in range(24):
    a=tau*(j+.5)/24
    line("radial", [polar(1.08,a,2.982),polar(3.96,a,2.982)],.029,brass)
    for r in [1.481,2.48,3.617]:
        pearl(polar(r,a,2.95),.057,ember)
    if cos(a)<-.29:continue
    for z,r,w,m in [(3.108,4.012,.086,carmine),(3.057,4.084,.017,sun),(3.151,4.089,.014,brass)]:
        line("scallop",[polar(r,a+(k-9)*.01454,z-.219*sin(pi*k/18)) for k in range(19)],w,m,False)
    for k in range(9):
        pearl(polar(4.097,a+(k-4)*.028,3.11-.219*sin(pi*(k+1)/10)),.027,ember)
    medal(4.018,a,3.291,.438,.209,brass)
    medal(4.055,a,3.291,.394,.178,paint if j%2 else lapis)
    star(4.113,a,3.283,.16,brass)
    pearl(polar(4.188,a,3.287),.038,cyan)
    for side in [-1,1]:
        line("tendril",[polar(4.107,a+side*(.037+.047*k/12),3.29+.043*sin(k*tau/12)) for k in range(13)],.013,seam,False)
        pearl(polar(4.108,a+side*.083,3.29),.031,sun)
    t=a+tau/48
    pearl(polar(4.058,t,3.267),.074,ember)
    lathe("tassel",polar(4.055,t,2.751),[(0,0),(.079,.016),(.027,.117),(.039,.214),(.018,.371)],brass,12)
    pearl(polar(4.055,t,2.879),.042,plum)
for r,z,w,m in [(4.013,3.067,.032,sun),(4.009,3.496,.04,brass),(4.028,3.555,.02,seam)]:
    mould(r,z,w,m)
# Piped canvas gores, curved in both directions rather than conical.
def roof(a,t,d):
    r=.309+3.763*t
    z=3.56+.971*(1-t)**1.772+.093*sin(pi*d)*sin(pi*t)
    return polar(r,a+d*tau/24,z)
for j in range(24):
    a=j*tau/24
    vs=[roof(a,k/20,i/6) for k in range(21) for i in range(7)]
    fs=[(k*7+i,k*7+i+1,k*7+i+8,k*7+i+7) for k in range(20) for i in range(6)]
    mesh("awning",vs,fs,carmine if j%2 else cream)
    line("cord",[roof(a,k/20,0) for k in range(21)],.021,brass)
    for k in range(2,19,2):
        pearl(roof(a,k/20,0),.031,ember)
lathe("crown",(0,0,4.29),[(0,0),(.543,.094),(.479,.205),(.321,.296),(.218,.333),(.061,.491),(.021,.81)],brass,68)
for j in range(11):
    pearl(polar(.431,j*tau/11,4.514),.064,ember)
pearl((0,0,5.097),.087,brass)
# A long split pennant, not a name board.
vs=[]
for i in range(25):
    t=i/24
    for k in [-1,1]:
        vs.append((.856*t,.099*sin(7*t),4.936+.081*sin(8*t)+k*(.122-.096*t)))
mesh("silk",vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(24)],carmine)
for j in range(5):
    a=tau*j/5
    light(polar(2.231,a,2.781),polar(1.627,a,.506),(1,.455,.166),24,1.154,.233)
light((1,-5,7),(0,0,1.13),(1,.597,.314),371,4.39,2.19)
light((-4,-3,5.556),(0,0,2.6),(.279,.491,1),377,1.774,2.634)
light((1,4.203,6.717),(0,0,2),(.378,.614,1),541,4,1.02)
cam=put("sea",bpy.data.cameras.new("organ"))
cam.data.type="ORTHO";cam.data.ortho_scale=9.872
cam.location=(0,-31.3,4.405)
cam.rotation_euler=(Vector((0,0,2.513))-cam.location).to_track_quat("-Z","Y").to_euler()
scene.camera=cam
bpy.context.view_layer.update()
def pin(v):
    q=world_to_camera_view(scene,cam,Vector(v))
    return [round(q.x*width,4),round((1-q.y)*scene.render.resolution_y,4)]
out={"n":len(scene.objects),"positions":[pin(polar(3.017,j*pi/2,1.66)) for j in range(4)],"crown":pin((0,0,5.1)),"bottom":pin((0,0,0))}
print(out,flush=True)
bpy.ops.render.render(write_still=True)
with dest.with_suffix(".json").open("x") as f:json.dump(out,f)
