"""Morning Lift. The same flat, in the same place, in two scales; a silk envelope.
Blender 5.2.2, background, factory startup, CPU. Orthographic; metres.
Run with -- OUTPUT.png [samples [width [beat]]]. Never save a .blend in production.
"""
import json
from math import sqrt, cos, pi, sin, tau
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
def bed():
    for j in (-1,1):
        for y in [-.637,.638]:
            leg(.316+j*1.136,y,.417)
    block("bed frame",(.316,0,.363),(2.463,1.581,.198),paint,.067)
    block("mattress",(.316,0,.548),(2.453,1.564,.243),linen,.111)
    block("blanket",(-.061,0,.673),(1.841,1.612,.323),cloth,.153)
    for i in range(7):
        x=-.79+i*.194
        line("warp",[(x,-.802,.48),(x,-.818,.732),(x,-.701,.826),(x,.72,.826),(x,.79,.53)],.013,cream)
    for y in [-.39,.39]:
        block("pillow",(1.16,y,.806),(.63,.724,.261),linen,.11).rotation_euler.y=-.264
    for y in (-.73,.73):
        leg(1.56,y,1.269,.072,brass);pearl((1.56,y,1.261),.094,brass)
    block("rail",(1.56,0,1.171),(.129,1.54,.063),brass,.016)
    for i in range(7):leg(1.56,(i-3)*.196,1.141,.024,brass)
    picture(.18,1.934,1.38,.799,lapis)
    shade_at(-1.431,.06,1.218,True)
    for k in range(4):block("book",(-1.342,-.722,.053+k*.098),(.401,.305,.092),[oak,rose,moss,cloth][k]).rotation_euler.z=.1*k
def window(x,y,z):
    block("night",(x,1.013,z),(1.555,.047,1.731),blue,.029)
    for j in range(4):
        block("bar",(x-.741+j*.494,.951,z),(.059,.131,1.742),oak,.017)
    for i in [-1,0,1]:
        block("bar",(x,.951,z+i*.837),(1.593,.132,.059),oak,.016)
    block("sill",(x,.81,z-.893),(1.838,.408,.097),oak,.014)
    for side in (-1,1):
        for i in range(7):
            line("curtain",[(x+side*(.344+i*.108),.811,2.799),(x+side*(.778+i*.078),.742,1.533),(x+side*(.716+i*.079),.784,.676)],.074,buff if i%2 else sugar)
    block("rod",(x,.791,2.816),(2.798,.08,.067),brass)
def screen():
    table(-1.141,.217,.604,1.133,.814)
    block("set",(-1.132,.171,1.061),(1.087,.7,.856),oak,.127)
    block("mask",(-1.203,-.174,1.066),(.815,.087,.714),black,.104)
    block("screen",(-1.203,-.22,1.066),(.746,.117,.617),blue,.088)
    for z in [1.032,1.244]:
        o=pearl((-.725,-.217,z),.091,brass);o.scale.y=.4
    for a in [-1,1]:line("aerial",[(-1.154,.064,1.485),(-1.124+a*.358,.119,1.946)],.013,iron)
    picture(-.937,2.322,.888,.531,plaster)
    block("seat",(.671,-.041,.426),(1.473,1.113,.479),rose,.172)
    block("velvet",(.68,.344,.862),(1.377,.365,1.046),rose,.153)
    for x in [.071,1.29]:
        block("arms",(x,-.097,.696),(.307,1.108,.679),rose,.131)
    block("cushion",(.887,.038,.971),(.633,.217,.502),buff,.105).rotation_euler.y=.19
    shade_at(1.59,.433,1.841,True)
    bulb(-1.054,-.44,1.093,18,(.176,.446,1))
def kettle():
    before=set(scene.objects)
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
    
    for o in set(scene.objects)-before:
        o.location=o.location*.448+Vector((-.029,-.207,.926))
        o.scale*=.448
