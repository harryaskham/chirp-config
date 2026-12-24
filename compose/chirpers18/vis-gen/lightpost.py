"""The Night Post. Loop frame, front wheel, winged envelopes."""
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
size=16
if not beat:
    # Twin chain stays and curved step-through, gilded pinstripe and cast lugs.
    for d in [-.227,.192]:
        for end in [(405,171),(478,391)]:
            rod((253,382,d),(*end,d),4.12,wine)
        tube([(694,169,d),(747,352,d),(758,382,d)],6.13,wine)
    rod((479,391),(395,146),8.713,wine)
    tube([(693,187),(583,318),(477,391)],11.1,wine)
    tube([(685,151),(581,260),(521,289),(448,294)],6.6,wine)
    for i in [0,1]:
        tube([(689-4*i,182+i*17),(583-i*16,309+22*i),(482,385+i*17)],.756,brass,-.181)
    rod((675,125),(701,206),11.861,wine)
    for y in [130,147,184,199]:
        x=675+.314*(y-125)
        o=slab(x,y,29,7,0,brass,.441)
        o.rotation_euler.y=-.302
    for j in range(7):
        x=518+16*j
        pearl(pos(x,367-1.01*(x-518),-.192),.034,brass)
    for x,y in [(396,143),(417,206),(449,295),(481,390),(693,163)]:
        button(x,y,12,-.124)
    tube([(392,152),(383,127),(378,102)],7.38,pewter)
    for x in [365,383]:
        tube([(x+9*cos(i*.43),103+i*.34,.09*sin(i*.43)) for i in range(77)],1.316,brass)
    oval(*pos(396,93),.894,.39,.174,saddle)
    oval(*pos(372,88),.573,.403,.207,saddle)
    for j in range(9):pearl(pos(342+9*j,94+3*sin(.5*j),-.387),.028,brass)
    # Rear rack, pannier and bundles tied up in string.
    for k in [-1,1]:
        rod((254,378),(163+k*33,189),3.211,pewter,-.351)
        rod((254,378),(333+k*24,189),2.11,iron,-.324)
    slab(231,188,276,11,-.237,brass,.785)
    slab(233,193,274,7,-.387,iron,.777)
    for x in [253,758]:
        for m,h,r in [(wine,163,7),(brass,157,2),(pewter,171,1.614)]:
            tube([(x+h*cos(a*.046+.353),382-h*sin(a*.046+.353)) for a in range(54)],r,m,-.016)
        button(x,382,12,-.386)
        for sign in [1,-1]:
            rod((x,382),(x+sign*144,306),1.766,pewter,-.191)
    for i in range(8):
        x=122+i*29
        o=slab(x,117+6*sin(i),26,97+27*cos(i*1.457),-.221,[basket,cream,walnut][i%3],.576)
        o.rotation_euler.y=(i-4)*.048
        for h in [99,121]:slab(x,h,28,4,-.52,brass,.036)
    slab(231,133,273,96,-.431,wine,.314,.14)
    for y in [89,168,179]:slab(231,y,274,4,-.622,brass,.048)
    for x in [119,343]:
        slab(x,136,17,94,-.649,saddle,.085,.021)
        for y in [101,119,151,167]:button(x,y,3.764,-.713)
        slab(x,132,24,16,-.704,brass,.052)
        slab(x,132,18,11,-.746,iron,.039)
    envelope(231,133,71,44,-.669)
    for i in range(5):
        for sign in [-1,1]:
            tube([(231+sign*41,119+i*7),(231+sign*(67-i*4),121+i*6),(231+sign*(87-i*6),111+i*7)],1.717,brass,-.659)
    oval(*pos(92,157,-.192),.151,.19,.164,rose)
    oval(*pos(86,157,-.231),.127,.142,.134,ember)
    # Chain bath, cast guard and a tensioner.
    for y,x in [(409,249),(351,255)]:
        rod((x,y),(482,y+(-11 if y==351 else 13)),3.217,iron,-.471)
    oval(*pos(372,377,-.422),2.031,.146,.29,wine)
    for j in range(29):oval(*pos(298+4*j,372+.077*j,-.567),.017,.042,.096,ink)
    for r,m in [(54,iron),(49,brass),(44,claret),(21,iron),(16,brass)]:
        roundel(477,389,r,-.711-r*-.002,m)
    for j in range(18):
        a=j*tau/18
        pearl(pos(477+34*cos(a),389+34*sin(a),-.789),.033,brass)
    # Handlebar, brake lines, lever, bell.
    tube([(675,124),(661,82),(669,55),(708,56),(719,71),(674,96,-.528),(601,79,-.727)],6.839,pewter)
    rod((604,79),(549,67),9.113,saddle,-.72)
    for j in range(14):
        o=slab(552+j*3.731,68+j*.81,1.741,17,-.813,brass,.11)
        o.rotation_euler.y=-.197
    tube([(628,93),(614,117),(552,93)],2.561,brass,-.683)
    tube([(619,107),(574,168),(622,211),(702,196),(718,207),(744,227)],1.971,rubber,-.656)
    tube([(626,108),(611,131),(553,239),(461,271),(351,226),(323,221)],1.313,iron,-.311)
    oval(*pos(626,63,-.711),.22,.214,.201,brass)
    slab(626,69,30,4,-.733,iron,.421)
    pearl(pos(626,47,-.727),.052,brass)
    # Magneto, bull's-eye lamp, basket.
    tube([(682,183),(738,189),(788,182),(881,182)],4.148,brass)
    for j in range(25):
        x=732+j*6
        tube([(x+10,178),(x,126),(x-7,76)],1.711,walnut,-.283)
    for j in range(18):
        u=j/17
        tube([(717+17*u,74+102*u),(784,82+101*u),(892-13*u,76+102*u)],2.349,basket if j%2 else oak,-.341)
    for j in [0,1]:
        y=76+99*j
        tube([(714+17*j,y),(788,y+6),(894-15*j,y)],4.742,brass,-.417)
    for i in range(4):slab(788,106+13*i,171-i*3,1.531,-.392,brass,.016)
    for i in [0,1]:
        x=747+97*i
        slab(x,129,11,103,-.473,saddle,.037)
        for y in [93,143,166]:pearl(pos(x,y,-.509),.045,brass)
    rod((864,184),(903,201),4,iron)
    oval(*pos(912,202),.459,.397,.376,ebony)
    oval(*pos(928,202),.154,.437,.431,brass)
    oval(*pos(935,202),.114,.378,.357,alabaster)
    glint()
