"""The Ballroom. A pair of marionettes cut from old instruments."""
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

silk=pigment("mulberry silk",(.489,.017,.053),.387,.224,97)
indigo=pigment("peacock silk",(.021,.213,.286),.341,.241,122)
pale=pigment("tulle",(.492,.741,.726),.443,.041,-18)
def chain(p,q,n,r,m,d):
    a,b=p;u,v=q
    for i in range(n+1):
        t=i/n
        pearl(pos(a+(u-a)*t,b+(v-b)*t,d),r/64,m)
def diamond(x,y,w,h,d,m):
    poly=[pos(x-w,y,d),pos(x,y-h,d),pos(x+w,y,d),pos(x,y+h,d),pos(x+1,y+2,d-.089)]
    mesh("lozenge",poly,[(j,(j+1)%4,4) for j in range(4)],m,False)
    line("wire",poly[:4]+poly[:1],.013,gilt,False)
def flounce(x,y,w,h,d,m,M):
    # Ruched silk profile with double rolled silk hem.
    V=[];F=[]
    def v(a,t,r=0):
        z=1+(.066*sin(a*19+t)+.027*cos(a*31))*t
        return pos(x+cos(a)*w*(.28+.72*t**1.7)*z,y+t*h+sin(a*9)*t*3+sin(a)*.138*w*t+r,d+sin(a)*w*z*(.48*t+.18)/64)
    for i in range(289):
        a=tau*i/288
        for k in range(12):
            V.append(v(a,k/11))
            j=len(V)-1
            if i and k:F.append((j,j-1,j-13,j-12))
    mesh("skirt",V,F,m)
    for j in [-4,0]:
        line("rolled hem",[v(tau*i/288,1,j) for i in range(289)],.029,M)
    for k in range(19):
        a=tau*k/19
        line("stitch",[v(a,j/11) for j in range(12)],.022,M)
        pearl(v(a,1,5),.048,cream)