def tea_room():
    window(.043,0,1.824)
    table(-.061,-.171,.887,2.161,1.246)
    kettle()
    for x in [-.433,-.749]:
        lathe("cup",(x,-.471,.936),[(.074,0),(.113,.147),(.1,.151),(.085,.067),(0,.069)],cream,36)
        rim((x,-.471,1.081),.105,.009,brass)
    for x in (-1.374,1.371):
        block("seat",(x,-.294,.471),(.634,.682,.089),oak,.047)
        for sign in [-1,1]:
            for j in [-1,1]: leg(x+j*.254,-.294+sign*.266,.467)
        for j in range(-2,3):
            leg(x+x*.202,-.294+.124*j,1.184,.034)
        block("back",(x+x*.202,-.294,1.183),(.112,.736,.18),oak,.028)
    shade_at(.044,-.126,2.168)
def drying():
    for x in [-1.179,.077]:
        block("washer",(x,.241,.69),(1.163,1.146,1.374),cream,.041)
        for r,w,m in [(.426,.049,slate),(.36,.049,black),(.319,.043,lapis)]:
            rim((x,-.351,.624),r,w,m).rotation_euler.x=pi/2
        p=pearl((x,-.38,.625),.303,cloth);p.scale.y=.134
        for j in [-1,1]:pearl((x+j*.336,-.351,1.21),.065,black)
    for j in range(4):
        block("fresh",(-.614+j*.067,.14,1.447+j*.137),(.813,.757,.142),[moss,linen,rose,cloth][j],.066)
    line("clothesline",[(-1.934,-.156,2.704),(-.074,-.171,2.416),(1.953,-.182,2.714)],.012,brass)
    for i in range(5):
        x=-1.363+i*.676
        z=2.42+.074*x*x
        block("wash",(x,-.172,z-.303),(.417,.118,.599),[cream,sea,sugar,rose,linen][i],.054)
        for s in [-1,1]:
            block("peg",(x+s*.126,-.238,z),(.041,.067,.153),oak)
    flower(1.316,.446,0,.286,1.116)
    bulb(1.217,-.332,1.662,89,(.376,.662,1))
def roommusic():
    block("piano",(.204,.579,.781),(2.56,.712,1.551),ebony,.074)
    block("top",(.204,.551,1.606),(2.674,.835,.137),oak,.037)
    block("shelf",(.204,.038,.786),(2.516,.583,.131),ebony,.031)
    for j in range(35):
        x=-.916+j*.066
        block("ivory",(x,.054,.871),(.061,.399,.046),cream,.004)
        if j%7 not in (2,6):block("black",(x+.031,.128,.917),(.038,.241,.061),iron,.005)
    for s in [-1,1]:
        block("music",(.194+s*.173,.167,1.144),(.329,.038,.474),linen).rotation_euler.y=s*.074
        leg(.204+s*1.186,-.104,.821,.073)
    table(.239,-.721,.475,.916,.462)
    flower(.89,.526,1.674,.115,.492,cream)
    shade_at(-1.527,.031,1.679,True)
    picture(.14,2.364,.707,.746,cloth)
def winter():
    window(-.2,0,1.833)
    table(.182,.097,.642,2.422,.693)
    for j in range(5):
        flower(-.79+.465*j,.043,.691,.116+rnd.random()*.042,.373+rnd.random()*.495,oak)
    for x in [-1.491,1.486]:
        flower(x,-.596,.011,.221,1.725,cream)
    for x in [-1.574,1.476]:
        line("basket",[(x-.2,.059,2.327),(x,0,2.891),(x+.2,.054,2.327)],.022,brass,False)
        flower(x,.028,2.09,.177,.417,copper,9)
    bulb(.054,-.146,2.15,138,(1,.474,.119))
