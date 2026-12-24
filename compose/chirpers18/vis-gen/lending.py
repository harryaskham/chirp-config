"""Inside Lane. The Lending Library. Reading room, Indian rosewood guitar and rosette.
Blender 5.2.2, background, factory startup, CPU. One metre in the library is two centimetres outdoors.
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
slate=pigment("trough",(.117,.143,.182),.484,.57,19)
brick=pigment("clinker",(.333,.073,.031),.641,.031,19)
buff=pigment("nap",(.641,.371,.09),.84,0,113)
moss=pigment("moss wool",(.131,.231,.084),.84,0,89)
rose=pigment("carnation",(.631,.042,.035),.473,.07,16)
blue=pigment("nightlight",(.133,.382,.771),.32,.06,0,2.3)
shade=pigment("paper",(.938,.581,.171),.286,.176,0,2.381)
linen=pigment("bed linen",(.734,.693,.628),.781,0,43)
sea=pigment("water colour",(.066,.253,.287),.706,0,73)
black=pigment("square",(.024,.029,.038),.372,.18,0)
def leg(x,y,top,r=.046,m=oak):
    lathe("lathe",(x,y,0),[(r,0),(r,.062),(.61*r,.093),(.89*r,top-.158),(r*1.21,top-.062),(r,top)],m,14)
def table(x,y,z,w,d):
    for i in (-1,1):
        for j in (-1,1):
            leg(x+i*(w*.5-.11),y+j*(d*.5-.124),z,.058)
    block("apron",(x,y,z-.133),(w-.172,d-.178,.185),oak,.02)
    block("top",(x,y,z),(w,d,.086),oak,.017)
    block("inset",(x,y-d*.5,z),(w-.07,.012,.014),brass,.005)
def bulb(x,y,z,power,c):
    d=bpy.data.lights.new("pool","POINT")
    d.energy=power;d.color=c;d.shadow_soft_size=.247
    o=put("pool",d);o.location=(x,y,z)
def shade_at(x,y,z,tablelamp=False):
    if tablelamp:base=.067;length=z
    else:base=z+.258;length=2.987
    lathe("cord",(x,y,base),[(.022,0),(.022,length-base)],brass if tablelamp else ebony,12)
    lathe("lamp",(x,y,z),[(.313,0),(.222,.289),(.041,.312),(.043,.362),(0,.367)],shade,36)
    for h,r in [(0,.313),(.268,.224)]:rim((x,y,z+h),r,.013,brass)
    pearl((x,y,z-.054),.072,ember)
    if tablelamp:lathe("foot",(x,y,0),[(0,.01),(.174,.01),(.177,.069),(.046,.094)],iron,24)
    bulb(x,y,z-.162,39,(1,.453,.134))
def flower(x,y,z,r,h,m=lapis,n=17):
    lathe("ceramic",(x,y,z),[(.72*r,0),(r,r*1.53),(r*1.08,1.57*r),(1.07*r,1.73*r),(0,1.73*r)],m,24)
    for j in range(n):
        a=j*2.397
        start=Vector((x,y,z+1.53*r))
        d=h*rnd.uniform(.37,.63)
        v=Vector((d*cos(a),d*sin(a),h*rnd.uniform(.39,1.05)))
        mid=start+.62*v+Vector((0,0,h*.117))
        cross=.089*h*Vector((sin(a),-cos(a),.43))
        line("rib",[start,mid,start+v],.005,leaf2)
        mesh("blade",[start+v*.21,mid+cross,mid-cross,start+v,mid+Vector((0,0,.04))],[(0,1,4),(0,4,2),(1,3,4),(2,4,3)],leaf if j%2 else moss)
        if j%4==0:pearl(start+v,.043,rose)
def picture(x,z,w,h,col):
    block("frame",(x,1.022,z),(w,.087,h),oak,.02)
    block("mount",(x,.964,z),(w-.087,.039,h-.091),linen,.007)
    block("print",(x,.938,z),(w-.157,.023,h-.169),col,.003)
    a=pearl((x+w*.143,.914,z+h*.129),.093,sugar);a.scale.y=.15

plum=pigment("velvet",(.243,.022,.046),.67,0,91)
walnut=pigment("rim",(.146,.041,.015),.348,.08,-8)
mother=pigment("abalone",(.415,.713,.634),.243,.461,67)
if not beat:
    # Tiny library. Soft furnishings, one open book. The empty chair
    # is pointing at the window. The wallpaper is also sheet music.
    block("wall",(0,1.157,1.507),(4.07,.224,3.1),sea,.033)
    for j in range(21):
        for i in range(5):
            x=(j-10)*.194
            z=.378+i*.442+.063*sin(1.41*j+i)
            line("leaf",[(x,1.035,z),(x+.046,1.034,z+.074),(x,1.033,z+.134),(x-.046,1.032,z+.074),(x,1.035,z)],.003,brass)
    for side in [-1,1]:
        block("case",(side*2,0,1.54),(.119,2.463,3.19),walnut,.026)
        block("jamb",(side*1.973,-1.233,1.54),(.161,.14,3.19),oak,.023)
        block("line",(side*1.973,-1.314,1.54),(.036,.033,3.17),brass,.009)
        for z in [.031,.199,2.836,3.033]:
            block("capital",(side*1.976,-1.27,z),(.217,.221,.065),brass,.008)
        x=side*1.314
        for j in range(7):
            z=.069+j*.454
            block("shelf",(x,.722,z),(1.124,.622,.055),oak,.01)
            block("fascia",(x,.392,z),(.982,.042,.038),walnut,.006)
            if j>=6:continue
            if (j,side) in [(2,-1),(4,1)]:
                flower(x,.502,z+.032,.088,.264,lapis,11)
                continue
            pos=x-.528
            while pos<x+.413:
                w=rnd.uniform(.065,.133)
                h=rnd.uniform(.229,.385)
                mat=rnd.choice([plum,brick,night,lapis,sea,moss,walnut,cloth,linen,rose])
                d=rnd.uniform(.44,.56)
                block("volume",(pos+w*.5,.993-d*.5,z+.031+h*.5),(w-.006,d,h),mat,.01)
                for q in [.13,.74,.81]:
                    block("gilt",(pos+w*.5,.989-d,z+.031+h*q),(w*.826,.013,.009),brass,.002)
                pos+=w
        for u in [-.557,.557]:
            block("upright",(x+u,.73,1.438),(.052,.632,2.912),walnut,.011)
    for j in range(14):
        block("boards",(0,1.075-j*.171,-.039),(4.16,.167,.081),oak,.003)
    block("roof",(0,0,3.127),(4.211,2.701,.211),walnut,.029)
    block("skirting",(0,-1.26,-.095),(4.237,.271,.202),walnut,.036)
    for z in [-.16,.005,3.135,3.209]:
        block("edge",(0,-1.396,z),(4.147,.026,.018),brass,.004)
    block("blue beyond",(0,1.017,1.787),(1.303,.06,1.821),blue)
    for j in [-1,0,1]:
        block("glazing bar",(j*.621,.941,1.786),(.054,.113,1.857),oak)
        block("transom",(0,.941,1.786+j*.876),(1.324,.11,.061),oak)
    block("sill",(0,.883,.873),(1.508,.477,.084),cream)
    flower(.463,.824,.923,.132,.443,cream)
    # A reading lamp with a pleated silk shade.
    shade_at(.942,-.39,1.562,True)
    for j in range(28):
        a=tau*j/28
        line("flute",[(.942+.317*cos(a),-.39+.317*sin(a),1.562),(.942+.226*cos(a),-.39+.226*sin(a),1.851)],.008,brass)
    # The armchair, its buttons, piping and a half-open hardback.
    block("chair",(-.157,.021,.286),(1.279,1.064,.432),plum,.141)
    block("squab",(-.157,-.076,.519),(1.122,.917,.189),rose,.077)
    block("back",(-.157,.423,.89),(1.204,.249,1.382),plum,.124).rotation_euler.x=-.041
    for i in range(4):
        for j in range(3):
            pearl((-.514+i*.239,.284,.829+j*.241),.029,brass)
    for side in [-1,1]:
        x=-.157+side*.575
        block("arm",(x,-.057,.671),(.218,1.081,.475),plum,.094)
        line("piping",[(x,-.613,.543),(x,-.611,.789),(x,-.531,.887),(x,.308,.879)],.012,brass)
        for y in [.241,-.443]:leg(x,y,.276,.041)
    table(-1.323,-.413,.632,.812,.813)
    for i in range(3):
        block("covers",(-1.341,-.413,.719+.089*i),(.514,.43,.087),[moss,walnut,lapis][i],.008)
        block("paper",(-1.341,-.621,.719+.089*i),(.473,.01,.057),sugar,.002)
    for side in [-1,1]:
        for j in range(7):
            o=block("page",(-.163+.198*side,-.31,.641+.009*j),(.416,.427,.011),linen if j else paint,.003)
            o.rotation_euler.y=-side*.113
    for i in range(7):
        x=(i-3)*.53
        for j in range(3):
            block("drawer",(x,-1.28,-.054+j*.044),(.304,.06,.018),brass,.002)
    for j in range(2):
        a=1 if j else -1
        rim((1.771*a,-.162,3.276),.121,.024,brass).rotation_euler.x=pi/2
    light((-1,-3.41,1.327),(0,0,1.223),(.481,.613,1),53,2.121,2.424)
    light((1.83,-2.83,2.617),(0,.062,1.462),(1,.547,.233),31,.943,1.334)
    light((0,.723,2),(-.4,-1.274,.191),(.443,.726,1),32,1.114,1.216)
    target=(0,0,1.55)
    size=6.68
else:
    # Swollen lower bout, waist and shoulder of the soundboard, purfling
    # in four laminations and the bridge. The six wires are live in film.
    honey=pigment("spruce",(.602,.224,.067),.327,.097,-5)
    contour=[(-14.1,0),(-14,2.514),(-13.39,4.703),(-11.85,6.911),(-9.82,8.02),(-7.495,8.366),(-5.36,8.087),(-3.47,7.314),(-1.1,5.918),(.6,5.655),(2.219,6.038),(4.127,6.482),(5.91,6.282),(7.449,5.51),(8.641,4.165),(9.431,2.205),(9.614,0)]
    pts=[]
    for i in range(len(contour)-1):
        for k in range(12):
            t=k/12
            def fit(q):
                a,b,c,d=[contour[max(0,min(len(contour)-1,i+l))][q] for l in (-1,0,1,2)]
                return .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
            pts.append((fit(0),fit(1)))
    pts.append(contour[-1])
    pts+= [(x,-z) for x,z in reversed(pts[1:-1])]
    verts=[];faces=[]
    for i,(x,z) in enumerate(pts):
        r=(x*x+z*z)**.5
        verts.extend([(2.894*x/r,.022,2.894*z/r),(x,0,z),(x,2.137,z),(2.894*x/r,1,2.894*z/r)])
        n=i*4;l=((i+1)%len(pts))*4
        faces.extend([(n,l,l+1,n+1),(n+1,l+1,l+2,n+2),(n+3,l+3,l,n)])
    o=mesh("spruce top",verts,faces,honey,False)
    o.data.materials.append(walnut)
    for f in o.data.polygons:f.material_index=int(f.index%3!=0)
    for u,m,r in [(1,cream,.061),(.989,ebony,.034),(.981,brass,.021),(.972,walnut,.046)]:
        line("binding",[(x*u,-.027,z*u) for x,z in pts+[pts[0]]],r,m,False)
    # Cavity, mother-of-pearl compass and marquetry. No lettering.
    block("cavity",(0,1.561,0),(6.8,.31,6.711),ebony)
    for r,w,m in [(2.899,.056,iron),(2.978,.04,walnut),(3.055,.017,cream),(3.173,.085,night),(3.253,.026,cream),(3.41,.146,walnut),(3.554,.021,brass),(3.65,.091,night),(3.748,.035,cream),(3.811,.024,brass),(3.873,.013,walnut)]:
        rim((0,-.044,0),r,w,m).rotation_euler.x=pi/2
    for j in range(120):
        a=tau*j/120
        for r,d,m in [(3.413,.149,mother if j%2 else brass),(3.644,.079,brass if j%3 else cream)]:
            point=[((r+dr)*cos(a+da),-.211,(r+dr)*sin(a+da)) for da,dr in [(0,-d),(.022,0),(0,d),(-.022,0)]]
            mesh("lozenge",point,[(0,1,2,3)],m,False)
        pearl((3.164*cos(a),-.129,3.164*sin(a)),.043,cream)
    block("fretboard",(12.746,-.197,0),(17.177,.467,2.247),ebony,.128)
    for k in range(17):
        x=4.676+.48*k+.031*k*k
        block("fret",(x,-.461,0),(.057,.072,2.134),brass,.019)
        if k in [2,6,10,13]:pearl((x-.364,-.444,0),.142,mother)
    block("bridge",(-8.431,-.162,0),(1.586,.41,5.816),walnut,.164)
    block("bone",(-8.1,-.395,0),(.157,.324,2.213),cream,.047)
    for k in range(6):
        z=(k-2.5)*.326
        pearl((-8.641,-.442,z),.12,ebony)
        pearl((-8.641,-.554,z),.047,mother)
    for j in range(167):
        a=tau*rnd.random()
        r=rnd.uniform(3.974,5.611)
        pearl((r*cos(a),-.029,r*sin(a)),rnd.uniform(.012,.073),brass if j%4==0 else slate)
    light((-9,-8,2.667),(0,0,0),(1,.52,.221),1181,1.721,6.971)
    light((6,-9,7.737),(0,0,0),(.37,.519,1),1319,3.41,7.297)
    light((-1.728,-3.18,-5.161),(0,0,0),(.389,.726,1),339,7,.691)
    size=32 if beat==1 else 11.36
    target=(0,0,0)
cam=put("front",bpy.data.cameras.new("front"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2])
cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