elif beat==1:
    scene.render.resolution_y=width;size=5
    for r,d,m in [(135,10.8,rubber),(126,4.33,cream),(121,4.62,pewter),(116,1.61,brass)]:ring(0,0,0,r/64,d/64,m)
    for i in range(36):
        a=i*tau/36
        p=(1.87*cos(a),0,1.87*sin(a))
        q=(.191*cos(a+1),.24*(-1)**i,.191*sin(a+1))
        line("spoke",[q,p],.0117,brass if i%3 else pewter)
        pearl(p,.029,cream)
        for j in range(4):
            k=a+j*tau/144
            o=oval(2.196*cos(k),-.131,2.196*sin(k),.028,.023,.013,slate)
            o.rotation_euler.y=-k
    wheel(0,.244,0,.266,.501,pewter)
    ring(0,-.271,0,.241,.028,brass)
    for x in [-82,82]:
        slab(x+512,288,17,34,-.113,alabaster,.16)
        for j in range(5):slab(x+512,276+6*j,14,2.76,-.211,amber,.046)
    glint()

elif beat==2:
    # Folded packet in beeswax with embossed swift and little key thread.
    size=4.16
    envelope(512,288,178,111,0)
    for j in [-1,1]:
        for k in range(4):
            tube([(512+j*11,289+2*k),(512+j*(19+2*k),288+k),(512+j*(27+2*k),279+k)],.621,brass,-.103)
        tube([(512+j,300),(512+j*6,303),(512+j*8,299)],.97,cream,-.196)
    ring(*pos(512,305,-.171),.242,.013,brass)
    line("string",[pos(x,y,-.146) for x,y in [(455,231),(454,264),(455,327),(455,344)]],.016,basket)
    for j in range(9):
        tube([(573,248+j*1.81),(588,252+1.231*j)],.81,mauve,-.047)
    glint()
else:
    # A lamp standard and hanging baskets pass close to camera. The
    # upper lanterns, wire and glass beads move separately in projection.
    scene.render.resolution_y=width*2;size=5.21
    lathe("base",(0,0,-5.06),[(0,0),(.541,0),(.601,.13),(.611,.21),(.457,.24),(.426,.527),(.331,.631),(.298,1.44),(.354,1.63),(.28,1.941),(.166,2.05),(.128,7.467),(.311,7.572),(.271,7.694),(.146,7.9)],iron)
    for z,r in [(-4.86,.591),(-4.57,.436),(-3.418,.336),(-3.119,.29),(-2.966,.21),(-1.761,.163),(.724,.153),(2.482,.271),(2.611,.383)]:
        rim((0,0,z),r,.039,brass)
    for i in range(12):
        a=tau*i/12
        line("flute",[(.334*cos(a),.334*sin(a),-4.418),(.337*cos(a),.337*sin(a),-3.48)],.028,paint)
    for j in [-1,1]:
        line("arm",[(0,0,1.861),(.417*j,0,2.386),(1.097*j,0,2.48),(1.863*j,0,2.39),(2.114*j,0,2.488)],.068,brass)
        for k in range(3):
            line("scroll",[((.61+k*.474)*j,0,2.421),((.384+k*.474)*j,0,2.181),((.67+k*.474)*j,0,2.097),((.694+k*.474)*j,0,2.204)],.037,paint)
        spire(2.079*j,2.424,.348,0,brass)
        x=1.421*j
        for k in range(3):line("chain",[(x,0,2.422),(x+(k-1)*.456,0,1.144)],.017,iron)
        lathe("basket",(x,0,.719),[(.11,0),(.34,.091),(.511,.428),(.487,.482),(.151,.421),(0,.371)],copper)
        rim((x,0,1.161),.491,.043,brass)
        for k in range(53):
            a=k*2.4;r=rnd.uniform(.21,.66)
            u=x+r*cos(a);d=r*sin(a);z=1.226+rnd.uniform(-.131,.133)
            oval(u,d,z,.116,.089,.197,leaf if k%2 else leaf2)
            if k%2==0:pearl((u,d,z+.144),.081,rose if k%3 else pearlwhite)
            if r>.531:line("drape",[(u,d,z),(u+.016,d+.182,z-.316),(u+.101,d+.117,z-.611)],.019,leaf2)
    lathe("light",(0,0,2.62),[(.236,0),(.651,1.214),(.313,1.319),(0,1.323)],alabaster,6)
    for i in range(6):
        a=tau*i/6
        line("lead",[(.239*cos(a),.239*sin(a),2.627),(.664*cos(a),.664*sin(a),3.842)],.037,iron)
    lathe("roof",(0,0,3.837),[(.704,0),(.708,.074),(.421,.207),(.161,.463),(0,.474)],ink,6)
    spire(0,4.187,.689,0,brass)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
