"""The Four Locks. A marquetry floodgate, its musicians and their cargo."""
import json
from math import sqrt, exp, cos, pi, sin, tau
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
vermilion=pigment("lacquer",(.562,.022,.018),.245,.18,34)
marine=pigment("railway blue",(.041,.168,.334),.241,.29,39)
ink=pigment("midnight enamel",(.014,.015,.033),.174,.43)
pewter=pigment("nickel",(.484,.581,.643),.193,.74)
garnet=pigment("red wool",(.373,.016,.009),.61,.09,71)
glacier=pigment("ice blue",(.206,.681,.97),.224,.21,0,4.13)
def oval(x,y,z,w,d,h,m):
    o=pearl((x,y,z),1,m);o.scale=(w,d,h);return o
def wheel(x,y,z,r,d,m,t=40):
    o=lathe("turn",(x,y,z),[(0,0),(r*.92,0),(r,.009),(r,d-.008),(r*.93,d),(0,d)],m,t)
    o.rotation_euler.x=pi/2
    return o
def ring(x,y,z,r,d,m):
    o=rim((x,y,z),r,d,m);o.rotation_euler.x=pi/2;return o
def pivot(x,y,z,r):
    wheel(x,y,z,r,.087,iron)
    wheel(x,y-.071,z,r*.881,.048,brass)
    wheel(x,y-.118,z,r*.561,.016,copper)
    o=block("slot",(x,y-.136,z),(r*.757,.014,.012),ebony,.003)
    o.rotation_euler.y=.59

verdigris=pigment("enamel",(.023,.178,.172),.24,.361,31)
claret=pigment("lining",(.238,.014,.019),.25,.21,19)
alabaster=pigment("blown glass",(.947,.523,.181),.201,.171,0,2.23)
walnut=pigment("cabin wood",(.208,.047,.013),.263,.041,-7)
def spire(x,z,w,d,m):
    lathe("finial",(x,d,z),[(0,0),(.216*w,0),(.246*w,.121*w),(.118*w,.268*w),(.106*w,.481*w),(.151*w,.526*w),(.081*w,.568*w),(.049*w,.821*w),(0,1.349*w)],m,28)
def hatch(x,y,z,r):
    wheel(x,y,z,r,.129,iron)
    ring(x,y-.121,z,r*.893,.046,brass)
    wheel(x,y-.139,z,r*.728,.061,alabaster)
    for k in range(10):
        a=tau*k/10
        pearl((x+r*.892*cos(a),y-.158,z+r*.892*sin(a)),.023,cream)
    for k in [-1,1]:block("grille",(x+r*.264*k,y-.236,z),(.017,.022,r*1.36),walnut)
    block("bar",(x,y-.217,z),(r*1.377,.028,.019),brass)

pearlwhite=pigment("opal",(.953,.941,.828),.179,.156,33)
scarlet=pigment("dragon",(.812,.033,.012),.237,.294,28)
amber=pigment("saffron",(.987,.217,.019),.223,.283,21)
aqua=pigment("turquoise",(.026,.424,.527),.192,.338,39)
mauve=pigment("wisteria",(.364,.332,.649),.257,.243,23)
jewel=pigment("citrine",(.997,.441,.044),.146,.443,0,.236)
target=(0,0,0)


rubber=pigment("rubber",(.021,.017,.025),.62,0,134)
saddle=pigment("buffed leather",(.186,.047,.021),.403,0,72)
basket=pigment("willow",(.664,.267,.061),.492,0,-14)
wine=pigment("pillarbox",(.614,.014,.023),.198,.251,24)
paper=pigment("laid",(.936,.783,.524),.719,0,45)
wax=pigment("wax",(.619,.013,.026),.276,.063,51)
def pos(x,y,d=0):return ((x-512)/64,d,(288-y)/64)
def tube(points,r,m,d=0,s=True):
    line("bent",[(pos(*p) if len(p)==3 else pos(*p,d)) for p in points],r/64,m,s)