if beat in [0,1]:
    size=16
    queen=bool(beat)
    coat=indigo if queen else silk
    dark=lapis if queen else claret
    trim=enamel if queen else copper
    face=pearlwhite if queen else oak
    # Three quarter beaked mask with articulated eyes and a spray of plumes.
    oval(*pos(255,179),1.153,.981,1.031,face)
    oval(*pos(230,166,.412),1.093,1.042,.957,dark)
    for i in range(15):
        a=tau*i/15
        x=226+51*cos(a);y=167+51*sin(a)
        oval(*pos(x,y,-.427),.379,.418,.368,ink if i%3 else dark)
        arc(x,y,16,-.81,1.45,brass,.441,4.31)
    # Raised cheek planes and visor.
    for j in range(4):
        quill((274-j*8,174+j*7),(176-j*14,220+j*6),13,-1.017-.071*j,face if j%2 else trim,gilt,-.631)
    for j in range(5):
        quill((291,175+j*6),(193-12*j,167-14*j),14,-1.279-.036*j,coat if j%2 else dark,brass,.617)
    for i in [0,1]:
        y=173+5*i
        tip=402 if queen else 431
        vertices=[pos(290,157+34*i,-1.17),pos(312,182,-1.44),pos(tip,202,-1.067),pos(333,168+16*i,-1.31),pos(311,179,.17)]
        mesh("carved beak",vertices,[(0,1,3),(1,2,3),(2,3,4),(3,4,0)],brass if not i else copper,False)
    tube([(307,181),(349,189),(tip,202)],1.42,ebony,-1.476)
    tube([(300,156),(333,167),(tip,201)],1.61,cream,-1.398)
    for r,d,m in [(32,-1.461,dark),(28,-1.561,gilt),(24,-1.631,cream),(19,-1.711,lagoon if queen else jewel),(14,-1.778,ink)]:
        roundel(274,169,r,d,m)
    for i in range(21):
        a=tau*i/21
        pearl(pos(274+26*cos(a),169+26*sin(a),-1.729),.023,pearlwhite)
    oval(*pos(274,169,-1.779),.185,.134,.182,ebony)
    pearl(pos(281,163,-1.917),.069,pearlwhite)
    pearl(pos(266,176,-1.893),.026,cream)
    tube([(239,160),(259,139),(281,135),(309,155)],2.3,ebony,-1.71)
    for i in range(6):
        quill((285-i*3,140),(248-i*11,108-9*i),6,-1.213-i*.05,trim)
    if queen:
        for i in range(9):
            quill((226,132),(37+i*24,127-108*sin(.214*i)),18,-1.341-.043*i,[pale,indigo,lagoon][i%3],brass,-.918)
        for i in range(9):
            x=192+i*14;y=117-13*sin(i*.368)
            diamond(x,y,8,17+15*sin(i*.36),-1.883,gilt)
            pearl(pos(x,y-16-15*sin(i*.36),-1.924),.056,alabaster)
        for i in range(5):flower(175+i*13,122-7*sin(i*.67),11,-2.011)
        tube([(193,133),(215,149),(244,126),(288,112)],3,gilt,-1.938)
    else:
        # Cord, rosette and feather on the tricorn.
        tube([(104,79),(144,116),(219,106),(316,82),(339,118)],22,ink,-1.371)
        tube([(104,67),(144,104),(219,94),(316,70),(347,106)],4,gilt,-1.753)
        tube([(95,68),(142,123),(212,121),(329,116)],4,brass,-1.764)
        for i in range(5):
            quill((180,117),(52+16*i,35+8*sin(i*1.34)),10,-1.762-.061*i,silk if i%2 else amber,brass,3.771)
        for i in range(10):
            a=tau*i/10
            oval(*pos(180+15*cos(a),115+15*sin(a),-1.962),.163,.211,.136,vermilion)
        button(180,115,13,-2.151)
    # The players are joined by a watch spring at the neck.
    for i in range(3):slab(251,234+7*i,35,6,-.031,gilt,.524)
    lathe("frock",pos(700,246),[(.712,0),(.615,.379),(.567,.79),(.788,1.386),(1.012,2.364),(.834,2.461),(.216,2.678),(.197,3.113)],coat)
    for j in [-1,1]:
        tube([(700+62*j,86),(700+23*j,136),(700+4*j,189)],6,dark,-.875)
        tube([(700+54*j,88),(700+17*j,136),(700+2*j,181)],2.437,brass,-.973)
        tube([(700+43*j,206),(700+18*j,171),(700+56*j,140)],2,brass,-.89)
        for i in range(7):pearl(pos(700+j*(24+16*cos(i*.46)),117+i*12,-.919),.04,cream)
    if not queen:
        for side in [-1,1]:
            quill((700+12*side,184),(700+149*side,348),52,.3,silk,brass,-1.056*side)
            quill((700+11*side,184),(700+101*side,326),31,.217,claret,gilt,-.76*side)
    for i in range(6):
        diamond(700,111+i*13,6,7,-1.079,cream if i%2 else brass)
    for i in range(3):
        flounce(700,44+13*i,44+i*12,22,-.231,cream if i%2==0 else trim,gilt)
    for y in [193,202,211]:slab(700,y,79,8,-.608,brass if y!=202 else dark)
    button(700,204,14,-.746)
    # A separate spinning hoop. Two overlapping tiers of scalloped silk.
    if queen:
        flounce(250,341,183,132,.113,pale,cream)
        flounce(250,324,164,126,-.113,indigo,gilt)
        flounce(250,317,131,97,-.254,lagoon,gilt)
        for j in range(15):
            a=pi*(j+.5)/15
            x=250+135*cos(a)
            y=416+26*sin(a)
            diamond(x,y,7,16,-.26-1.68*sin(a),trim if j%2 else brass)
    # Sleeves, forearms, gloves and boots. Endpoints are separate pivot pins.
    for y in [66,209]:
        x=899
        n=88 if y==66 else 91
        oval(*pos(x,y+47),.241,.211,.76,coat if y==66 else face)
        for j in [0,n]:button(x,y+j,11,-.224)
        if y==66:
            oval(*pos(x,y+13),.413,.417,.396,dark)
            for j in range(6):
                x1=x-23+9*j
                tube([(x1,y-2),(x1-5,y+13),(x1,y+28)],1.331,gilt,-.378)
            button(x,y+13,15,-.471)
        else:
            flounce(x,y+56,23,26,-.08,cream,gilt)
            oval(*pos(x+2,y+107),.154,.184,.263,cream)
            for j in range(4):
                tube([(x-4+j*4,y+116),(x-3+j*4,y+125),(x+5+j*5,y+132-j*2)],2.416,cream,-.146)
    for x in [620,731]:
        oval(*pos(x,457),.293,.328,.866,face if queen else ebony)
        for y in [403,511]:
            button(x,y,12,-.269)
        for j in range(6):
            diamond(x,425+12*j,5,7,-.337,trim if j%2 else gilt)
    for i in range(5):
        slab(891,428+i*8,36+i*2,6,-.036,dark if i%2 else brass,.413)
    oval(*pos(891,481),.312,.325,.396,coat)
    oval(*pos(917,493),.531,.327,.219,coat)
    tube([(879,505),(927,507),(958,498),(969,476)],3.781,gilt,-.213)
    pearl(pos(968,475,-.213),.081,alabaster)
    button(893,481,9,-.413)
    glint()

