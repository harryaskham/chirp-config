"""Counterstep. A transverse slice of the nave and one loose organ key.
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

scene.render.film_transparent=True
scene.render.image_settings.color_mode="RGBA"
if not beat:
    scene.render.resolution_y=width
    col(.001,0)
    for i in range(7):
        x=(i-3)*1.496
        block("beam",(x,.057,11.613),(1.46,4.41,.81),ash,.071)
        block("cold joint",(x,-2.151,11.437),(.061,.052,.391),char,.008)
        for j in range(4):
            pearl((x-.481+j*.313,-2.163,11.903),.052,rib)
    block("viaduct",(0,0,12.39),(10.854,4.71,.807),concrete,.041)
    for side in [-1,1]:
        for j in range(2):
            line("electricity",[(0,-1.274,10.411+.114*j),(3.245*side,-1.373,9.131+.274*j),(5.611*side,-1.319,9.061+.14*j)],.023,char)
        for j in range(5):
            x=1.566+j*.889
            z=9.067+.05*(5.51-x)**2
            line("dropline",[(x*side,-1.344,z+.143),(x*side,-1.356,z-.207)],.016,char)
            pearl((x*side,-1.361,z-.216),.052,emberglass)
        line("lightning rod",[(.966*side,-1.158,6.66),(1.445*side,-1.317,9.137),(3.1*side,-1.314,10.49),(5.63*side,-1.328,10.797)],.02,brass)
    # Rose, quatrefoils, oil pipes and bolted steel face plates.
    for r,m in [(.794,tin),(.735,brass),(.649,iron),(.502,rib),(.484,brass),(.154,brass)]:
        rim((0,-1.215,8.514),r,.027,m).rotation_euler.x=pi/2
    for j in range(12):
        a=tau*j/12
        line("rose",[(r*cos(a+d),-1.244,8.514+r*sin(a+d)) for r,d in [(.116,0),(.327,.224),(.63,0),(.327,-.224),(.116,0)]],.018,brass)
        pearl((.682*cos(a),-1.233,8.514+.682*sin(a)),.041,emberglass if j%2 else brass)
        pearl((.329*cos(a),-1.217,8.514+.329*sin(a)),.06,far)
    line("ladder",[(1.029,-1.248,6.423),(1.544,-1.418,6.094),(1.541,-1.451,.371)],.028,brass)
    line("ladder",[(.73,-1.243,6.419),(1.134,-1.418,6.091),(1.134,-1.451,.383)],.028,rib)
    for i in range(19):
        z=.521+i*.302
        line("rung",[(1.127,-1.432,z),(1.556,-1.432,z)],.021,rib)
    for k in range(13):
        a=k*tau/13
        p=Vector((-1.142,-1.441,.483))
        for j in range(9):
            r=j*.087
            u=Vector((-1.142+r*cos(a),-1.441+r*sin(a),.483+.442*sin(3*r)+.177*r))
            line("bud",[p,u],.006,leaf)
            for i in [-1,1]:
                end=u+Vector((.09*sin(a)*i,-.107*cos(a)*i,.05))
                mesh("fern",[u,u+Vector((.051*cos(a),.051*sin(a),0)),end],[(0,1,2)],leaf2 if j%2 else leaf)
            p=u
    target=(0,0,6.08)
    pos=(0,-37,5.671)
    size=12.447
    light((-3,-4,8.421),(0,0,7.1),(.446,.513,1),263,5.416,4.031)
    light((1,-2,5),(0,0,3.1),(1,.551,.223),70,2.21,.52)
    light((0,-2.34,9),(0,-1,8.361),(1,.512,.22),53,.461,.267)
    light((-3,-1.201,1),(0,0,.951),(.352,.481,.931),150,1.4,3.617)
else:
    # Waterlogged ivory over a dovetailed mahogany lever. Copper returns
    # and three felt stops on the underside, a light under the thumb.
    block("lever",(0,0,.032),(3.664,4.15,.387),oak,.053)
    block("felt",(0,0,.241),(3.672,4.176,.077),iron,.023)
    block("ivory",(0,-.073,.376),(3.72,4.281,.231),cream,.061)
    block("lip",(0,-2.194,.296),(3.723,.147,.305),cream,.042)
    block("hairline",(0,-2.263,.233),(3.659,.021,.026),brass,.003)
    block("light",(0,-2.149,-.063),(3.571,.039,.087),sodium,.016)
    for i in [-1,1]:
        block("edging",(i*1.75,-.053,.492),(.023,4.131,.006),brass,.002)
        for j in range(9):
            r=.241+.054*j
            line("staple",[(i*r,-2.121,.124),(i*r,-2.229,-.213),(i*r,-1.921,-.397)],.018,brass)
    for j in range(13):
        a=tau*j/13
        pearl((.41*cos(a),-1.281+.41*sin(a),.496),.035,brass)
    for j in range(19):
        x=rnd.uniform(-1.624,1.646)
        r=rnd.uniform(.011,.046)
        pearl((x,rnd.uniform(-1.811,1.77),.493),r,rib)
    target=(0,0,.163)
    pos=(0,-21.36,3.42)
    size=4.17
    light((1,-3,5),(0,0,0),(.7,.822,1),293,2.1,4.6)
    light((-1,-5,1),(0,0,0),(1,.517,.225),144,2.163,.23)
cam=put("side",bpy.data.cameras.new("shore"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=pos
cam.rotation_euler=(Vector(target)-cam.location).to_track_quat("-Z","Y").to_euler()
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