def rod(a,b,r,m,d=0):tube([a,b],r,m,d,False)
def slab(x,y,w,h,d,m,depth=.128,r=.014):
    return block("profile",pos(x,y,d),(w/64,depth,h/64),m,r)
def roundel(x,y,r,d,m):wheel(*pos(x,y,d),r/64,.036,m)
def button(x,y,r,d):pivot(*pos(x,y,d),r/64)
def envelope(x,y,w,h,d):
    slab(x,y,w,h,d,paper,.041)
    tube([(x-w*.49,y+h*.49),(x,y-h*.069),(x+w*.49,y+h*.49)],.71,saddle,d-.023,False)
    mesh("flap",[pos(x-w*.5,y-h*.5,d-.031),pos(x+w*.5,y-h*.5,d-.031),pos(x,y+h*.213,d-.063)],[(0,1,2)],cream,False)
    tube([(x-w*.49,y-h*.49),(x,y+.226*h),(x+w*.49,y-h*.49)],.89,basket,d-.079,False)
    roundel(x,y+.146*h,.097*w,d-.083,wax)
    oval(*pos(x,y+.146*h,d-.122),.071,.044,.071,copper)
def glint():
    light((-4.67,-5.844,4.217),(-1,0,0),(1,.696,.38),693,3.616,1.016)
    light((6.337,-3.716,.922),(2,.01,.021),(.438,.726,1),474,2.327,5.227)
    light((-.061,-3.963,-4.461),(0,0,0),(1,.467,.171),217,5.181,.893)
    light((1.119,2.103,4.403),(0,0,0),(.368,.771,1),891,6.21,2.117)

gilt=pigment('brushed gilt',(.919,.482,.132),.347,.661,19)
enamel=pigment('porcelain',(.64,.792,.888),.29,.103,24)
shadow=pigment('underfeather',(.07,.144,.214),.4,.271,26)
wing=pigment('soft grey',(.271,.429,.492),.37,.263,39)
lagoon=pigment('peacock',(.017,.193,.202),.249,.237,37)
def quill(a,q,w,d,m,l=brass,curl=0):
    x,y=a;dx,dy=q[0]-x,q[1]-y
    length=sqrt(dx*dx+dy*dy)
    nx=-dy/length;ny=dx/length
    def v(t,h):
        r=w*(h*sin(pi*t)**.7*(1.341-.851*t)+curl*t*(1-t))
        return pos(x+t*dx+nx*r,y+t*dy+ny*r,d-.041*sin(pi*t)*(1-h*h))
    vertices=[v(i/18,k) for i in range(19) for k in [-1,0,1]]
    mesh("blade",vertices,[(i,i+1,i+4,i+3) for i in range(54) if i%3!=2],m)
    line("spine",[v(i/12,0) for i in range(13)],min(.012,w/716),l)
    line("fringe",[v(i/12,1) for i in range(13)],min(.013,w/731),l)
def flower(x,y,r,d):
    for k in range(5):
        a=tau*k/5
        o=oval(*pos(x+cos(a)*r*.486,y+sin(a)*r*.486,d),r/108,r/196,r/242,cream)
        o.rotation_euler.y=a
    pearl(pos(x,y,d-.063),r/193,brass)
def arc(x,y,r,d,w,m,a,b):
    tube([(x+r*cos(a+(b-a)*i/64),y+r*sin(a+(b-a)*i/64)) for i in range(65)],w,m,d)