elif beat==2:
    # The ballroom's magnet is disguised as the finial. Three brass tiers,
    # faceted pendants on arcs and candles nested in carved brass lilies.
    size=16
    lathe("spindle",(0,0,-3.441),[(.028,0),(.26,.386),(.142,.693),(.382,.912),(.521,1.314),(.116,1.644),(.423,2.041),(.417,2.116),(.119,2.445),(.792,2.684),(.971,3.231),(.092,4.012),(.173,4.954),(.371,5.791),(.051,6.189),(.061,7.982)],gilt)
    oval(0,0,-.163,1.013,1.013,.79,lapis)
    for z,r in [(2.916,.716),(1.847,1.319),(-.681,3.428)]:
        rim((0,0,z),r,.076,brass)
        rim((0,0,z-.141),r,.037,copper)
    quartz=pigment("crystal",(.67,.863,.982),.13,.415,0,.692)
    for j in range(12):
        a=tau*j/12+.119
        def loc(r,z):return (r*cos(a),r*sin(a),z)
        line('arm',[loc(r,z) for r,z in [(0,-1.841),(1.613,-2.142),(2.713,-1.716),(3.464,-.6),(4.142,-.868),(4.793,-1.347),(5.237,-.471),(5.117,.047)]],.081,brass)
        line('arm',[loc(r,z) for r,z in [(3.44,-.659),(3.422,.052),(3.715,.292),(4.063,.137),(3.911,-.091)]],.041,brass)
        for radius,z in [(1.343,1.816),(3.38,-.728),(5.113,-.049)]:
            if radius<2 and j%2:continue
            lathe("bobeche",loc(radius,z),[(.104,0),(.343,.181),(.357,.213),(.191,.263),(.086,.421)],brass,16)
            lathe("wick",loc(radius,z+.34),[(.107,0),(.109,.654),(.082,.716),(.018,.691)],cream,16)
            oval(*loc(radius,z+1.239),.126,.126,.231,ember)
        for n in range(2):
            a+=pi/12
            line("catena",[loc(r,z) for r,z in [(.713,2.893),(1.331,1.854),(2.093,.716),(3.414,-.692)]],.021,gilt)
            for i in range(11):
                u=i/10
                pearl(loc(.714+1.69*u+u*u,2.923-3.617*u),.091,quartz if i%2 else gilt)
            d=1.211+.347*sin(5*a)
            line("chain",[loc(3.394,-.783),loc(3.394,-d-.841)],.017,gilt)
            for i in range(4):pearl(loc(3.394,-.93-.212*i),.088,quartz)
            lathe("prism",loc(3.394,-d-1.141),[(.01,0),(.164,.41),(.088,.616),(.01,.661)],quartz,5)
            line("garland",[loc(r,z) for r,z in [(3.431,-.812),(2.426,-1.939),(.717,-2.511),(.247,-2.681)]],.016,brass)
            for i in range(8):
                u=i/7
                pearl(loc(3.417-3.031*u,-.863-3.076*u+1.292*u*u),.084,quartz)
    glint()
else:
    size=16
    # Inlaid piano steps viewed just above the edge of the stage.
    for x,iv in [(131,True),(369,False)]:
        m=paper if iv else ink
        slab(x,254,190,181,.2,m,.578,.051)
        slab(x,201,187,75,-.14,pearlwhite if iv else ebony,.239,.041)
        for j in range(4):slab(x,242+4*j,187,4,-.177,walnut if j%2 else brass)
        slab(x,292,185,79,-.162,cream if iv else ink)
        for j in [-1,1]:
            tube([(x+84*j,268),(x+64*j,261),(x+49*j,277),(x+43*j,289),(x+71*j,303),(x+79*j,293),(x+63*j,284)],2.387,brass,-.31)
            for k in range(4):quill((x+j*24,303),(x+j*(42+9*k),280+12*k),4,-.314-.021*k,oak if iv else pewter)
        diamond(x,290,16,27,-.391,gilt)
        button(x,289,9,-.506)
        for j in range(3):slab(x,343+j*6,186,5,-.191,brass if j==0 else iron)
        for k in range(9):pearl(pos(x+19*(k-4),341,-.31),.038,cream)
        for j in [-1,1]:
            rod((x+j*66,350),(x+j*66,538),6,pewter)
            for i in range(12):slab(x+j*66,373+i*13,22,4,-.071,gilt)
    for r,h,m in [(184,31,gilt),(214,5,brass),(157,4,brass),(187,16,paint),(187,13,ink)]:
        ring(*pos(761,286,-.913+h*.016),r/64,h/64,m)
    for k in range(64):
        a=tau*k/64
        x=761+188*cos(a);y=286+188*sin(a)
        if k%4==0:
            diamond(x,y,12,16,-1.216,gilt)
            pearl(pos(x,y,-1.33),.09,alabaster)
        else:pearl(pos(x,y,-1.162),.052,cream)
        rod((761+204*cos(a),286+204*sin(a)),(761+213*cos(a),286+213*sin(a)),1.14,ebony,-1.151)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
