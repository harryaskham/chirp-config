"""Same E, a match on the rolled rim. The old farebox.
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
if not beat:
    # Fare box, red leather sling, corner guards. A dark brass edge
    # makes a stripe in the bell where the street will be reflected.
    block("case",(.318,-.16,-.421),(4.392,3.166,.783),bottle,.162)
    block("well",(.308,-.152,-.033),(4.307,3.041,.113),oak,.069)
    block("pad",(.038,-.016,.021),(2.835,2.626,.076),leather,.094)
    for side in [-1,1]:
        for j in range(44):
            x=j*.058-.241
            line("stitch",[(x-1.011,1.217*side,.062),(x-.976,1.217*side,.062)],.0042,stitch)
            line("stitch",[(side*1.313+.034,x-1.046,.062),(side*1.313+.034,x-1.012,.062)],.0042,stitch)
        block("angle",(.302,1.478*side-.154,-.091),(4.321,.053,.224),brass,.018)
        for j in range(17):
            screw(-1.643+j*.239,side*1.458-.154,.016,.024)
        block("trim",(.312,-1.742,-.472+side*.234),(3.97,.036,.031),brass,.011)
        block("buckle",(side*.616,-1.777,-.431),(.354,.258,.576),age,.042)
        for z in [-.23,-.605]:
            pearl((side*.616,-1.912,z),.032,brass)
        block("keeper",(side*.616,-1.823,-.437),(.219,.296,.126),brass,.027)
    line("handle",[(-.621,-1.817,-.478),(-.615,-2.112,-.508),(-.436,-2.236,-.503),(.474,-2.236,-.503),(.603,-2.12,-.501),(.62,-1.812,-.481)],.049,brass)
    block("strap",(0,-2.236,-.505),(.921,.173,.152),leather,.062)
    for i in range(3):
        for j in range(7):
            a=(i-1)*.098
            x=1.842+.13*(i-1)+.008*j
            y=.773-j*.211
            block("ledger",(x,y,.04),(.313,.067,.059),navy,.019)
    for i in range(2):
        x=1.829+i*.128
        y=-.793+i*.278
        z=.069+i*.044
        block("ticket",(x,y,z),(.656,.83,.039),bisque,.008)
        for k in range(12):
            for side in [-1,1]:
                block("cut",(x+side*.319,y-.386+.069*k,z+.021),(.023,.037,.008),oak,.004)
        for k in range(7):
            for side in [-1,1]:
                rim((x-.242+.081*k,y+side*.337,z+.021),.018,.003,leather)
        for k in range(4):
            line("rule",[(x-.277,y-.26+.152*k,z+.022),(x+.277,y-.26+.152*k,z+.022)],.004,leather)
    # A long dark blue foot. Knurling picked out by hand, active red felt gap.
    lathe("foot",(0,0,.073),[(0,.001),(1.053,0),(1.192,.063),(1.21,.123),(1.196,.17),(1.08,.244),(1.001,.258),(.907,.293),(0,.301)],navy,128)
    for r,z,d,m in [(1.196,.164,.014,crown),(1.141,.284,.014,sun),(1.092,.302,.009,brass),(.878,.391,.087,felt)]:
        rim((0,0,z),r,d,m)
    for k in range(72):
        a=k*tau/72
        pearl((1.189*cos(a),1.189*sin(a),.234),.011,sun)
    for x in [-1.182,1.182]:
        for y in [-1.085,1.085]:
            screw(x,y,.082,.057,stone)
    # Rolled bell and pinched gold bands.
    lathe("shell",(0,0,0),[(.863,.399),(.977,.378),(1.008,.385),(1.018,.428),(.983,.463),(.95,.541),(.906,.694),(.849,.818),(.779,.91),(.674,1.004),(.507,1.09),(.313,1.14),(.132,1.162),(.129,1.121),(.342,1.087),(.656,.934),(.928,.452)],crown,160)
    for r,z,d,m in [(1.016,.406,.015,sun),(.978,.483,.008,age),(.913,.693,.009,sun),(.853,.812,.009,sun),(.676,1.006,.006,age),(.664,1.018,.004,sun),(.514,1.091,.008,sun),(.237,1.154,.011,age)]:
        rim((0,0,z),r,d,m)
    # A frieze of swifts with two different wing spans.
    for j in range(24):
        a=tau*(j+.5)/24
        for k in [-1,1]:
            points=[]
            for i in range(9):
                t=i/8
                az=a+k*t*.108
                z=.555+.054*sin(t*pi)+t*.071
                r=.963-.289*(z-.541)
                points.append((r*cos(az),r*sin(az),z))
            line("martlet",points,.008,age)
        pearl((.958*cos(a),.958*sin(a),.557),.013,sun)
    lathe("socket",(0,0,0),[(.061,1.032),(.157,1.154),(.157,1.189),(.122,1.22),(.105,1.257),(.069,1.257),(.067,1.021)],age)
    rim((0,0,1.218),.122,.009,brass)
    for i in range(8):
        pearl((.136*cos(i*tau/8),.136*sin(i*tau/8),1.194),.011,sun)
else:
    lathe("stem",(0,0,0),[(.049,1.199),(.049,1.349),(.083,1.353),(.081,1.403)],stone)
    lathe("button",(0,0,0),[(0,1.383),(.11,1.383),(.196,1.431),(.216,1.462),(.203,1.493),(.133,1.519),(0,1.523)],brass)
    rim((0,0,1.476),.211,.009,sun)
    rim((0,0,1.521),.134,.008,navy)
    screw(0,0,1.522,.062,stone)
# Reflection cards only: three bright tall bus windows in the bronze.
for j in range(3):
    o=block("card",(-2.113+j*1.655,2.329,2.593),(1.318,.034,2.897),ember,.041)
    o.visible_camera=False;o.visible_shadow=False;o.visible_diffuse=False
light((-3.614,-1.852,2.653),(0,0,.689),(.281,.546,1),87,.319,3.141)
light((1.642,-2.138,3.094),(0,0,.668),(1,.721,.356),156,.361,1.617)
light((.346,2.278,2.343),(0,0,.244),(1,.476,.171),124,1.794,.574)
cam=put("bent penny",bpy.data.cameras.new("counter"))
cam.data.type="ORTHO";cam.data.ortho_scale=5.542
cam.location=(2.318,-6.826,8.493)
cam.rotation_euler=(Vector((0,0,.517))-cam.location).to_track_quat("-Z","Y").to_euler()
scene.camera=cam
bpy.context.view_layer.update()
def pin(v):
    q=world_to_camera_view(scene,cam,Vector(v))
    return [q.x*width,(1-q.y)*scene.render.resolution_y]
out={"lip":pin((0,0,.406)),"cap":pin((0,0,1.477)),"foot":pin((0,0,.019)),"objects":len(scene.objects),"version":bpy.app.version_string}
print(out,flush=True)
bpy.ops.render.render(write_still=True)
with dest.with_suffix(".json").open("x") as f:json.dump(out,f)
