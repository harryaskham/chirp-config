"""The Lamplighter. Stained-glass Lepidoptera and a canal hoist.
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

from math import sqrt, atan2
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
amber=pigment("dawn",(1,.393,.057),.172,.217,13,1.17)
ice=pigment("ice",(.254,.797,.98),.25,.192,38,.83)
chalk=pigment("vanilla",(.94,.765,.387),.221,.231,42,.824)
wine=pigment("rose glass",(.693,.053,.079),.241,.157,23,.712)
violet=pigment("twilight",(.186,.095,.429),.117,.321,12,.643)
pool=pigment("aventurine",(.022,.474,.412),.214,.254,13,.846)
flame=pigment("glowing hearth",(1,.611,.136),.273,.232,0,5.17)
dust=pigment("blued",(.029,.049,.065),.424,.704,61)
def plate(at,r,h,m):
    return lathe("plate",at,[(0,0),(r-.022,0),(r,.011),(r,h-.011),(r-.014,h),(0,h)],m,96)
def polar(r,a,z,x=0,y=0):
    return x+r*cos(a),y+r*sin(a),z
def eye(x,y,z,rx,ry,m,ang=0):
    o=oval((x,y,z),rx,ry,.021,m)
    o.rotation_euler.z=ang
def wire(pts,r=.008,m=brass):
    line("leading",pts,r,m,False)
def wing(side,hind):
    # A family of rays from the hinge to a scalloped, rolled margin.
    if hind:
        edge=[(.17,.107),(.642,.217),(.971,.124),(1.272,-.051),(1.406,-.321),(1.344,-.521),(1.281,-.719),(1.096,-.839),(.976,-.99),(.754,-.933),(.629,-.721),(.49,-.592),(.269,-.478),(.178,-.412)]
    else:
        edge=[(.153,.182),(.313,.507),(.694,.844),(1.01,1.002),(1.384,1.038),(1.676,.923),(1.928,.79),(2.106,.571),(2.181,.421),(2.015,.361),(1.924,.26),(1.726,.224),(1.589,.088),(1.429,.029),(1.177,-.046),(.877,-.074),(.641,-.207),(.423,-.171),(.176,-.221)]
    z=.122 if hind else .273
    def at(j,t):
        a,b=edge[j]
        return (side*(.102+t*(a-.102)),t*b+(.101 if not hind else -.079)*(1-t),z+.084*sin(pi*t)+.008*sin(3*j))
    rings=[.012,.278,.501,.732,.893,1.]
    for i in range(len(edge)-1):
        for k in range(len(rings)-1):
            a,b=rings[k:k+2]
            u,v,w,h=at(i,a),at(i,b),at(i+1,b),at(i+1,a)
            color=(lapis,lagoon,pool,ice,cyan)
            if hind:color=(plum,wine,amber,chalk,cream)
            if (i+k)%5==1:color=(brass,pool,ice,cream,amber)
            if k==4 and i%2:color=(lagoon,)*5
            centre=tuple((p+q+r+s)/4 for p,q,r,s in zip(u,v,w,h))
            mesh("glass",[u,v,w,h,(centre[0],centre[1],centre[2]+.017)],[(j,(j+1)%4,4) for j in range(4)],color[k])
            wire([u,v,w,h,u],.007 if k<4 else .009,age)
            if k==4:
                pearl((centre[0],centre[1],centre[2]+.019),.022,sun)
            if k==3 and i%3==1:
                for j in range(4):
                    pt=at(i,.75+.036*j)
                    pearl((pt[0],pt[1],pt[2]+.016),.014,cyan)
    wire([at(i,1) for i in range(len(edge))],.017,sun)
    if hind:
        x,y=side*.974,-.491
        line("tail",[(side*.79,-.807,z),(side*.635,-1.012,z),(side*.686,-1.131,z),(side*.819,-1.181,z)],.032,brass)
        eye(side*.838,-1.175,z,.089,.047,cyan,.153*side)
    else:
        x,y=1.117*side,.521
    for j,(m,r) in enumerate([(sun,.211),(navy,.19),(brass,.129),(teal,.11),(jet,.081),(ember,.038)]):
        eye(x,y,z+.111+j*.027,r*1.16,r*.826,m,.42*side)
    for j in range(17):
        a=tau*j/17
        pearl((x+.245*cos(a),y+.191*sin(a),z+.153),.012,brass)
def moth():
    for side in (1,-1):
        wing(side,True)
        wing(side,False)
        for j in range(3):
            line("foot",[(0,.138-.131*j,0),(.297*side,.319-.264*j,.021),(.452*side,.535-.462*j,.017)],.011,copper)
        line("antenna",[(.04*side,.439,.37),(.097*side,.679,.331),(.232*side,.866,.289),(.454*side,1.021,.244),(.641*side,1.038,.309)],.017,brass)
        pearl((.649*side,1.038,.31),.049,amber)
        for j in range(9):
            line("comb",[(side*(.214+j*.026),.855+.016*j,.3),(side*(.172+j*.024),.973+.015*j,.287)],.005,brass)
    for i in range(10):
        oval((0,-.107-i*.079,.279),.152-i*.009,.131,.147-i*.009,copper if i%2 else age)
        eye(0,-.107-i*.079,.427-.009*i,.094-.007*i,.027,sun)
    oval((0,.389,.337),.18,.202,.152,brass)
    for side in [-1,1]:
        oval((side*.134,.457,.431),.069,.072,.062,jet)
        pearl((side*.167,.465,.482),.012,cyan)
    # The previous room, scarcely big enough to sit inside the thorax.
    block("house",(0,.062,.447),(.354,.439,.196),age,.054)
    for j in range(2):
        for k in range(2):
            block("window",((k-.5)*.129,.062+(j-.5)*.148,.547),(.103,.128,.024),flame,.012)
    for side in [-1,1]:
        block("lintel",(.117*side,.293,.55),(.309,.059,.056),brass,.01).rotation_euler.z=-side*.64
    for j in range(4):
        pearl((.163*(-1)**j,.213-.313*(j//2),.532),.021,sun)
def wheel():
    for r,w,z,m in [(2,.073,.12,brass),(1.79,.091,.146,age),(1.665,.051,.1,sun),(.527,.061,.172,copper),(.409,.113,.151,brass)]:
        rim((0,0,z),r,w,m)
    for j in range(36):
        a=j*tau/36
        o=block("tooth",polar(2.084,a,.132),(.243,.156,.194),brass,.021)
        o.rotation_euler.z=a
        screw(*polar(1.938,a,.242),.049,stone)
        if j%3==0:
            o=block("spoke",polar(1.092,a,.144),(1.449,.147,.111),age,.032)
            o.rotation_euler.z=a
            wire([polar(r,a,.201) for r in [.53,1.708]],.014,sun)
            for k in [-1,1]:
                line("brace",[polar(.624,a,.139),polar(1.013,a+k*.096,.114),polar(1.327,a+k*.218,.131),polar(1.712,a+k*.196,.117)],.037,brass)
            for r in [.627,1.517]:
                screw(*polar(r,a,.201),.054,brass)
        if j%3!=0:pearl(polar(1.789,a,.238),.041,ember)
    plate((0,0,0),.346,.293,age)
    plate((0,0,.29),.194,.091,brass)
    screw(0,0,.416,.113,stone)
def case():
    block("back",(0,0,-.39),(8.6,5.201,.349),ebony,.07)
    for k in range(24):
        x=(k-11.5)*.344
        block("board",(x,0,-.213),(.341,5.102,.172),oak,.023)
        block("lining",(x,0,-.131),(.284,5.173,.021),leather,.012)
        for y in [-1.928,1.928]:
            screw(x,y,-.076,.035,brass)
    for x,y,r in [(-1.213,.189,1.813),(2.031,-1.17,1.14),(2.813,.926,.961),(-3.212,-1.418,.749),(.823,1.81,.472),(1.248,.524,.874)]:
        plate((x,y,-.106),r,.091,dust)
        for j in range(5):
            rim((x,y,0),r*(1-j*.074),.016 if j else .042,brass if j==0 else age)
        for j in range(49):
            a=j*tau/49
            pts=[polar(r*u,a,.034,x,y) for u in [.827,.964]]
            wire(pts,.0067,brass)
            if j%7==0:screw(*polar(r*.687,a,.041,x,y),.037,brass)
        for j in range(7):
            a=j*tau/7
            line("petal",[polar(r*u,a+delta,.024,x,y) for u,delta in [(0,0),(.461,.265),(.631,0),(.461,-.265),(.1,0)]],.017,copper)
        plate((x,y,0),.183,.113,brass)
        screw(x,y,.143,.11,iron)
    for s in [-1,1]:
        for i,m in enumerate([age,brass,iron,copper]):
            y=s*(1.724+i*.084)
            line("stave",[(-4.174,y,.133),(-2.97,y,.173),(-2.317,y*1.415,.191),(.134,y*1.326,.138),(1.818,y*.841,.141),(4.189,y,.05)],.027,m)
        for j in range(8):
            pearl((3.397,j*.311*s,.061),.064,amber)
            screw(-3.872,j*.31*s,.057,.081,brass)
    for i in range(21):
        x=-3.547+i*.046
        line("return",[(x+.031*sin(j*tau/21),.22*cos(j*tau/21),.263+.214*sin(j*tau/21)) for j in range(22)],.019,brass,False)
    for i in range(5):
        x=.617+i*.076
        line("string",[(x,-2.61,.213),(x,.131,.194),(x+.317,1.077,.21),(x+.757,2.43,.229)],.009,sun)
teal=paint
mode=int(beat)
if mode==0:moth()
elif mode==1:
    scene.render.resolution_y=width
    wheel()
else:case()
light((-2,1,4),(0,0,0),(1,.631,.336),199,3.012,.713)
light((3,-3,3),(0,0,0),(.244,.492,1),151,1.381,2.672)
light((-2,4,2.376),(0,0,0),(1,.424,.141),196,4.067,.301)
light((1,2,1.27),(0,0,0),(.667,.936,1),24,1.713,.645)
cam=put("dial",bpy.data.cameras.new("case"))
cam.data.type="ORTHO";cam.data.ortho_scale=[4.736,4.61,8.11][mode]
cam.location=(0,0,13)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