if beat==0:
    # Left valve in a matching pair. Marquetry of the tree of life.
    scene.render.resolution_y=width;size=8
    slab(512,317,504,505,.041,iron,.241)
    for i in range(12):
        x=280+i*42
        o=slab(x,311,41.316,503,-.071,walnut if i%3 else oak,.191,.033)
    for x in [285,734]:
        slab(x,313,54,522,-.196,iron,.223,.07)
        slab(x,306,38,532,-.314,lagoon,.119,.042)
        for y in range(76,565,44):button(x,y,6.1,-.409)
        for u in [-1,1]:slab(x+u*21,301,3,502,-.417,brass)
        spire((x-512)/64,3.531,.659,-.151,gilt)
    for y in [72,506]:
        slab(512,y,499,39,-.317,ink,.273,.052)
        for u in [-1,1]:slab(512,y+u*16,496,5.261,-.47,brass)
        for j in range(26):pearl(pos(273+19*j,y,-.484),.051,brass)
    for y in [153,431]:
        tube([(264,y-15),(346,y-15),(441,y),(346,y+15),(264,y+15)],5.116,iron,-.528,False)
        rod((256,y),(441,y),8,iron,-.47)
        rod((298,y),(421,y),1.381,brass,-.623)
        for x in [292,338,388]:button(x,y,6.74,-.62)
    for r,m,w,d in [(201,black,15,-.204),(204,brass,5,-.36),(191,brass,3,-.364),(171,brass,1.76,-.202)]:
        arc(768,288,r,d,w,m,pi/2,3*pi/2)
    for i in range(48):
        a=pi*(.5+(i+.5)/48)
        x=768+182*cos(a);y=288+182*sin(a)
        rod((x,y),(x+8*cos(a),y+8*sin(a)),1.38,gilt,-.416)
        if i%3==1:pearl(pos(x,y,-.447),.059,pearlwhite)
    # Catches and round escutcheon.
    for r,w,m,d in [(107,13,iron,-.41),(116,3.7,brass,-.58),(98,2.3,brass,-.58),(71,13,verdigris,-.49),(57,4,brass,-.621),(31,7,iron,-.54)]:
        arc(768,288,r,d,w,m,pi/2,3*pi/2)
    for j in range(11):
        a=pi*(.5+(j+.5)/11)
        quill((768+36*cos(a),288+36*sin(a)),(768+92*cos(a),288+92*sin(a)),6,-.632,gilt if j%2 else copper)
    for x,r in [(403,1),(447,-1),(497,1)]:
        tube([(x,473),(x-23*r,396),(x+12*r,299),(x-7*r,205),(x+14*r,116)],3.16,brass,-.389)
        for k in range(13):
            y=457-k*26
            u=x-18*r*sin(k*.652)
            s=(-1)**k
            quill((u,y),(u+33*s,y-43),10,-.436-k*.003,paint if k%3 else lagoon,brass,s*1.2)
            if k%4==0:flower(u+27*s,y-29,12,-.53)
    for y in [127,450]:
        for k in range(8):
            quill((521+9*k,y),(544+13*k,y+(-1)**k*(24-k)),6,-.37-.009*k,gilt)
    for k in range(9):
        x=325+k*47
        tube([(x,62),(x+9,39),(x+24,29),(x+38,39),(x+47,62)],2.869,iron,-.17)
        pearl(pos(x+24,29,-.17),.061,brass)
    glint()
elif beat==1:
    # One organ pier, and the little stairs for the keeper.
    scene.render.resolution_y=width*2;size=5
    slab(512,301,309,630,.233,slate,.613)
    for i in range(16):
        y=-9+i*40
        for j in range(3):
            slab(399+j*110+12*(i%2),y,108,38,-.048,slate,.488,.043)
    for x in [402,620]:
        lathe("column",((x-512)/64,-.39,-4.9),[(.603,0),(.603,.651),(.441,.761),(.441,.993),(.351,1.201),(.324,8.831),(.521,9.092),(.472,9.871)],paint)
        for z in [-4.11,-3.821,-3.676,3.957,4.093]:
            rim(((x-512)/64,-.391,z),.476,.043,brass)
    for i in range(11):
        x=396+23*i
        h=448-32*abs(i-5)
        lathe("diapason",((x-512)/64,-.751,-3.31),[(.038,0),(.074,.84),(.167,1.013),(.169,h/64),(.147,h/64),(.147,h/64-.1)],pewter if i%2 else gilt,32)
        slab(x,417,18,12,-.919,iron,.014)
        slab(x,407,19,5,-.928,cream,.031)
        for z in [-2.373,-1.511,h/64-3.34]:rim(((x-512)/64,-.751,z),.161,.016,brass)
    for y in [539,566,592]:
        slab(512,y,293+(y-539)*.421,27,-.942,oak,.451,.049)
        slab(512,y-9,293+(y-539)*.421,5,-1.189,brass)
    for i in range(21):
        x=392+12*i
        slab(x,505,11.51,43,-1.11,cream,.139)
        if i%7 in [1,2,4,5,6]:slab(x-6,495,7.57,27,-1.213,ink,.111)
    for y in [141,356]:
        slab(512,y,293,9,-.989,iron)
        for k in range(15):pearl(pos(384+18*k,y,-1.06),.041,brass)
    for x in [388,636]:
        for i in range(24):
            y=82+15*i;u=x+8*sin(i*.543)
            quill((u,y),(u+26*(-1)**i,y+31),9,-1.222-.004*i,leaf if i%2 else leaf2)
            if i%6==2:flower(u,y+10,10,-1.336)
    glint()

