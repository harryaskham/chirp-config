"""The warm seat, One Stop Short. A sleeper has risen; the nap still remembers.
Blender 5.2.2, background, factory startup, CPU. Width of a double bench = 2.0.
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
scene.world.color=(.022,.044,.089)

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


from math import exp,sqrt
wool=pigment("deep blue moquette",(.014,.061,.101),.92,0,182)
moss=pigment("moss thick as velvet",(.042,.169,.147),.94,0,97)
maroon=pigment("oxblood piping",(.284,.022,.032),.52,0,34)
wine=pigment("bakelite",(.24,.021,.013),.38,.11,23)
wheat=pigment("oat",(.83,.56,.23),.74,0,43)
teal=pigment("horizon",(.054,.328,.36),.85,0,129)
ivory=pigment("opal",(.937,.648,.334),.27,.06,0,1.54)
floor=pigment("ribbed rubber",(.016,.024,.033),.5,0,38)
nib=pigment("crown",(.36,.228,.04),.19,.69,22)
tungsten=pigment("amber",(.985,.37,.083),.21,.27,0,4)
# Y points down the seat away from us. Left seat coordinate (u, v)
# runs from the aisle to the wall and from heel to knee.
def dent(u,v):
    return exp(-(((u-.282)/.184)**2+((v-.414)/.34)**2)*.84)
def cushion(u,v,back=False):
    d=dent(u,v)
    if back:
        return Vector((-1.58-.204*v+.057*sin(pi*v)-d*.058,-1.08+2.13*u,.47+1.33*v))
    return Vector((-1.515+1.19*v,-1.08+2.13*u,.548+.062*sin(pi*v)-.147*d-.013*exp(-((u-.505)/.024)**2)))
def rule(u,v,back=False):
    if back:return Vector((.155,0,0))
    return Vector((0,0,.155))
def face(back=False):
    n=96
    pts=[cushion(i/n,j/n,back) for i in range(n+1) for j in range(n+1)]
    faces=[]
    for i in range(n):
        for j in range(n):
            a=i*(n+1)+j
            f=(a,a+n+1,a+n+2,a+1)
            faces.append(f if back else f[::-1])
    obj=mesh("brocade",pts,faces,wool)
    s=obj.modifiers.new("padding","SOLIDIFY")
    s.thickness=.181
    b=obj.modifiers.new("double welt","BEVEL")
    b.width=.054;b.segments=6;b.limit_method="ANGLE";b.use_clamp_overlap=False
    for u in [.038,.492,.51,.962]:
        line("welt",[cushion(u,j/30,back)+rule(u,0,back)*.02 for j in range(1,30)],.0075,maroon)
    for v in [.041,.952]:
        line("welt",[cushion(j/40,v,back)+rule(0,v,back)*.02 for j in range(1,40)],.008,maroon)
    # Lay the stitched pattern on the distorted cloth, broken along both welts.
    # A four-note unit: three overlapping wing shapes and an amber fleck.
    batches=[([],[]) for _ in range(4)]
    def shred(idx,coords):
        vs,fs=batches[idx]
        base=len(vs)
        for (u,v) in coords:
            vs.append(cushion(u,v,back)+rule(u,v,back)*(.021+.003*idx))
        fs.append(tuple(range(base,len(vs))))
    for row in range(11 if back else 9):
        for col in range(12):
            u=.078+col*.0758+.017*(row%2)
            v=.095+row*(.08 if back else .098)
            if abs(u-.50)<.026 or u>.94:continue
            for z in range(3):
                a=u-.028+.009*z
                h=v-.028+.015*z
                n=(1,2,0)[z] if (col+row*2)%4 else (2,3,1)[z]
                for j in range(5):
                    w=j/5
                    p=a+.053*w;q=h+.043*w-.026*w*w
                    r=a+.053*(w+.2);t=h+.043*(w+.2)-.026*(w+.2)**2
                    shred(n,[(p,q),(r,t),(r,t+.01*(.83-w)),(p,q+.01*(1-w))])
            if not (col+row)%3:shred(3,[(u-.021,v+.025),(u-.016,v+.035),(u-.011,v+.025),(u-.016,v+.015)])
    for i,(verts,faces) in enumerate(batches):mesh("flecks",verts,faces,[moss,teal,maroon,wheat][i])
face()
face(True)
# Grains of daylight caught in a mat of thousands of short curved fibres.
fibres=[([],[]) for _ in range(4)]
for i in range(12600):
    u=rnd.uniform(.068,.498);v=rnd.uniform(.064,.88)
    d=dent(u,v)
    if rnd.random()>.156+.83*d:continue
    p=cushion(u,v)
    a=rnd.uniform(0,tau)
    wd=rnd.uniform(.001,.004)
    h=rnd.uniform(.006,.061)*(.15+d)
    vec=Vector((wd*cos(a),wd*sin(a),0))
    vs,fs=fibres[rnd.choices([0,1,2,3],weights=(32,14,1,1))[0]]
    b=len(vs)
    drag=Vector((.24*h,-h*.28,h))
    vs.extend([p-vec,p+vec,p+vec*.65+drag*.6,p-vec*.65+drag*.6,p+drag+vec*.39])
    fs.extend([(b,b+1,b+2,b+3),(b+3,b+2,b+4)])
for i,(vs,fs) in enumerate(fibres):mesh("raised pile",vs,fs,[moss,teal,wheat,seam][i])
# Chrome rail on the lip of the back, rosewood arm and the bell by the aisle.
for y in [-1.1,1.08]:
    line("side", [(-1.846,y,.286),(-1.94,y,1.77),(-1.796,y,1.92),(-1.737,y,1.81)],.033,brass)
    line("frame",[(-1.87,y,.35),(-1.429,y,.204),(-.419,y,.238),(-.284,y,.38)],.031,brass)
    line("arm",[(-1.63,y,.963),(-1.35,y,.857),(-.511,y,.798),(-.462,y,.73),(-.57,y,.348)],.028,brass)
    block("armrest",(-1.051,y,.859),(.97,.134,.091),oak,.043).rotation_euler.y=.082
    for x in [-1.43,-.67]:
        pearl((x,y,.908-.082*(x+1.051)),.017,brass)
line("top handle",[(-1.845,-1.1,1.851),(-1.854,-.99,1.93),(-1.853,-.526,1.948),(-1.853,.85,1.948),(-1.85,1.08,1.88)],.032,brass)
for z in [.25,.325]:
    line("seat edge",[(-.329,-1.07,z),(-.301,.005,z),(-.329,1.061,z)],.022,nib)
for y in [-.843,.853]:
    block("leg",(-.814,y,-.064),(.178,.105,.636),paint,.03)
block("deck",(-.969,0,.212),(1.302,2.09,.112),night,.043)
# Floor and dado. Ribbed rubber with a slightly wet edge.
block("floor",(0,0,-.411),(8.5,4,.137),floor)
for j in range(77):
    line("fluting",[(-5,-1.97+j*.045,-.34),(5,-1.97+j*.045,-.34)],.004,floor)
block("toe board",(0,1.25,.178),(9,.178,1.06),paint)
for z in [-.186,.397,.654]:block("trim",(0,1.127,z),(9,.058,.045),brass)
block("ledge",(0,1.1,.729),(9,.276,.104),oak,.035)
for x in [-3,-1.45,1.23,3.61]:
    block("rib",(x,1.195,1.83),(.126,.173,2.306),paint,.025)
    for h in [-.088,.088]:
        block("gasket",(x+h,1.172,1.832),(.047,.087,2.27),ebony,.019)
    for z in [.817,1.063,2.35]:
        pearl((x,1.11,z),.02,brass)
for z in [.817,2.242,2.341]:
    block("sash",(0,1.17,z),(9,.112,.058),ebony,.014)
    block("daylight",(0,1.111,z+.021),(9,.022,.012),brass,.004)
# Right edge of the reverse bench; a second bright strip passing out of focus.
for z in [.389,.483]:
    block("forward seat",(1.897,-.02,z),(1.014,2.146,.145),wool,.067)
line("mirror handle",[(2.26,-1.1,.41),(2.26,-1.1,.882),(1.579,-1.1,.846),(1.569,-1.1,.383)],.036,brass)
for x,y in [(1.149,.896),(-1.95,-1.181)]:
    line("pole",[(x,y,-.371),(x,y,3.2)],.036,brass)
    for z in [.106,.991,1.347,1.582]:
        rim((x,y,z),.04,.008,nib)
    block("bell",(x,y-.036,1.47),(.153,.139,.222),ebony,.046)
    for dy,r,mat in [(.118,.062,brass),(.134,.049,wine),(.143,.039,maroon)]:
        p=pearl((x,y-dy,1.481),r,mat)
        p.scale.y=.39
# Brass pull cord crosses in front of a night ventilation pane.
line("pull",[(-3,1.057,1.946),(-.872,1.066,1.798),(.17,1.073,1.873),(1.149,1.062,1.955)],.009,wheat)
for x,y,z in [(-.74,1.069,1.797),(.445,1.071,1.893)]:
    pearl((x,y,z),.021,brass)
    line("ribbon",[(x,y,z-.007),(x-.042,y, z-.102),(x-.061,y,z-.153),(x+.009,y,z-.201),(x+.068,y,z-.151),(x,y,z-.007)],.011,maroon)
m=pigment("cloud sea",(.98,.65,.29))
nt=m.node_tree
pic=nt.nodes.new("ShaderNodeTexImage")
pic.image=bpy.data.images.load(str(Path(__file__).parent/"art"/"terrace.jpg"))
em=nt.nodes.new("ShaderNodeEmission")
em.inputs["Strength"].default_value=.97
nt.links.new(pic.outputs["Color"],em.inputs[0])
nt.links.new(em.outputs[0],nt.nodes["Material Output"].inputs[0])
back=mesh("outside",[(-5.71,2.23,-.49),(3.29,2.23,-.49),(3.29,2.23,4.57),(-5.71,2.23,4.57)],[(0,1,2,3)],m,False)
uv=back.data.uv_layers.new()
for k,co in enumerate([(.051,.051),(.949,.051),(.949,.949),(.051,.949)]):
    uv.data[k].uv=co
back.visible_shadow=False
back.visible_diffuse=False

# The small warm square persists; a key to a house on a seat.
def keypos(x,y,z=0):
    a=-.848+x*.854-y*.52
    b=-.488+x*.52+y*.854
    elev=cushion((b+1.08)/2.13,(a+1.515)/1.19).z
    return Vector((a,b,elev+.002+z))
for r in [.053,.066]:
    line("bow",[keypos(r*cos(t*tau/24),r*sin(t*tau/24),.031) for t in range(25)],.007,nib)
line("shaft",[keypos(.053,0,.031),keypos(.298,0,.031)],.013,brass)
for i,length in enumerate([.049,.041,.021,.044]):
    x=.229+i*.021
    line("bit",[keypos(x,0,.031),keypos(x,-length,.031)],.01,nib)
line("loop",[keypos(-.03,0,.041),keypos(-.055,.082,.027),keypos(-.135,.069,.023),keypos(-.107,-.031,.038),keypos(-.028,.012,.051)],.0035,seam)
light((-.093,1.002,1.921),(-.61,-.674,.329),(1,.526,.251),118,1.03,.47)
light((1.771,.449,2.36),(-1.379,-.35,.896),(.304,.571,1),59,1.618,1.693)
light((-1.16,-1.31,2.405),(-.814,0,.39),(1,.353,.134),16,.411,1.52)
light((.658,-2.471,.806),(-1.29,0,.891),(.325,.564,1),13,.96,.58)
cam=put("aisle",bpy.data.cameras.new("threshold"))
cam.data.lens=39
cam.location=(1.127,-4.116,2.093)
focus=Vector((-.208,-.06,.927))
cam.rotation_euler=(focus-cam.location).to_track_quat("-Z","Y").to_euler()
cam.data.dof.use_dof=True
cam.data.dof.focus_distance=(cam.location-keypos(0,0)).length
cam.data.dof.aperture_fstop=.48
cam.data.dof.aperture_blades=7
scene.camera=cam
bpy.context.view_layer.update()

def anchor(v):
    p=world_to_camera_view(scene,cam,Vector(v))
    return [round(p.x,7),round(1-p.y,7),round(p.z,6)]

pins={"bell":(1.149,.753,1.481),"key":keypos(0,0,.04),"dent":cushion(.282,.414),"top":cushion(.282,.414,True),
      "seat":[-.329,-1.07,.325],"sill":(0,1.17,.817)}
receipt={k:anchor(v) for k,v in pins.items()}
receipt.update(objects=len(scene.objects),samples=samples,version=bpy.app.version_string,beat=beat)
print("anchors",receipt,flush=True)
receipt["pile"]=[[anchor(cushion(i/80,j/40)) for j in range(1,40)] for i in range(1,80)]
receipt["pane"]=[anchor((x,1.17,z)) for x,z in [(-1.338,2.211),(1.118,2.211),(1.118,.848),(-1.338,.848)]]
bpy.ops.render.render(write_still=True)
with dest.with_suffix(".json").open("x") as out:
    json.dump(receipt,out,separators=(",",":"))
