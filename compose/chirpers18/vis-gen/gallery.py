"""Under the Flyover. The organ someone built on the underside of a road.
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
# Tier upon tier, the road itself disappears. From here it only shows the seams.
# A pinhole evening behind the organ. Tall looms in the gaps.
for j in range(39):
    x=rnd.uniform(-37,37)
    h=rnd.uniform(2.676,13)
    block("distant housing",(x,63,h*.5),(2.837,3.113,h),ash,.018)
    for q in range(7):
        block("night window",(x+rnd.uniform(-1.03,1.03),61.437,rnd.random()*h),(.178,.031,.321),ember if j%3 else seam,0)
for j in range(-7,8):
    block("box girder",(j*1.497,26,11.81),(1.416,81,1.385),ash,.063)
    if j%2:
        block("deck drain",(j*1.497-.621,26,11.051),(.083,81,.132),char,.016)
block("sheet",(0,28,12.547),(24,87,.296),concrete,.042)
def col(x,y):
    sg=1 if x>0 else -1
    front=y-.916
    block("plinth",(x,y,.521),(2.601,2.293,1.182),silt,.082)
    block("toe",(x,y,.27),(2.781,2.457,.464),inset,.052)
    block("neck",(x,y,1.251),(2.439,2.104,.362),concrete,.061)
    # The long mould line and three darknesses above each footing.
    for i in range(10):
        block("lift",(x,y,1.69+.562*i),(2.098,1.829,.561),concrete if i%4 else ash,.014)
    for z in (1.837,3.533,5.207,6.872):
        for side in [-1,1]:
            xx=x+side*.793
            block("tie hole",(xx,front,z),(.067,.014,.067),inset,.005)
    # Sweep both shoulders out to meet the soffit. Leave the arch open.
    for direction in [-1,1]:
        d=sg*direction
        sweep=4.012 if direction<0 else 4.294
        for band in range(4):
            zs=6.542+.25*band
            a=1.047-.247*band
            profile=[(x+d*(a+sweep*(1-cos(j*pi/48))),zs+(10.524-zs)*sin(j*pi/48)) for j in range(25)]
            profile+=[(profile[-1][0],11.175),(x,11.175),(x,zs)]
            pts=[(u,y+q*(.939+.046*band),v) for q in [-1,1] for u,v in profile]
            n=len(profile)
            faces=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
            m=mesh("fanned soffit",pts,faces,concrete if band%2 else ash,False)
            be=m.modifiers.new("nosing","BEVEL");be.width=.027;be.segments=2
    block("capital",(x,y,10.969),(9.919,2.403,.501),ash,.062)
    # Conduit, expansion brackets, four rivet lines.
    for off in [-.846,-.712]:
        line("main",[(x+sg*off,front-.052,1.094),(x+sg*off,front-.052,6.619),(x+sg*(off-.645),front-.131,9.083),(x+sg*(off-2.268),front-.171,10.431)],.041,rib)
    for z in [1.583,2.628,4.773,6.191]:
        block("strap",(x-.781*sg,front-.066,z),(.354,.164,.073),char,.011)
    for j in range(9):
        u=(j-4)*.175
        height=2.814+2.939*(.5+.5*cos(pi*(j/5+.111*y)))*.781+.233*(j%2)
        xx=x+u*sg
        start=1.687+.415*abs(u)
        lathe("diapason",(xx,front-.235,start),[(.019,0),(.043,.087),(.071,.426),(.083,.451),(.083,height),(.078,height),(.078,height-.147),(0,height-.153)],tin if j%2 else rib,24)
        block("mouth",(xx,front-.314,start+.563),(.11,.021,.168),char,.008)
        block("lip",(xx,front-.327,start+.647),(.121,.026,.022),brass,.003)
        for z in [.464,height-.111]:
            rim((xx,front-.235,start+z),.084,.009,brass)
    for z in [1.607,2.792,3.596]:
        block("wind chest",(x,front-.173,z),(1.764,.271,.111),oak,.021)
    for side in [-1,1]:
        block("reflector",(x+side*.89,front-.094,1.491),(.071,.053,.123),sodium,.018)
    block("foot light",(x,front-.396,1.521),(1.404,.11,.057),ember,.014)
    light((x,front-.781,1.5),(x,front,4.172),(1,.471,.163),109,1.026,.103)
    # On the inside of each pier a halogen tube stencilled by its cage.
    xx=x-sg*1.117
    block("sconce",(xx,y,4.78),(.264,1.161,.336),char,.033)
    block("lamp",(xx-sg*.144,y,4.765),(.172,.931,.229),emberglass,.021)
    for j in range(-3,4):
        block("cage",(xx-sg*.236,y+j*.137,4.765),(.059,.023,.278),char,.005)
    if y<29:
        light((xx-sg*.319,y,4.712),(xx-sg*5,y-.116,2.79),(1,.378,.094),184,.881,.186)
for y in (1,11,21,31,41,51):
    for x in [-5,5]:
        col(x,y)
    block("rib",(0,y,10.911),(22,2.305,.331),concrete,.037)
    # Wiring sag makes the otherwise static ceiling carry a long perspective.
    for x in (-2.793,2.793):
        line("flex",[(x,y,10.664),(x,y+5,10.041),(x,y+10,10.664)],.037,char)
        for i in (3,5,7):
            pearl((x,y+i,10.017+.023*(i-5)**2),.071,emberglass)
# Three treads, followed by a front door with nothing behind.
def home(x,y):
    for j in range(3):
        yy=y-1.217+j*.394
        z=.221+j*.242
        block("riser",(x,yy,z*.5),(2.239,.401,z),oak,.016)
        block("step",(x,yy-.041,z),(2.319,.476,.062),oak,.017)
        block("brass strip",(x,yy-.279,z),(2.241,.029,.021),brass,.004)
    block("landing",(x,y+.109,.333),(2.327,.772,.756),oak,.028)
    for s in (-1,1):
        for j in range(3):
            yy=y-1.217+j*.394
            z=.221+j*.242
            lathe("newel",(x+s*1.071,yy,z),[(.079,0),(.08,.071),(.033,.142),(.026,.607),(.059,.653),(.032,.716),(.037,.882)],char,18)
            pearl((x+s*1.071,yy,z+.884),.067,brass)
        line("rail",[(x+s*1.071,y-1.291,1.057),(x+s*1.071,y-.447,1.592),(x+s*1.071,y,1.64)],.036,brass)
        block("jamb",(x+s*.728,y,2.08),(.183,.181,2.733),paint,.023)
        block("gilt",(x+s*.801,y-.098,2.101),(.028,.026,2.696),brass,.008)
    block("lintel",(x,y,3.514),(1.869,.38,.174),oak,.025)
    block("coping",(x,y,3.635),(1.969,.536,.103),char,.031)
    # A real narrow opening. The bright slice on the right goes to infinity.
    block("warm room",(x,y+.041,2.079),(1.389,.046,2.641),emberglass)
    block("door",(x-.115,y-.091,2.022),(1.106,.122,2.53),paint,.026)
    for j in [-1,1]:
        xx=x-.115+j*.236
        block("panel",(xx,y-.153,1.427),(.394,.033,.927),oak,.029)
        block("field",(xx,y-.177,1.427),(.336,.024,.865),paint,.019)
        block("light",(xx,y-.157,2.689),(.37,.035,.905),emberglass,.01)
        block("sash",(xx,y-.187,2.682),(.414,.024,.029),oak)
        block("sash",(xx,y-.184,2.69),(.02,.023,.918),oak)
    block("letter plate",(x-.115,y-.169,2.083),(.356,.034,.115),brass,.014)
    pearl((x+.359,y-.196,1.939),.056,brass)
    block("transom",(x,y-.09,3.35),(1.31,.107,.132),sodium)
    light((x+.538,y-.232,1.715),(x+.263,y-2.77,.064),(1,.409,.086),118,.223,1.866)
    light((x-.635,y-.954,2.917),(x,y,1.709),(1,.596,.263),27,.364,.762)
home(.379,6.235)
# A ladder hooks over the near pier. A loop of orange pipe, copper clips,
# raised water marks and a small colony of maidenhair taking hold above it.
orange=pigment("lifebuoy",(.829,.126,.023),.363,.032,14)
for x in [-4.315,-3.807]:
    line("ladder",[(x,-.201,1.094),(x,-.477,1.417),(x,-.741,1.246),(x,-.741,-.26)],.033,rib)
for j in range(5):
    z=.121+.257*j
    line("rung",[(-4.314,-.741,z),(-3.809,-.741,z)],.025,brass)
for i in range(4):
    o=rim((4.223,-.49,1.864),.391+.037*i,.034,orange)
    o.rotation_euler.x=pi/2
for i in range(4):
    a=i*pi*.5+.071
    o=block("reflective",(4.224+.452*cos(a),-.518,1.861+.452*sin(a)),(.147,.072,.089),cream,.009)
    o.rotation_euler.y=-a
line("tow",[ (4.651,-.414,1.896),(4.939,-.586,1.609),(4.736,-.853,1.133),(4.641,-1.105,.823),(4.72,-1.125,-.031)],.018,cream)
for x,y in [(-5.8,-.45),(4.741,-.5),(5.261,9.633),(-5.189,9.741),(-4.644,19.71)]:
    for j in range(12):
        a=rnd.uniform(0,tau)
        u=Vector((x+.189*rnd.uniform(-1,1),y-.05,1.146))
        root=u
        last=u
        for m in range(1,10):
            r=.056*m
            u=root+Vector((cos(a)*r,sin(a)*r*.71-.163,.32*sin(r*6)+.162-r*.41))
            for g in [-1,1]:
                leafv=Vector((.077*sin(a)*g,-.094*cos(a)*g,.029))
                end=u+leafv
                mesh("maidenhair",[u,last,end,(u+end)*.5+Vector((0,0,.043))],[(1,0,3),(0,2,3),(1,3,2)],leaf if j%2 else leaf2)
            last=u
# Canalside after rain. One dark mirror and two pale skylines.
wet=pigment("slack water",(.034,.068,.117),.073,.812)
block("water",(0,15,-.176),(94,169,.352),wet,0)
block("blue hour",(0,68,16),(182,.21,44),dusk,0)
for side in (-1,1):
    block("sky",(side*49,16,21),(.131,172,48),dusk,0)
    for i in range(48):
        x=side*rnd.uniform(23,42)
        y=rnd.uniform(-5,58)
        z=rnd.uniform(2.35,13.346)
        block("mill",(x,y,z/2),(3.63,3.411,z),ash,.015)
        for k in range(5):
            zz=rnd.uniform(.58,z-.1)
            block("mill light",(x-1.82*side,y+1.16*rnd.uniform(-1,1),zz),(.069,.37,.477),ember if i%3 else far,0)
    for i in range(9):
        y=5.61*i+3.4
        light((side*12,y,6.76),(0,y-1,2.302),(.227,.518,1),497,5.76,6)
light((1.25,-5.64,6.743),(-1.05,2.64,3.49),(.717,.632,.541),287,6.64,2.051)
light((-1.01,16,8.02),(0,8,1.616),(.178,.475,1),1264,5.671,4.682)
light((.01,29,3.569),(0,39,1.2),(1,.362,.129),771,5.38,2.739)
cam=put("in the water",bpy.data.cameras.new("underpass"))
cam.data.lens=20.3 if not beat else 54
cam.location=(-1.147,-8.43,1.407) if not beat else (-.856,-6.155,2.53)
target=Vector((.216,10.33,2.863))
if beat:target=Vector((.041,6,1.217))
cam.rotation_euler=(target-cam.location).to_track_quat("-Z","Y").to_euler()
scene.camera=cam
bpy.context.view_layer.update()
def look(point):
    q=world_to_camera_view(scene,cam,Vector(point))
    return (round(q.x,7),round(1-q.y,7),round(q.z,5))
anchors={"room":look((.379,6.235,2.129)),"door":look((.924,6.235,1.624)),
    "foot":look((.379,4.758,0)),"sky":look((0,2000,0)),
    "sills":[look((.379,4.739+j*.394,.221+j*.242)) for j in range(3)],
    "banks":[[look((x,y-.916,1.51)) for x in (-5,5)] for y in (1,11,21,31,41,51)],
    "keys":[[look((x+(j-4)*.175,y-1.243,2.25+.415*abs(j-4)*.175)) for j in range(9)] for x,y in [(-5,1),(5,1),(-5,11),(5,11)]],
    "objects":len(scene.objects),"samples":samples,"blender":bpy.app.version_string}
print(anchors["room"],anchors["foot"],anchors["sky"],anchors["banks"][0],anchors["objects"],flush=True)
bpy.ops.render.render(write_still=True)
with dest.with_suffix(".json").open("x") as out:
    json.dump(anchors,out)