elif beat==2:
    # A grey heron assembled from salvaged pieces of an organ.
    size=16
    for j in range(9):
        quill((298,335+9*j),(85+10*j,304+j*15),17,-.018*j,shadow if j%2 else wing,pewter,-.37)
    for i in range(2):
        x=265+39*i;y=399+29*i
        tube([(x,y),(x-36,y+52),(111,y+72),(53,y+53)],4.217,brass,.4-i*.12)
        for k in range(3):tube([(76,y+56),(51,y+57+8*k),(22,y+51+14*k)],2.912,gilt,.373-i*.12)
        button(x-36,y+52,9,.272-i*.12)
    oval(*pos(348,374),3.201,1.446,1.182,shadow)
    oval(*pos(433,368),2.19,1.061,1.34,enamel)
    neck=[(468,375),(561,343),(589,290),(524,226),(513,189),(541,154),(651,127)]
    tube(neck,36,enamel)
    for j in range(8):
        tube([(x+(.5-j/7)*51,y+(.5-j/7)*19) for x,y in neck],3.1,wing if j in (0,1,7) else pearlwhite,-.397-.023*sin(pi*j/7))
    for i,(x,y) in enumerate(neck[1:-1]):
        a=[-.55,-1.571,-2.121,-1.48,-.566][i]
        for j in [-1,1]:
            rod((x+6*j*cos(a)-34*sin(a),y+6*j*sin(a)+34*cos(a)),(x+6*j*cos(a)+34*sin(a),y+6*j*sin(a)-34*cos(a)),3.067,gilt,-.573)
        button(x,y,7,-.641)
    for j in range(12):
        quill((552-j*7,345+j*2),(578-j*6,429+39*sin(j*.25)),11,-.617-.006*j,pearlwhite if j%3 else wing,brass,.733)
    for j in range(7):
        quill((449-j*16,384),(389-j*24,457-j*3),17,-1.289-.01*j,enamel,pewter,-.768)
    for k in range(3):
        for j in range(15):
            x=228+17*j+6*k
            quill((x,307+k*24+9*sin(j*.34)),(x-92,319+k*31+6*sin(j*.34)),15,-1.503-.012*j-.12*k,[shadow,wing,lagoon][k],pewter,-.488)
    for j in range(5):
        x=650-37*j
        tube([(642,101),(586,72-j*4),(526,81-j*6),(473-j*32,106-j*16)],4.141-j*.37,ink,-.396)
        tube([(642,97),(586,68-j*4),(526,77-j*6),(473-j*32,102-j*16)],.953,gilt,-.412)
    oval(*pos(653,111),1.373,.751,.738,pearlwhite)
    oval(*pos(681,109,-.271),1.123,.559,.477,enamel)
    tube([(594,108),(642,94),(692,95),(741,119)],10.731,ink,-.709)
    for j in range(8):
        quill((659-j*6,121+2*j),(602-j*11,162+3*j),8,-.757-.045*j,enamel,brass,-.5)
    # Folded and burnished planes of the bill.
    for k in [-1,1]:
        v=[pos(707,118+k*19,-.566),pos(718,121,-.816),pos(985,145,-.411),pos(712,119,.177)]
        mesh("beak",v,[(0,1,2),(2,3,0)],brass if k<0 else copper,False)
    tube([(711,122),(934,141),(985,145)],1.67,iron,-.84)
    tube([(731,105),(941,138),(983,144)],1.25,cream,-.741)
    oval(*pos(751,117,-.858),.197,.053,.029,iron)
    for r,d,m in [(25,-.807,ink),(21,-.902,brass),(16,-.977,jewel),(10,-1.04,black)]:
        roundel(676,108,r,d,m)
    pearl(pos(679,103,-1.131),.059,pearlwhite)
    for j in range(4):
        a=.96+j*.31;pearl(pos(676+21*cos(a),108+21*sin(a),-1.037),.021,pearlwhite)
    hatch(*pos(453,368,-2.056),.616)
    glint()