def flat(k):
    before=set(scene.objects)
    # Frame and cut line. Two brass runners mate to the moving cage.
    block("wall",(0,1.229,1.465),(4.262,.228,3.02),[sea,plaster,night,cloth,plaster,sea][k])
    for x in [-2.072,2.072]:
        block("return",(x,0,1.451),(.179,2.477,3.091),slate,.011)
        block("runner",(x,-1.261,1.455),(.111,.051,3.079),brass,.009)
        for j in range(6):
            block("cap",(x,-1.293,.274+j*.47),(.161,.076,.071),iron,.003)
    for z in [-.107,3.035]:
        block("slab",(0,0,z),(4.395,2.633,.183),slate,.024)
        block("trim",(0,-1.327,z),(4.343,.038,.029),brass,.003)
    for i in range(12):
        block("planks",(0,1.014-i*.187,-.017),(4.021,.181,.055),oak,.005)
    block("base",(0,1.032,.077),(4.022,.091,.156),oak)
    (bed,tea_room,winter,screen,drying,roommusic)[k]()
    light((-.144,-3.366,1.658),(0,.131,1.388),(.316,.517,1),38,2.416,1.439)
    for o in set(scene.objects)-before:
        o.location+=Vector(((k%3-1)*4.8,0,2.025-4.05*(k//3)-1.468))

scene.render.film_transparent=True
scene.render.image_settings.color_mode="RGBA"
if beat<2:
    flat(1)
    # Bring the 09 kitchen back to world zero.
    for o in list(scene.objects):
        o.location.z-=.557
    for j in range(2):
        x=-.433-j*.316
        lathe("tea",(x,-.471,1.055),[(0,0),(.094,0),(.098,.009),(0,.009)],tea)
        rim((x-.121,-.49,1.014),.043,.011,cream).rotation_euler.x=pi/2
        for n in range(3):
            for p in range(-4,5):
                a=p*.295-pi/2
                pearl((x+.104*cos(a),-.471+.104*sin(a),1.042+.012*n),.005,lapis if (n+p)%2 else seam)
    # Wind the last spoons into a little constellation on the wall.
    for j in [-1,1]:
        for i in range(4):
            x=j*(1.34+i*.142)
            line("stem",[(x,1.066,1.522),(x,1.06,2.132)],.018,brass)
            pearl((x,1.051,1.518),.059,brass)
        x=j*2.085
        line("tow",[(x,-1.38,3.376),(x,-1.395,-.278),(j*1.932,-1.396,-.378)],.038,brass)
        for i in range(19):
            z=.021+i*.167
            ring=rim((x,-1.387,z),.067,.013,copper if i%2 else brass)
            ring.rotation_euler.y=.324
        for i in range(8):
            x=j*(.294+i*.226)
            line("lashing",[(x-.11,-1.29,-.107),(x,-1.347,-.376),(x+.11,-1.289,-.107)],.011,brass)
            pearl((x,-1.357,-.336),.042,ember if i%2 else brass)
        for x in [1.864,2.064]:
            rim((x*j,-1.263,3.236),.128,.032,brass).rotation_euler.x=pi/2
    block("brass keel",(0,-.073,-.291),(4.461,2.724,.173),copper,.078)
    block("white line",(0,-1.414,-.284),(4.33,.032,.05),brass,.016)
    for i in range(37):
        x=-.733+.04*i
        z=2.02+.164*sin(i*.14)
        pearl((x,.924,z),.004+.011*rnd.random(),brass)
    light((-1.15,-1.417,1.66),(.267,0,1.321),(.721,.863,1),9,.052,.583)
    light((1.621,-1.36,2.352),(.21,0,1.023),(1,.591,.174),13,.128,.762)
    target=(0,0,1.475)
    size=1.942 if beat==0 else 7.68
else:
    scene.render.resolution_y=width*5//4
    purple=pigment("mulberry gauze",(.328,.022,.062),.478,.148,119,.143)
    persimmon=pigment("lac",(.742,.053,.019),.453,.113,88,.294)
    apricot=pigment("fruit silk",(.829,.29,.052),.591,.082,112,.473)
    petrol=pigment("peacock",(.017,.134,.161),.351,.144,78,.126)
    bleached=pigment("ripstop",(.898,.677,.342),.561,.021,77,.493)
    # Go back and forth through a gore in the pattern like a Jacquard loom.
    def silk(i,t,u,bias=0):
        a=tau*(i+u+.1)/24
        s=sin(t*pi/2)
        r=1.003*(1-t)**2+5.173*sin(pi*t)**.725*(.711+.453*t)
        r*=1+.024*sin(pi*u)**2
        return Vector((cos(a)*(r+bias),sin(a)*(r+bias),5.901+t*11.152))
    for i in range(24):
        for j,(start,end) in enumerate(zip([0,.066,.126,.268,.351,.693,.773,.881,.961],[.066,.126,.268,.351,.693,.773,.881,.961,1],strict=True)):
            verts=[];faces=[]
            for k in range(17):
                t=start+(end-start)*k/16
                for l in range(13):
                    verts.append(silk(i,t,l/12))
                    if l and k:
                        f=len(verts)-1
                        faces.append((f-14,f-13,f,f-1))
            mat=[petrol,apricot,purple if i%2 else persimmon,bleached if i%2 else petrol,[persimmon,apricot,persimmon,purple,petrol,bleached][i%6],petrol if i%2 else bleached,apricot if i%2 else purple,persimmon,petrol][j]
            mesh("gore",verts,faces,mat)
        line("cord",[silk(i,k/96,0,.027) for k in range(97)],.018,seam)
        for row in [.065,.125,.267,.35,.694,.774,.882,.962]:
            line("gold welt",[silk(i,row,j/12,.031) for j in range(13)],.016,brass)
        for x,z,r in [(.5,.331,.061),(.5,.71,.069)]:
            # Needle-point scallop: double gold wire, little lanterns at each tip.
            for n in range(2):
                line("scallop",[silk(i,z+(.007*n+(r-.011*n)*sin(pi*j/20)**.71)*(-1 if z>.5 else 1),j/20,.046) for j in range(21)],.016,seam if n else brass)
            pearl(silk(i,z+r*(-1 if z>.5 else 1),x,.068),.047,ember)
        for j in range(3):
            s=.496+(j-1)*.071
            r=.029 if j==1 else .018
            pts=[]
            for l in range(8):
                q=l*tau/8
                a=.337 if l%2==0 else .093
                pts.append(silk(i,s+r*sin(q)*a*3,.5+a*cos(q),.05))
            mesh("woven stars",pts+[silk(i,s,.5,.144)],[(k,(k+1)%8,8) for k in range(8)],seam)
        a=i*tau/24
        tie=Vector((1.097*cos(a),1.097*sin(a),5.341))
        line("shroud",[silk(i,.268,0,.044),tie],.011,brass)
        line("throat",[tie,Vector((1.001*cos(a),1.001*sin(a),5.941))],.024,brass)
        pearl(tie,.043,ember)
    for z,r,m in [(5.36,1.117,copper),(5.446,1.089,brass),(5.91,1.046,brass),(17.014,.391,copper)]:
        rim((0,0,z),r,.048,m)
    for j in [-1,1]:
        for i in range(6):
            x=j*(.271+.069*i)
            line("burner",[(x,.051,5.37),(x*1.1,.048,5.631),(x*.71,.063,6.496)],.042,ember)
    target=(0,0,11.2)
    size=11.814
    light((1.135,-7.642,6.65),(0,0,11),(1,.331,.063),647,3.91,3.83)
    light((-5,-5,17),(0,0,11),(1,.751,.436),1806,4.161,3.171)
    light((7,-3,15),(0,0,12),(.262,.54,1),935,3.184,6.742)
cam=put("still",bpy.data.cameras.new("hoist"))
cam.data.type="ORTHO";cam.data.ortho_scale=size*(1 if beat<2 else 1.25)
cam.location=(0,-37,target[2])
cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