elif beat==3:
    # Laid feathers, separately hinged at the shoulder during flight.
    size=16
    for k in range(19):
        a=k/18
        x=257+513*a
        y=382-211*sin(a*pi*.91)
        tx=42+688*a;ty=294-241*sin(a*pi*.83)
        quill((x,y+58),(tx,ty),37,-.083*k,wing if k%2 else shadow,pearlwhite,-.849)
        quill((x,y+47),(tx+20,ty+22),25,-.083*k-.021,lagoon if k%3==0 else ink,brass,-.937)
        for j in range(4):
            u=(j+2)/9
            tube([(x*(1-u)+u*tx-17,y*(1-u)+u*ty+29),(x*(1-u)+u*tx+7,y*(1-u)+u*ty+13)],.883,pewter,-.083*k-.062)
    for k in range(26):
        a=k/25
        x=373+413*a;y=414-163*sin(a*pi*.842)
        quill((x+42,y+31),(x-118+84*a,y-95),26,-1.671-k*.043,enamel if k%3 else wing,brass,-.577)
    for l in range(5):
        for k in range(14-l):
            a=k/(13-l)
            x=423+316*a+l*34
            y=446-(144-l*9)*sin(a*pi*.861)+l*11
            quill((x+76,y+15),(x-44,y-53),22,-2.931-.18*l-.011*k,[wing,shadow,lagoon,wing,enamel][l],gilt,-.717)
            pearl(pos(x+21,y-11,-3.039-.18*l-.011*k),.048,cream)
    tube([(787,491),(768,344),(679,192),(521,218),(352,367),(321,403)],7.83,brass,-1.836)
    tube([(803,499),(702,403),(555,421),(429,472),(246,411)],6.391,pewter,-4.019)
    oval(*pos(761,428,-4.132),1.467,.314,.837,lagoon)
    for j in range(12):
        quill((799,452),(743+11*j,384+j*.32),9,-4.381-.021*j,wing if j%3 else enamel,brass,.835)
    for j in range(7):
        quill((776-j*18,453),(666-j*23,446+14*sin(j*.83)),11,-4.453-.029*j,ink,pewter,.371)
    button(789,461,28,-4.951)
    glint()

else:
    # A lock keeper's cottage that fits inside a letter. All measurements
    # below the folds are in the coordinate system of the opened sheet.
    size=16
    stucco=pigment('limewash',(.802,.612,.369),.767,0,52)
    stone=pigment('ashlar',(.372,.276,.197),.751,0,24)
    tile=pigment('roof slates',(.061,.117,.149),.413,.31,17)
    for j in range(3):
        slab(512,493+j*12,681+j*28,14,.071,j%2 and brass or oak,2.145,.066)
    for i in range(35):
        x=195+i*18.7
        pearl(pos(x,510,-1.062),.046,cream)
    slab(530,353,438,264,.44,stucco,1.031,.081)
    slab(481,342,221,306,-.272,stucco,.874)
    # Stepped stone quoins and a clipped arch on the porch.
    for j in range(15):
        for x in (381,580,735,321):
            slab(x,474-j*17.76,22+j%2*10,17.112,-.733 if x in [381,580] else -.08,stone,.11,.013)
    for y in [313,331,469,480]:
        slab(529,y,448,6,-.133,walnut,.044)
        slab(481,y,224,6,-.759,oak,.061)
    def window(x,y,w,h,d):
        slab(x,y,w+12,h+13,d,walnut,.133)
        slab(x,y,w,h,d-.068,alabaster,.061)
        for i in [-1,0,1]:
            slab(x+i*w*.48,y,3,h,d-.119,oak,.048)
            slab(x,y+i*h*.475,w,3,d-.119,oak,.049)
        slab(x,y+h*.531,w+19,9,d-.118,cream,.261)
        for j in range(7):
            k=(j-3)/6
            slab(x+(w+5)*k,y-h*.521-8+10*k*k,w*.132,11,d-.11,brick)
    def shingles(x,y,n,h,w,d):
        for j in range(h):
            for i in range(n):
                o=slab(x+(i-n*.5+j%2*.26)*w,y+j*14,w-.451,17,d-.037*j,tile if rnd.random()>.276 else slate,.13,.027)
                o.rotation_euler.x=.21
        slab(x-w*.37,y-8,n*w+12,11,d,iron)
        slab(x-w*.37,y+14*h,n*w+19,13,d-.049*h,ebony,.281)
        slab(x-w*.37,y+14*h+3,n*w+23,6,d-.067*h,brass)
    for x in [343,643,704]:
        window(x,277,34,53,-.243)
        window(x,396,34,63,-.243)
    for x in [433,529]:window(x,264,44,59,-.769)
    slab(467,411,85,148,-.787,ebony)
    slab(467,411,74,142,-.886,paint)
    for j in [-1,1]:
        for y in [389,452]:slab(467+16*j,y,24,47,-.961,verdigris)
    slab(467,418,38,8,-1.091,brass)
    pearl(pos(492,406,-1.071),.074,brass)
    window(547,402,35,61,-.79)
    for x in (413,523):
        lathe("post",((x-512)/64,-1.043,-3.017),[(.138,0),(.147,.113),(.071,.217),(.061,1.758),(.111,1.967),(.127,2.011)],iron)
    shingles(477,309,8,2,18,-1.1)
    shingles(539,152,22,5,22,-.111)
    for i in range(7):
        x=485
        for j in range(2*i+1):
            slab(x+(j-i)*19,101+14*i,18.63,16,-.82,slate if j%2 else tile,.16)
    for j in [-1,1]:
        rod((484,82),(484+j*144,208),7,walnut,-1.038)
        rod((484,77),(484+j*144,203),3,brass,-1.144)
    hatch(*pos(484,161,-1.013),.414)
    spire(-.436,3.203,.447,-.933,brass)
    for x in [367,694]:
        for j in range(8):
            for i in range(3):slab(x+i*14+j%2*3,91+j*12,13.2,11.416,.227,brick,.672)
        slab(x+16,84,55,11,.26,stone,.813)
        for i in range(2):
            lathe("chimney pot",((x+4+26*i-512)/64,.17,3.141),[(.167,0),(.117,.227),(.122,.427),(.154,.481),(.114,.478),(.091,.39)],copper,24)
    for x in [208,240,273,303,333,365,609,641,673,705,737,769,801,833]:
        slab(x,449,19,81,-1.25,cream,.118)
        spire((x-512)/64,-1.88,.442,-1.25,paint)
    for x,w in [(287,179),(724,258)]:
        for y in [431,467]:slab(x,y,w,6,-1.21,paint,.221)
    for i in range(120):
        x=rnd.choice((rnd.uniform(211,399),rnd.uniform(564,826)))
        y=rnd.uniform(394,478)
        quill((x,479),(x+rnd.uniform(-24,24),y),8,-1.431-i*.001,leaf if i%2 else moss,leaf2)
        if i%7==0:flower(x,y,9,-1.651)
    for x in [259,817]:
        rod((x,491),(x,273),3.72,iron,-1.743)
        slab(x,264,29,41,-1.73,alabaster,.321)
        for j in [-1,1]:
            rod((x+16*j,283),(x+16*j,243),2.371,iron,-1.908)
            slab(x,264+j*21,43,6,-1.743,iron,.514)
        spire((x-512)/64,.39,.736,-1.735,brass)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
